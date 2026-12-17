#!/usr/bin/env python3
"""Free voice backend: Microsoft Edge's read-aloud voices through the
edge-tts package, decoded by ffmpeg into the audio audio_synth.py assembles.

Selected with orchestrate.py --voice-backend edge. The Gemini TTS backend
(audio_synth.py) stays the default and stays stdlib-only; this one is an
optional extra with two outside dependencies:

  - edge-tts (pip install edge-tts==7.4.2). It needs no key or account: it
    embeds the browser's shared client token and computes a browser-style
    security token, so it is an unofficial endpoint that Microsoft can change
    or block without notice. Treat it as free but fragile.
  - ffmpeg, to decode its MP3 output into raw PCM and to encode the final
    episode. GitHub's ubuntu runner does not have it; apt-get installs it in
    about 25 seconds.

What live runs on a GitHub runner established (2026-12-17):
  - Output is 24 kHz mono MP3 at 48 kbps, exactly the PCM format
    audio_synth.assemble_episode_audio() already expects, so the existing
    normalizing and silence-padding assembly is reused unchanged.
  - Pace is about 160 spoken words per minute.
  - Calls are slow and variable: 5 to 21 s mean per ~157-word segment across
    two bursts, 45 s at worst.
  - One burst lost 1 of 12 segments to a transient
    ConnectionClosedBeforeAudio, with the segments after it succeeding. Hence
    a per-call timeout and a few retries with a pause.

Network and subprocess boundaries are injectable (communicate_factory, run,
which, synth_mp3, decode), so the tests need neither the service nor ffmpeg.
"""

import asyncio
import os
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audio_synth  # noqa: E402

EDGE_TTS_REQUIREMENT = "edge-tts==7.4.2"
DEFAULT_VOICE_A = "en-US-AvaNeural"
DEFAULT_VOICE_B = "en-US-AndrewNeural"
DEFAULT_TIMEOUT_SECONDS = 120.0  # slowest live call so far: 45 s
DEFAULT_MAX_ATTEMPTS = 3
DEFAULT_RETRY_PAUSE_SECONDS = 3.0
DEFAULT_TURN_GAP_MS = 250.0  # pause between the two hosts inside one dialogue segment
DEFAULT_MP3_BITRATE = "48k"  # matches the voices' own bitrate; ~5.4 MB per 15 minutes


class VoiceBackendError(RuntimeError):
    """A synthesis or ffmpeg step failed after its retries."""


class VoiceBackendUnavailable(VoiceBackendError):
    """A required package or tool is missing. Never retried."""


def _import_edge_tts():
    import edge_tts  # noqa: PLC0415 - optional dependency, imported only when this backend is used

    return edge_tts


def _default_communicate(text: str, voice: str):
    try:
        edge_tts = _import_edge_tts()
    except ImportError as e:
        raise VoiceBackendUnavailable(f"the edge voice backend needs `pip install {EDGE_TTS_REQUIREMENT}`") from e
    return edge_tts.Communicate(text, voice)


async def _collect_audio(communicate) -> bytes:
    chunks = []
    async for message in communicate.stream():
        if message.get("type") == "audio":
            chunks.append(message["data"])
    return b"".join(chunks)


def synthesize_mp3(
    text: str,
    voice: str,
    *,
    communicate_factory=None,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    max_attempts: int = DEFAULT_MAX_ATTEMPTS,
    retry_pause: float = DEFAULT_RETRY_PAUSE_SECONDS,
    sleep=time.sleep,
) -> bytes:
    """Returns the MP3 bytes edge-tts produces for text in voice. Any failure
    except a missing dependency (empty audio, a closed connection, a stalled
    call past timeout) is retried after retry_pause, up to max_attempts."""
    factory = communicate_factory or _default_communicate
    last_error = None
    for attempt in range(1, max_attempts + 1):
        try:
            audio = asyncio.run(asyncio.wait_for(_collect_audio(factory(text, voice)), timeout))
            if not audio:
                raise VoiceBackendError("the service returned no audio")
            return audio
        except VoiceBackendUnavailable:
            raise
        except Exception as e:  # noqa: BLE001 - the service's failures are varied and mostly transient
            last_error = e
            if attempt < max_attempts:
                sleep(retry_pause)
    raise VoiceBackendError(
        f"edge-tts failed after {max_attempts} attempts: {type(last_error).__name__}: {last_error}"
    ) from last_error


