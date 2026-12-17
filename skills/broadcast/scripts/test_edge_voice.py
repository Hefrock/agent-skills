#!/usr/bin/env python3
"""Tests for edge_voice.py — the free edge-tts voice backend. No network: the
edge-tts client and the ffmpeg runner are injected fakes. One test decodes a
real MP3 with the real ffmpeg, and is skipped where ffmpeg is not installed
(CI's Python job has none)."""

import io
import os
import shutil
import subprocess
import sys
import unittest
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audio_synth  # noqa: E402
import edge_voice  # noqa: E402


class FakeCommunicate:
    """Stands in for edge_tts.Communicate: stream() yields metadata and audio
    chunks the way edge-tts 7.4.2 does, or raises what the test asks for."""

    def __init__(self, text, voice, plan):
        self.text, self.voice, self.plan = text, voice, plan

    async def stream(self):
        outcome = self.plan.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        yield {"type": "WordBoundary", "offset": 0, "text": "x"}
        for chunk in outcome:
            yield {"type": "audio", "data": chunk}


def factory_for(plan, calls=None):
    def factory(text, voice):
        if calls is not None:
            calls.append((text, voice))
        return FakeCommunicate(text, voice, plan)
    return factory


class SynthesizeMp3(unittest.TestCase):
    def _synth(self, plan, **kwargs):
        sleeps = []
        result = edge_voice.synthesize_mp3(
            "Hello there.", "en-US-AvaNeural", communicate_factory=factory_for(plan), sleep=sleeps.append, **kwargs
        )
        return result, sleeps

    def test_joins_the_audio_chunks_and_ignores_metadata(self):
        result, sleeps = self._synth([[b"ID3", b"abc", b"def"]])
        self.assertEqual(result, b"ID3abcdef")
        self.assertEqual(sleeps, [])

    def test_transient_failure_is_retried_after_a_pause(self):
        # the first live burst lost a segment to exactly this kind of error
        plan = [ConnectionError("closed the connection before sending any audio"), [b"ok"]]
        result, sleeps = self._synth(plan, retry_pause=3.0)
        self.assertEqual(result, b"ok")
        self.assertEqual(sleeps, [3.0])

    def test_empty_audio_counts_as_a_failure_and_is_retried(self):
        result, sleeps = self._synth([[], [b"audio"]])
        self.assertEqual(result, b"audio")
        self.assertEqual(len(sleeps), 1)

    def test_gives_up_after_max_attempts_with_the_last_error(self):
        plan = [ConnectionError("one"), ConnectionError("two"), ConnectionError("three")]
        with self.assertRaises(edge_voice.VoiceBackendError) as ctx:
            self._synth(plan, max_attempts=3)
        self.assertIn("3 attempts", str(ctx.exception))
        self.assertIn("three", str(ctx.exception))

    def test_a_stalled_call_times_out_and_is_retried(self):
        class Slow(FakeCommunicate):
            async def stream(self):
                import asyncio
                await asyncio.sleep(5)
                yield {"type": "audio", "data": b"late"}

        made = []

        def factory(text, voice):
            made.append(1)
            return Slow(text, voice, []) if len(made) == 1 else FakeCommunicate(text, voice, [[b"fast"]])

        result = edge_voice.synthesize_mp3("x", "v", communicate_factory=factory, timeout=0.05, sleep=lambda s: None)
        self.assertEqual(result, b"fast")

    def test_missing_package_fails_at_once_with_install_advice(self):
        def factory(text, voice):
            raise edge_voice.VoiceBackendUnavailable("needs pip install edge-tts==7.4.2")

        with self.assertRaises(edge_voice.VoiceBackendUnavailable):
            edge_voice.synthesize_mp3("x", "v", communicate_factory=factory, sleep=lambda s: self.fail("must not retry"))


class FakeRun:
    def __init__(self, stdout=b"", returncode=0, stderr=b""):
        self.stdout, self.returncode, self.stderr = stdout, returncode, stderr
        self.calls = []

    def __call__(self, cmd, input=None, capture_output=None, check=None):  # noqa: A002 - mirrors subprocess.run
        self.calls.append((cmd, input))
        return subprocess.CompletedProcess(cmd, self.returncode, self.stdout, self.stderr)


def wav_params(wav_bytes):
    with wave.open(io.BytesIO(wav_bytes)) as wf:
        return wf.getframerate(), wf.getnchannels(), wf.getsampwidth(), wf.getnframes()


class Ffmpeg(unittest.TestCase):
    def test_decode_asks_ffmpeg_for_the_assemblers_format(self):
        run = FakeRun(stdout=b"\x00\x01" * 10)
        pcm = edge_voice.mp3_to_pcm(b"ID3mp3", run=run, which=lambda tool: "/usr/bin/" + tool)
        cmd, data = run.calls[0]
        self.assertEqual(data, b"ID3mp3")
        self.assertIn("s16le", cmd)
        self.assertEqual(cmd[cmd.index("-ar") + 1], str(audio_synth.PCM_SAMPLE_RATE))
        self.assertEqual(cmd[cmd.index("-ac") + 1], str(audio_synth.PCM_CHANNELS))
        self.assertEqual(pcm, b"\x00\x01" * 10)

    def test_decode_failure_reports_ffmpegs_own_error(self):
        run = FakeRun(returncode=1, stderr=b"Invalid data found when processing input")
        with self.assertRaises(edge_voice.VoiceBackendError) as ctx:
            edge_voice.mp3_to_pcm(b"junk", run=run, which=lambda tool: "/usr/bin/" + tool)
        self.assertIn("Invalid data", str(ctx.exception))

    def test_missing_ffmpeg_is_a_clear_unavailable_error(self):
        with self.assertRaises(edge_voice.VoiceBackendUnavailable) as ctx:
            edge_voice.mp3_to_pcm(b"x", run=FakeRun(), which=lambda tool: None)
        self.assertIn("ffmpeg", str(ctx.exception))

    def test_encode_asks_ffmpeg_for_48k_mp3(self):
        run = FakeRun(stdout=b"ID3encoded")
        mp3 = edge_voice.wav_to_mp3(b"RIFFwav", run=run, which=lambda tool: "/usr/bin/" + tool)
        cmd, data = run.calls[0]
        self.assertEqual(data, b"RIFFwav")
        self.assertEqual(cmd[cmd.index("-b:a") + 1], "48k")
        self.assertEqual(mp3, b"ID3encoded")

    @unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg not installed")
    def test_real_ffmpeg_round_trip(self):
        # a real MP3 made by ffmpeg, decoded and wrapped as the assembler's WAV
        mp3 = subprocess.run(
            ["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "sine=frequency=440:duration=2",
             "-ar", "24000", "-ac", "1", "-b:a", "48k", "-f", "mp3", "pipe:1"],
            capture_output=True, check=True,
        ).stdout
        wav = edge_voice.mp3_to_wav(mp3)
        rate, channels, width, frames = wav_params(wav)
        self.assertEqual((rate, channels, width), (24000, 1, 2))
        self.assertAlmostEqual(frames / rate, 2.0, delta=0.15)
        self.assertTrue(edge_voice.wav_to_mp3(wav).startswith((b"ID3", b"\xff")))


class SynthFns(unittest.TestCase):
    """make_synth_fns returns functions with the exact signatures orchestrate's
    injectable synth_fn(text, api_key) and synth_dialogue_fn(turns, api_key) use."""

    def setUp(self):
        self.calls = []

        def synth_mp3(text, voice):
            self.calls.append((text, voice))
            return f"mp3:{voice}".encode()

        def decode(mp3):
            return b"\x01\x00" * 2400  # 0.1 s of 24 kHz mono 16-bit

        self.synth_fn, self.dialogue_fn = edge_voice.make_synth_fns(
            "voice-A", "voice-B", synth_mp3=synth_mp3, decode=decode, turn_gap_ms=250
        )

    def test_single_voice_segment_is_host_a_and_a_wav_in_the_assemblers_format(self):
        wav = self.synth_fn("Intro text.", "ignored-api-key")
        self.assertEqual(self.calls, [("Intro text.", "voice-A")])
        rate, channels, width, frames = wav_params(wav)
        self.assertEqual((rate, channels, width), (24000, 1, 2))
        self.assertEqual(frames, 2400)

    def test_dialogue_maps_speakers_to_voices_and_puts_a_gap_between_turns(self):
        turns = [{"speaker": "A", "text": "Claim."}, {"speaker": "B", "text": "Noted."}]
        wav = self.dialogue_fn(turns, "ignored-api-key")
        self.assertEqual(self.calls, [("Claim.", "voice-A"), ("Noted.", "voice-B")])
        frames = wav_params(wav)[3]
        self.assertEqual(frames, 2400 + 6000 + 2400)  # two 0.1 s turns and a 0.25 s gap

    def test_unknown_speaker_is_an_error_not_a_silent_default(self):
        with self.assertRaises(ValueError):
            self.dialogue_fn([{"speaker": "C", "text": "?"}], None)


class CheckAvailable(unittest.TestCase):
    def test_reports_both_missing_pieces(self):
        with self.assertRaises(edge_voice.VoiceBackendUnavailable) as ctx:
            edge_voice.check_available(which=lambda tool: None, import_edge_tts=lambda: (_ for _ in ()).throw(ImportError("no")))
        message = str(ctx.exception)
        self.assertIn("edge-tts==7.4.2", message)
        self.assertIn("ffmpeg", message)

    def test_passes_when_both_are_present(self):
        edge_voice.check_available(which=lambda tool: "/usr/bin/" + tool, import_edge_tts=lambda: object())


if __name__ == "__main__":
    unittest.main()