def _require_tool(tool: str, which) -> None:
    if which(tool) is None:
        raise VoiceBackendUnavailable(f"{tool} is not installed (for example: sudo apt-get install -y ffmpeg)")


def _ffmpeg(args: list[str], data: bytes, *, run, which, what: str) -> bytes:
    _require_tool("ffmpeg", which)
    proc = run(["ffmpeg", "-loglevel", "error", *args], input=data, capture_output=True, check=False)
    if proc.returncode != 0:
        stderr = (proc.stderr or b"").decode(errors="replace").strip().replace("\n", " | ")[-300:]
        raise VoiceBackendError(f"ffmpeg could not {what}: {stderr or 'no error output'}")
    return proc.stdout


def mp3_to_pcm(mp3: bytes, *, run=subprocess.run, which=shutil.which) -> bytes:
    """Decodes MP3 into the raw 16-bit PCM audio_synth's assembler expects
    (PCM_SAMPLE_RATE Hz, PCM_CHANNELS channels)."""
    return _ffmpeg(
        ["-i", "pipe:0", "-f", "s16le", "-ar", str(audio_synth.PCM_SAMPLE_RATE), "-ac", str(audio_synth.PCM_CHANNELS), "pipe:1"],
        mp3, run=run, which=which, what="decode the voice's MP3",
    )


def mp3_to_wav(mp3: bytes, **kwargs) -> bytes:
    return audio_synth._pcm_to_wav(mp3_to_pcm(mp3, **kwargs))


def wav_to_mp3(wav: bytes, *, bitrate: str = DEFAULT_MP3_BITRATE, run=subprocess.run, which=shutil.which) -> bytes:
    """Encodes the assembled episode WAV as MP3 for publishing."""
    return _ffmpeg(
        ["-i", "pipe:0", "-codec:a", "libmp3lame", "-b:a", bitrate, "-f", "mp3", "pipe:1"],
        wav, run=run, which=which, what="encode the episode as MP3",
    )


def make_synth_fns(
    voice_a: str = DEFAULT_VOICE_A,
    voice_b: str = DEFAULT_VOICE_B,
    *,
    synth_mp3=None,
    decode=None,
    turn_gap_ms: float = DEFAULT_TURN_GAP_MS,
):
    """Returns (synth_fn, synth_dialogue_fn) with the signatures
    orchestrate.run_episode() injects: synth_fn(text, api_key) and
    synth_dialogue_fn(turns, api_key), each returning WAV bytes. api_key is
    accepted and ignored (edge-tts needs none). Single-voice segments use
    host A's voice. A dialogue segment synthesizes each turn in its
    speaker's voice and joins them with turn_gap_ms of silence; edge-tts has
    no multi-speaker call, unlike Gemini's synthesize_dialogue()."""
    synth_mp3 = synth_mp3 or synthesize_mp3
    decode = decode or mp3_to_pcm
    voices = {"A": voice_a, "B": voice_b}
    gap_frames = int(audio_synth.PCM_SAMPLE_RATE * turn_gap_ms / 1000)
    gap = b"\x00" * (gap_frames * audio_synth.PCM_SAMPLE_WIDTH * audio_synth.PCM_CHANNELS)

    def synth_fn(text: str, api_key=None) -> bytes:
        return audio_synth._pcm_to_wav(decode(synth_mp3(text, voice_a)))

    def synth_dialogue_fn(turns: list[dict], api_key=None) -> bytes:
        pcm = b""
        for index, turn in enumerate(turns):
            voice = voices.get(turn.get("speaker"))
            if voice is None:
                raise ValueError(f"unknown dialogue speaker {turn.get('speaker')!r}; expected 'A' or 'B'")
            if index:
                pcm += gap
            pcm += decode(synth_mp3(turn["text"], voice))
        return audio_synth._pcm_to_wav(pcm)

    return synth_fn, synth_dialogue_fn


def check_available(*, which=shutil.which, import_edge_tts=_import_edge_tts) -> None:
    """Fails fast, before a run spends any quota, if edge-tts or ffmpeg is
    missing. Names everything that is missing at once."""
    missing = []
    try:
        import_edge_tts()
    except ImportError:
        missing.append(f"the edge-tts package (`pip install {EDGE_TTS_REQUIREMENT}`)")
    if which("ffmpeg") is None:
        missing.append("ffmpeg (for example `sudo apt-get install -y ffmpeg`)")
    if missing:
        raise VoiceBackendUnavailable("the edge voice backend needs " + " and ".join(missing))
