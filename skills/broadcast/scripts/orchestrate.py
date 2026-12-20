#!/usr/bin/env python3
"""Orchestration driver (Phase 8a) — the first place in this pipeline that
actually wires ingest -> rank -> evidence pinning -> script generation ->
QA gate -> audio synthesis together into one real episode. Every stage
before this PR has only ever been unit-tested in isolation; this is the
integration point that proves those stages' output/input shapes actually
compose, the same way every ingest adapter's live smoke test proved its
network call actually worked rather than just looking right on paper.

Same discipline as the rest of this pipeline: the parts that are pure
orchestration logic (aggregating per-source results, deciding which
fetcher a source needs, pairing failures with the item/source that
caused them) are separated from the parts that touch the network or a
spawned subprocess, and every network/subprocess-touching function is
injectable so run_episode()'s full wiring can be proven with fakes, with
no network call and no spawned process — see test_orchestrate.py's
FakeWiring tests, which are exactly that proof.

run_episode() itself never starts or closes the EvidencePinningClient it's
given — same "caller owns the resource" convention evidence.py and
qa_gate.py already use — and never persists anything to disk itself
(store, episode audio); that's the __main__ CLI block's job below,
matching dedup_store's own load_store()/save_store() split between pure
logic and explicit, caller-controlled I/O.

Query strings for the three sources that need one (pubmed, arxiv,
regulations_gov) live in config/sources.json's "query" fields, not
hardcoded here — see that file's query_note fields for why: they're
carried over as-is from live_smoke_test.py's already-confirmed-working
queries, a documented judgment call, not a validated one, same status as
every other hand-tuned rubric value in this pipeline.

stdlib only for the orchestration logic itself; the CLI block additionally
depends on this repo's own ingest.py/dedup_store.py/source_registry.py/
rank.py/evidence.py/evidence_pinning_client.py/script_gen.py/qa_gate.py/
audio_synth.py, all already stdlib-only themselves."""

import argparse
import json
import os
import sys
import time
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ingest  # noqa: E402
import dedup_store  # noqa: E402
import source_registry  # noqa: E402
import rank  # noqa: E402
import evidence  # noqa: E402
import evidence_pinning_client  # noqa: E402
import script_gen  # noqa: E402
import narrate  # noqa: E402
import qa_gate  # noqa: E402
import audio_synth  # noqa: E402
import archive  # noqa: E402
import edge_voice  # noqa: E402

DEFAULT_MAX_RESULTS_PER_SOURCE = 10
# 6s (~10 calls/minute) is deliberately conservative, not a guess: a 2s
# pace (~30/min) was tried live first and made a real rate-limit
# situation WORSE on the very next run (more segments failed, not
# fewer) — every one of audio_synth.synthesize_text()'s own retries is
# itself another request competing for the same tight quota, so pacing
# has to assume that quota is lower than it looks from a single
# successful call, not higher.
DEFAULT_SYNTH_DELAY_SECONDS = 6.0
# Pause between embedding calls. A live run (2026-12-17) made 115 sequential
# embedding calls in about 70 s and lost 2 of them to 429s even after retries,
# which fits a per-minute request cap. 0.7 s keeps a run near 85 calls a
# minute; the key's real limit is unmeasured, so treat this as a working
# default (--embed-delay-seconds 0 turns it off).
DEFAULT_EMBED_DELAY_SECONDS = 0.7


def _fetch_for_source(source: dict, max_results: int) -> list[dict]:
    """Dispatches one config/sources.json source entry to the right
    ingest.py fetcher. Every RSS-backed source (identified by a
    "feed_url" field, not by name — this is how the five industry/agency
    RSS sources already share one generic parser) goes through
    ingest.fetch_rss, which has no max_results param of its own (a feed
    returns whatever it returns; rank.py's own selection does the
    down-selecting). The four query-based sources (pubmed, arxiv,
    regulations_gov, fda_maude) read their query from the source's own
    "query" field. medRxiv and FDA guidance need neither a feed_url nor a
    query — they're each a single fixed endpoint.

    regulations_gov additionally reads REGULATIONS_GOV_API_KEY from the
    environment and passes it through (optional; fetch_regulations_gov()
    already falls back to the shared DEMO_KEY, 10 req/hr, no
    registration, when this is unset — unchanged default behavior). The
    DEMO_KEY is a real reliability risk specifically for a "regulatory"
    category source: it's one quota shared with every other DEMO_KEY
    caller globally, not scoped to this pipeline, so it can be exhausted
    by unrelated traffic. A free api.data.gov key (1000 req/hr,
    registered to just this pipeline) removes that."""
    key = source["key"]
    if "feed_url" in source:
        return ingest.fetch_rss(source["feed_url"], key)
    if key == "pubmed":
        return ingest.fetch_pubmed(source["query"], max_results=max_results)
    if key == "arxiv":
        return ingest.fetch_arxiv(source["query"], max_results=max_results)
    if key == "medrxiv":
        return ingest.fetch_medrxiv(max_results=max_results)
    if key == "fda_guidance":
        return ingest.fetch_fda_guidance(max_results=max_results)
    if key == "regulations_gov":
        return ingest.fetch_regulations_gov(
            source["query"], max_results=max_results, api_key=os.environ.get("REGULATIONS_GOV_API_KEY"),
        )
    if key == "fda_maude":
        return ingest.fetch_fda_maude(source["query"], max_results=max_results)
    raise ValueError(f"no fetch dispatch registered for source '{key}' (no feed_url, and not one of the known query-based/fixed sources)")


def ingest_all(registry: dict, max_results_per_source: int = DEFAULT_MAX_RESULTS_PER_SOURCE, fetch_fn=_fetch_for_source) -> dict:
    """Fetches every source in registry["sources"] via fetch_fn (defaults
    to the real dispatcher above; tests inject a fake to avoid network).
    One source's failure doesn't abort the whole ingest pass — the same
    "skip the bad one, keep going, report it explicitly" policy every
    other batch stage in this pipeline already uses (rank.py's dropped
    duplicates, evidence.py's per-item catch, qa_gate's run-every-check).
    This is also where a source documented in config/sources.json as
    feed_url_verified: false (a known-broken feed, kept registered and
    documented rather than silently dropped) surfaces at runtime: as one
    entry in "failed", not a crash.

    Returns {"items": [...], "failed": [{"source_key", "error"}, ...]}."""
    items = []
    failed = []
    for source in registry["sources"]:
        try:
            items.extend(fetch_fn(source, max_results_per_source))
        except Exception as e:
            failed.append({"source_key": source["key"], "error": f"{type(e).__name__}: {e}"})
    return {"items": items, "failed": failed}


def embed_items(items: list[dict], api_key: str, embed_fn=dedup_store.embed_text, delay_seconds: float = 0.0) -> dict:
    """Computes one embedding per item via embed_fn (defaults to the real
    dedup_store.embed_text; tests inject a fake). Same batch-resilience
    policy as ingest_all: one item's embedding failure drops that item
    from both the returned items and embeddings lists — kept aligned,
    since rank_stories() requires items and embeddings to be the exact
    same length and order — and records it into failed instead of
    aborting the whole batch.

    delay_seconds pauses between calls (never before the first or after the
    last), counting a failed call too: it still used a slot in the
    provider's rate window. Default 0.0 so tests and callers that inject a
    fake embed_fn are not slowed; the CLI default is DEFAULT_EMBED_DELAY_SECONDS.

    Returns {"items": [...], "embeddings": [...], "failed": [{"item", "error"}, ...]}."""
    ok_items = []
    embeddings = []
    failed = []
    for index, item in enumerate(items):
        if index and delay_seconds > 0:
            time.sleep(delay_seconds)
        try:
            embeddings.append(embed_fn(f"{item['title']} {item['summary']}", api_key))
            ok_items.append(item)
        except Exception as e:
            failed.append({"item": item, "error": f"{type(e).__name__}: {e}"})
    return {"items": ok_items, "embeddings": embeddings, "failed": failed}


def run_episode(
    run_date: str,
    registry: dict,
    store: dict,
    evidence_client,
    api_key: str,
    max_results_per_source: int = DEFAULT_MAX_RESULTS_PER_SOURCE,
    fetch_fn=_fetch_for_source,
    embed_fn=dedup_store.embed_text,
    narrate_fn=narrate.generate_narration,
    synth_fn=audio_synth.synthesize_text,
    synth_dialogue_fn=audio_synth.synthesize_dialogue,
    host_style: str = "single",
    show_name: str = "Healthcare AI Briefing",
    synth_delay_seconds: float = 0.0,
    enable_narration: bool = True,
    narration_success_threshold: float = narrate.DEFAULT_SUCCESS_THRESHOLD,
    normalize_audio: bool = True,
    inter_segment_silence_ms: float = audio_synth.DEFAULT_INTER_SEGMENT_SILENCE_MS,
    dry_run: bool = False,
    synth_cache_dir: str | None = None,
    top_three_count: int = rank.DEFAULT_TOP_THREE_COUNT,
    quick_hits_count: int = rank.DEFAULT_QUICK_HITS_COUNT,
    text_only: bool = False,
    embed_delay_seconds: float = 0.0,
    dedup_method: str = "embedding",
    dedup_compare: bool = False,
) -> dict:
    """The full pipeline for one day's episode, wired end to end: ingest
    -> embed -> rank -> pin evidence -> generate script -> narrate (best-
    effort, see below) -> QA gate -> (only if the gate passes) synthesize
    audio -> assemble one episode WAV. This is deliberately the first
    place in this pipeline that exercises every stage in one call; every
    stage before this PR was only ever unit-tested in isolation.

    evidence_client must already be a started EvidencePinningClient (or,
    in tests, a fake exposing the same register_source/pin_claim/
    verify_claim method shapes) — this function never starts or closes
    one itself, same "caller owns the resource" convention evidence.py
    and qa_gate.py already use.

    fetch_fn/embed_fn/narrate_fn/synth_fn/synth_dialogue_fn default to the
    real network-touching functions; tests inject fakes so the full
    wiring — every stage's real output shape actually feeding the next
    stage's expected input shape — can be proven without any network call
    or spawned process. narrate_fn is narrate.py's PER-STORY
    generate_narration() (the same "inject the network call, not the
    orchestration around it" level fetch_fn/embed_fn/synth_fn already
    use) — narrate.narrate_script() itself, the pure orchestration
    wrapping it, is always called for real, same as audio_synth.
    assemble_episode_audio() never being injected either.

    host_style ("single" default, or "dialogue" — see narrate.py's
    docstring for the full design): passed to narrate.narrate_script().
    In "dialogue" mode, a successfully-narrated story segment additionally
    carries "turns" (a grounded claim turn plus a template-only reactive
    turn from Host B — never a second AI-generated voice); the synth loop
    below routes any segment with turns through synth_dialogue_fn
    (audio_synth.synthesize_dialogue) instead of synth_fn. A fallback
    segment (grounding failed, or host_style="single") never carries
    "turns" and always goes through the exact same single-voice synth_fn
    path this pipeline has always used — "dialogue" mode never removes
    that path, only adds a second one alongside it.

    enable_narration (default True — this pipeline's whole point,
    decided in conversation, is genuinely AI-generated narration, not a
    template pretending to be one) runs narrate.narrate_script() on the
    script generate_script() just produced, BEFORE the QA gate — qa_gate.
    gate() never compares a segment's text against the pinned claim's
    stored text verbatim (only claim_id/source_id/canonical_id presence
    and a live re-verification that the claim is still pinned, see
    qa_gate.py's own docstring), so a narrated paraphrase passes the same
    structural checks the original mechanical text would. Narration's own
    two-tier fallback (see narrate.py's docstring) means a bad or
    unreachable narration call degrades this episode's prose quality, not
    its grounding — every story segment qa_gate then checks still traces
    to a real pinned claim regardless of whether narration succeeded,
    partially succeeded, or was skipped entirely. Set False to reproduce
    the pre-narration, purely mechanical script (e.g. for a cost-
    conscious or narration-API-down run) without touching any other stage.

    Never raises on a per-item failure anywhere in the pipeline (every
    stage already has its own explicit failure bucket, all threaded
    through into the return value below). If any segment fails to
    synthesize, the whole episode's audio is withheld (None) rather than
    assembled with a missing segment silently skipped — assemble_episode_
    audio() requires exact 1:1 alignment between script segments and
    synthesized clips, so a partial batch can't be safely assembled at
    all, unlike every other stage's "drop the one bad item" policy.

    synth_delay_seconds (default 0.0 here — see DEFAULT_SYNTH_DELAY_SECONDS
    and the __main__ CLI below, which actually opts into a nonzero one)
    is a real, live-confirmed necessity, not a defensive guess:
    orchestrate.py's first real end-to-end GitHub Actions run synthesized
    13 segments in a tight sequential loop with no delay and hit Gemini
    TTS's real rate limit (3 HTTP 429s, 4 more read timeouts almost
    certainly from the same throttling). A small delay between calls
    here is the first line of defense; synth_fn's own retry-with-backoff
    (see audio_synth.synthesize_text's _is_retryable()) is the second,
    for whatever the delay alone doesn't prevent. Defaulting to 0.0 here
    keeps run_episode() itself fast and predictable for callers that
    don't need it (tests included) — the delay is an orchestration-time
    policy choice, not something inherent to a single synthesis call.

    normalize_audio/inter_segment_silence_ms default to ON here (unlike
    synth_delay_seconds above) — audio_synth.concatenate_wav_clips() and
    assemble_episode_audio() themselves still default both off, staying
    neutral raw-concatenation primitives for their own unit tests, but
    there's no equivalent "keep tests fast" reason to gate these off at
    this level too: unlike a real time.sleep(), normalizing peak volume
    and inserting a silence gap add no wall-clock cost and no network
    call, so a real episode should always get consistent segment-to-
    segment loudness and an audible gap between stories by default. Pass
    normalize_audio=False / inter_segment_silence_ms=0.0 to reproduce the
    old raw-concatenation behavior exactly.

    dry_run (default False): if True, stops immediately after ingest —
    the one pipeline stage that spends no Gemini API quota at all (every
    fetch_fn call hits a source's own free API/RSS feed, never Gemini) —
    and returns an ESTIMATE of how many Gemini calls a real run with this
    exact config would make, without spending any of that quota to find
    out. A real, live-motivated need: this project's own history includes
    several rounds of live-testing that exhausted a shared Gemini TTS
    quota with no way to have known the cost beforehand.

    embed_calls_estimate is exact — embed_items() calls embed_fn() exactly
    once per successfully-ingested item, so this count is not an
    approximation. narration_calls_estimate_max and synth_calls_estimate_
    max are genuine upper bounds, not exact counts: computing the real
    number requires rank.rank_stories()'s same-day/rolling-window dedup,
    which itself needs embeddings to run — the one thing dry_run is
    specifically trying to avoid paying for. Since dedup only ever REMOVES
    candidates, never adds them, capping the selected-story count at
    rank.DEFAULT_TOP_THREE_COUNT + rank.DEFAULT_QUICK_HITS_COUNT (this
    pipeline's actual, unconfigurable-from-here selection ceiling) is
    always a safe overestimate, never an underestimate — budget against
    these numbers as a ceiling, not a prediction.

    synth_cache_dir (default None, meaning caching is off — identical to
    this function's behavior before this parameter existed): when set,
    each segment's audio is looked up in audio_synth.load_cached_segment()
    before calling synth_fn at all, and saved via save_cached_segment()
    after a real success. A cache hit skips both the network call AND
    the synth_delay_seconds pacing sleep before it — there is nothing to
    pace against if no real call is being made. Pacing still applies
    between consecutive REAL calls only, tracked independently of the
    segment loop's own index (a run with 11 cache hits and 3 real calls
    paces twice, not thirteen times). Real, live-motivated: a real run of
    this pipeline has seen 11 of 14 segments fail to a TTS rate limit —
    twice — meaning a retry after waiting for quota to recover previously
    had to re-synthesize every segment again, including ones that already
    succeeded. See audio_synth.py's cache section for the full rationale,
    including its one real simplification (the cache key is text-only,
    not text+voice+model).

    Returns (dry_run=True):
      {
        "run_date", "dry_run": True, "ingest_failed",
        "items_ingested", "embed_calls_estimate",
        "narration_calls_estimate_max", "synth_calls_estimate_max",
      }

    Returns (dry_run=False, the normal case):
      {
        "run_date", "ingest_failed", "embed_failed",
        "rank_result", "pinned", "script", "narration_result", "qa_result", "synth_failed",
        "episode_audio",   # None if the QA gate failed OR any segment failed to synthesize
        "store",           # caller must dedup_store.save_store() this
      }
      narration_result is None when enable_narration is False; otherwise
      narrate.narrate_script()'s own return value (narration_attempted/
      succeeded/success_rate, episode_level_fallback, narration_failures)
      — "script" above is already the POST-narration script (or the
      unmodified one, if enable_narration is False), same "one source of
      truth, not the pre- and post- versions both floating around" policy
      the rest of this pipeline already follows.

    top_three_count/quick_hits_count (default rank.py's own defaults, 3
    and 7): passed straight through to rank.rank_stories() — exposed
    here, not just there, so a caller can shrink an episode's real TTS
    call count (synth_calls_estimate_max is roughly this sum + 4) without
    touching rank.py's own defaults for every other caller. A real,
    live-motivated need: this pipeline's default-sized episode (10
    selected stories, 14 synth calls) has twice failed to complete in one
    pass against Gemini TTS's free-tier rate limit — a smaller episode is
    the free lever to pull before reaching for paid quota.

    embed_delay_seconds (default 0.0 here — see DEFAULT_EMBED_DELAY_SECONDS
    for why the CLI default is 0.7): pause between embedding calls.

    text_only (default False): produce the day's text archive and stop —
    no narration and no audio synthesis, so the only Gemini calls are the
    per-item embeddings. Ingest, ranking, evidence pinning, script
    generation and the QA gate all still run (the gate's invariants and the
    claim_ids the archive carries depend on them); narration_result is None
    and episode_audio is None. This is the daily run in the daily-text /
    weekly-audio design: audio is a weekly step built from these archives.

    Every non-dry run also returns archive_entries (archive.py — the
    source's own headline/summary, never narrated text) and call_counts:
    LOGICAL Gemini calls this run made — embed, narrate, synth, plus
    synth_cache_hits that avoided a call. These are not HTTP attempts: a
    429 retry inside gemini_retry-backed calls is not counted here, so they
    are a lower bound on quota actually consumed."""
    if dedup_method not in ("embedding", "lexical"):
        raise ValueError(f"dedup_method must be 'embedding' or 'lexical', got {dedup_method!r}")
    lexical = dedup_method == "lexical"

    ingest_result = ingest_all(registry, max_results_per_source, fetch_fn)

    if dry_run:
        items_ingested = len(ingest_result["items"])
        max_selected_stories = min(items_ingested, top_three_count + quick_hits_count)
        return {
            "run_date": run_date,
            "dry_run": True,
            "ingest_failed": ingest_result["failed"],
            "items_ingested": items_ingested,
            "embed_calls_estimate": 0 if lexical else items_ingested,
            "narration_calls_estimate_max": 0 if text_only else max_selected_stories,
            # +4: intro/disclosure/quick_hits_transition/outro — the fixed
            # connective segments every real script can carry (quick_hits_
            # transition is skipped when there are zero quick hits, so this
            # over-counts by at most 1 in that edge case; a small, stated,
            # deliberate overestimate, not a precision claim).
            "synth_calls_estimate_max": 0 if text_only else max_selected_stories + 4,
        }

    if lexical:
        # word fingerprints: no network, no key, nothing to pace
        embed_result = embed_items(ingest_result["items"], api_key, dedup_store.embed_lexical)
        similarity_threshold = dedup_store.DEFAULT_LEXICAL_SIMILARITY_THRESHOLD
    else:
        embed_result = embed_items(ingest_result["items"], api_key, embed_fn, delay_seconds=embed_delay_seconds)
        similarity_threshold = dedup_store.DEFAULT_SIMILARITY_THRESHOLD

    dedup_comparison = None
    if dedup_compare and not lexical:
        texts = [f"{item['title']} {item['summary']}" for item in embed_result["items"]]
        dedup_comparison = dedup_store.compare_methods(texts, embed_result["embeddings"])

    rank_result = rank.rank_stories(
        embed_result["items"], embed_result["embeddings"], registry, store, current_date=run_date,
        top_three_count=top_three_count, quick_hits_count=quick_hits_count,
        similarity_threshold=similarity_threshold,
    )

    selected = rank_result["top_three"] + rank_result["quick_hits"]
    pinned = evidence.pin_evidence_for_stories(evidence_client, selected, run_id=run_date)

    script = script_gen.generate_script(rank_result, pinned, registry, run_date, show_name=show_name)

    narration_result = None
    if enable_narration and not text_only:
        narration_result = narrate.narrate_script(
            script, api_key, narrate_fn=narrate_fn, success_threshold=narration_success_threshold, host_style=host_style,
        )
        script = narration_result["script"]

    qa_result = qa_gate.gate(script, client=evidence_client)

    episode_audio = None
    synth_failed = []
    synth_calls = 0
    synth_cache_hits = 0
    if qa_result["passed"] and not text_only:
        segment_audio = []
        made_a_real_synth_call = False
        for segment in script["segments"]:
            turns = segment.get("turns")
            is_dialogue = turns is not None and len(turns) > 1
            cache_text = audio_synth.dialogue_text_for_turns(turns) if is_dialogue else segment["text"]

            cached = audio_synth.load_cached_segment(synth_cache_dir, cache_text) if synth_cache_dir else None
            if cached is not None:
                segment_audio.append(cached)
                synth_cache_hits += 1
                continue
            if made_a_real_synth_call and synth_delay_seconds > 0:
                time.sleep(synth_delay_seconds)
            synth_calls += 1
            try:
                wav = synth_dialogue_fn(turns, api_key) if is_dialogue else synth_fn(segment["text"], api_key)
                segment_audio.append(wav)
                made_a_real_synth_call = True
                if synth_cache_dir:
                    audio_synth.save_cached_segment(synth_cache_dir, cache_text, wav)
            except Exception as e:
                made_a_real_synth_call = True
                synth_failed.append({"segment_type": segment["segment_type"], "canonical_id": segment["canonical_id"], "error": f"{type(e).__name__}: {e}"})
        if not synth_failed:
            episode_audio = audio_synth.assemble_episode_audio(
                script, segment_audio, normalize=normalize_audio, inter_segment_silence_ms=inter_segment_silence_ms,
            )

    archive_entries = archive.build_archive_entries(rank_result, pinned, registry, run_date)

    return {
        "run_date": run_date,
        "text_only": text_only,
        "dedup_method": dedup_method,
        "dedup_comparison": dedup_comparison,
        "archive_entries": archive_entries,
        "call_counts": {
            # embed_items() makes exactly one embed_fn call per ingested item;
            # lexical fingerprints are computed locally and are not API calls
            "embed": 0 if lexical else len(ingest_result["items"]),
            "narrate": narration_result["narration_attempted"] if narration_result else 0,
            "synth": synth_calls,
            "synth_cache_hits": synth_cache_hits,
        },
        "ingest_failed": ingest_result["failed"],
        "embed_failed": embed_result["failed"],
        "rank_result": rank_result,
        "pinned": pinned,
        "script": script,
        "narration_result": narration_result,
        "qa_result": qa_result,
        "synth_failed": synth_failed,
        "episode_audio": episode_audio,
        "store": rank_result["store"],
    }


# ── CLI driver — the one place in this module that touches disk ─────────

def _report_json(result: dict) -> dict:
    """A JSON-serializable summary of run_episode()'s result: everything
    except the raw audio bytes (episode_audio's WAV bytes, if present,
    are written to their own .wav file instead — see main() below) and
    the full ranked/store internals (already large, already implicit in
    the counts below). Kept separate from run_episode()'s own return
    value so that dict can stay the single source of truth for a caller
    that wants the real data, not a lossy summary.

    source_utilization (rank.summarize_source_utilization()) is pure
    observability, not a QA gate — nothing in it fails a run. A single
    run's numbers are noisy on their own (a source having zero candidates
    today might just mean nothing newsworthy happened, not that it's
    being starved); the actionable version is comparing this field across
    multiple days' episodes/<date>/report.json files, which is a
    deliberately separate, not-yet-built next step, not something this
    function or rank.py's summary tries to fake from one run."""
    qa = result["qa_result"]
    narration = result["narration_result"]
    return {
        "run_date": result["run_date"],
        "text_only": result["text_only"],
        "dedup_method": result["dedup_method"],
        **({"dedup_comparison": result["dedup_comparison"]} if result["dedup_comparison"] is not None else {}),
        "call_counts": result["call_counts"],
        "archive_entry_count": len(result["archive_entries"]),
        "ingest_failed": result["ingest_failed"],
        "embed_failed": result["embed_failed"],
        "top_three_count": len(result["rank_result"]["top_three"]),
        "quick_hits_count": len(result["rank_result"]["quick_hits"]),
        "dropped_duplicates_count": len(result["rank_result"]["dropped_duplicates"]),
        # Which item was dropped and what it matched, so a reviewer can tell
        # a real duplicate from two different reports with templated wording.
        "dropped_duplicates": [
            {
                "title": d["title"],
                "source_key": d["source_key"],
                "url": d["url"],
                "matched_title": d["dedup"].get("matched_title"),
                "match": d["dedup"].get("match"),
                "similarity": d["dedup"].get("similarity"),
            }
            for d in result["rank_result"]["dropped_duplicates"]
        ],
        "already_aired_count": len(result["rank_result"].get("already_aired", [])),
        "already_aired": [
            {"title": a["title"], "source_key": a["source_key"], "url": a["url"], "matched_title": a["dedup"].get("matched_title"),
             "first_seen_date": a["dedup"].get("first_seen_date")}
            for a in result["rank_result"].get("already_aired", [])
        ],
        "off_topic_count": len(result["rank_result"].get("off_topic", [])),
        "off_topic": [
            {"title": o["title"], "source_key": o["source_key"], "url": o["url"]}
            for o in result["rank_result"].get("off_topic", [])
        ],
        "source_utilization": rank.summarize_source_utilization(result["rank_result"]),
        "pinned_count": len(result["pinned"]["pinned"]),
        "pinned_skipped_no_summary_count": len(result["pinned"]["skipped_no_summary"]),
        "pinned_failed_count": len(result["pinned"]["failed"]),
        "excluded_no_evidence_count": len(result["script"]["excluded_no_evidence"]),
        "segment_count": len(result["script"]["segments"]),
        # narration_attempted/succeeded/success_rate/episode_level_fallback/
        # narration_failures are all None when narration was disabled for
        # this run (--no-narration) — distinguishable from a real 0/0 run
        # (a narrated episode with zero story segments), which reports 0s.
        "narration_attempted": narration["narration_attempted"] if narration else None,
        "narration_succeeded": narration["narration_succeeded"] if narration else None,
        "narration_success_rate": narration["narration_success_rate"] if narration else None,
        "narration_episode_level_fallback": narration["episode_level_fallback"] if narration else None,
        "narration_failures": narration["narration_failures"] if narration else None,
        "qa_passed": qa["passed"],
        "qa_checks": qa["checks"],
        "synth_failed": result["synth_failed"],
        "episode_produced": result["episode_audio"] is not None,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data-dir", required=True, help="Directory for persistent state (dedup store, evidence store) and this run's output. Not inside the repo — this is runtime state, not source.")
    parser.add_argument("--date", default=date.today().isoformat(), help="Run date, ISO format (default: today).")
    parser.add_argument("--max-results-per-source", type=int, default=DEFAULT_MAX_RESULTS_PER_SOURCE)
    parser.add_argument(
        "--synth-delay-seconds", type=float, default=None,
        help=f"Pause between voice synthesis calls. Default: {DEFAULT_SYNTH_DELAY_SECONDS} s for the Gemini backend, to stay under "
        "Gemini TTS's real rate limit (confirmed live: a tight sequential loop with no delay hit HTTP 429s and read timeouts); "
        "0 for the edge backend, whose live bursts needed no pacing.",
    )
    parser.add_argument(
        "--dedup-method", choices=["embedding", "lexical"], default="embedding",
        help="How same-story duplicates are found. 'embedding' (default): one Gemini embedding call per story, needs "
        "GEMINI_API_KEY. 'lexical': word fingerprints computed locally, no key and no API calls; its threshold is "
        "provisional until --dedup-compare has been run on real days.",
    )
    parser.add_argument(
        "--dedup-compare", action="store_true",
        help="With --dedup-method embedding: also score every pair of the day's stories with the lexical method and "
        "write the agreement to report.json (dedup_comparison), to calibrate the lexical threshold on real data.",
    )
    parser.add_argument(
        "--show-name", default="Healthcare AI Briefing",
        help="Show name spoken in the intro and outro, used in the archive heading and in each feed item's title and GUID "
        "(so set it before the first published episode). Default: %(default)s.",
    )
    parser.add_argument(
        "--voice-backend", choices=["gemini", "edge"], default="gemini",
        help="'gemini' (default): Gemini TTS, stdlib only, uses the API key's TTS quota. 'edge': free Microsoft Edge voices via "
        f"edge_voice.py; needs `pip install {edge_voice.EDGE_TTS_REQUIREMENT}` and ffmpeg, uses an unofficial endpoint that can "
        "change without notice, and also writes episode.mp3. Embeddings still use GEMINI_API_KEY either way.",
    )
    parser.add_argument(
        "--embed-delay-seconds", type=float, default=DEFAULT_EMBED_DELAY_SECONDS,
        help="Pause between embedding calls, to stay under Gemini's per-minute request cap (a live run of 115 sequential calls lost 2 to 429s even with retries). 0 turns pacing off.",
    )
    parser.add_argument(
        "--no-narration", dest="enable_narration", action="store_false",
        help="Skip narrate.py entirely and ship the mechanical script_gen.py text as-is (e.g. for a cost-conscious run, or if the narration API is known to be down). Default: narration is enabled.",
    )
    parser.add_argument(
        "--narration-success-threshold", type=float, default=narrate.DEFAULT_SUCCESS_THRESHOLD,
        help="Fraction of attempted per-story narrations that must pass grounding for the episode to keep any of them — see narrate.py's docstring for why this is an episode-level, not just per-segment, threshold.",
    )
    parser.add_argument(
        "--no-audio-normalize", dest="normalize_audio", action="store_false",
        help="Skip per-segment peak normalization when assembling the full episode WAV (audio_synth.py's default target: 90%% of full scale). Default: normalization is enabled, so segments synthesized by separate Gemini TTS calls don't vary wildly in loudness.",
    )
    parser.add_argument(
        "--inter-segment-silence-ms", type=float, default=audio_synth.DEFAULT_INTER_SEGMENT_SILENCE_MS,
        help="Milliseconds of true silence inserted between consecutive segments in the assembled episode WAV (0 to disable). Default matches audio_synth.DEFAULT_INTER_SEGMENT_SILENCE_MS.",
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Ingest only (spends zero Gemini API quota — ingest never calls Gemini), then print an estimate of how many embedding/narration/TTS calls a real run with this exact config would make. Nothing is persisted, no evidence-pinning-mcp server is spawned. Does not require GEMINI_API_KEY. Run this before a real episode if you're unsure how expensive it would be.",
    )
    parser.add_argument(
        "--no-audio-cache", dest="audio_cache", action="store_false",
        help="Disable the per-segment synthesized-audio cache (<data-dir>/audio_cache). Default: enabled — a segment already successfully synthesized (by exact text, e.g. on an earlier failed run) is served from disk instead of spending Gemini TTS quota again. Not auto-pruned; see audio_synth.py's cache section.",
    )
    parser.add_argument(
        "--top-three-count", type=int, default=rank.DEFAULT_TOP_THREE_COUNT,
        help=f"How many throughline stories to select for the top-three segment (default: {rank.DEFAULT_TOP_THREE_COUNT}). Lower this (with --quick-hits-count) to shrink an episode's real TTS call count — the default-sized episode (10 selected stories, 14 synth calls) has repeatedly failed to complete in one pass against Gemini TTS's free-tier rate limit.",
    )
    parser.add_argument(
        "--quick-hits-count", type=int, default=rank.DEFAULT_QUICK_HITS_COUNT,
        help=f"How many additional stories to select for quick hits (default: {rank.DEFAULT_QUICK_HITS_COUNT}). See --top-three-count.",
    )
    parser.add_argument(
        "--text-only", action="store_true",
        help="Produce the day's text archive only: no narration and no audio synthesis, so the only Gemini calls are "
        "the per-item embeddings. Ingest, ranking, evidence pinning, script generation and the QA gate still run. "
        "The archive is written to <data-dir>/archive/<date>.{json,md} on every real run, with or without this flag.",
    )
    parser.add_argument(
        "--host-style", choices=["single", "dialogue"], default="single",
        help="'single' (default): today's one-narrator episode, unchanged. 'dialogue': every successfully-narrated story "
        "segment gets a second, Host-B interjection alongside Host A's grounded narration, synthesized as one two-voice "
        "clip. Host B's words are NEVER Gemini-generated — picked from a small fixed pool (narrate.REACTIVE_TEMPLATES) — "
        "so this adds no new hallucination surface to the grounding discipline --no-narration/narrate.py already "
        "enforce; it only changes how the audio sounds. Adds a small TTS cost (a few extra spoken seconds per story), "
        "not a new class of Gemini call.",
    )
    args = parser.parse_args()

    api_key = os.environ.get("GEMINI_API_KEY")
    needs_key = []
    if not args.dry_run:
        if args.dedup_method == "embedding":
            needs_key.append("embeddings (--dedup-method embedding; use --dedup-method lexical to avoid)")
        if args.enable_narration and not args.text_only:
            needs_key.append("narration (use --no-narration to avoid)")
        if args.voice_backend == "gemini" and not args.text_only:
            needs_key.append("Gemini TTS (use --voice-backend edge to avoid)")
    if needs_key and not api_key:
        print("GEMINI_API_KEY must be set for: " + "; ".join(needs_key), file=sys.stderr)
        return 2

    os.makedirs(args.data_dir, exist_ok=True)
    registry_path = os.path.join(HERE, "..", "config", "sources.json")
    store_path = os.path.join(args.data_dir, "dedup_store.json")
    evidence_store_path = os.path.join(args.data_dir, "evidence_store")
    episode_dir = os.path.join(args.data_dir, "episodes", args.date)

    registry = source_registry.load_registry(registry_path)
    store = dedup_store.load_store(store_path)  # already returns a fresh {"entries": []} store if store_path doesn't exist yet

    if args.dry_run:
        # No evidence_client needed: dry_run=True returns before run_episode()
        # ever touches it, so there's no reason to spawn (or require built)
        # the evidence-pinning-mcp subprocess just to answer a cost question.
        result = run_episode(
            args.date, registry, store, None, api_key,
            max_results_per_source=args.max_results_per_source, dry_run=True,
            top_three_count=args.top_three_count, quick_hits_count=args.quick_hits_count,
            text_only=args.text_only,
        )
        print(json.dumps(result, indent=2))
        return 0

    edge = args.voice_backend == "edge"
    synth_delay_seconds = args.synth_delay_seconds
    if synth_delay_seconds is None:
        synth_delay_seconds = 0.0 if edge else DEFAULT_SYNTH_DELAY_SECONDS

    voice_kwargs = {}
    if edge and not args.text_only:
        # Fail before ingest, embeddings or evidence pinning spend anything.
        try:
            edge_voice.check_available()
        except edge_voice.VoiceBackendUnavailable as e:
            print(f"--voice-backend edge: {e}", file=sys.stderr)
            return 2
        synth_fn, synth_dialogue_fn = edge_voice.make_synth_fns()
        voice_kwargs = {"synth_fn": synth_fn, "synth_dialogue_fn": synth_dialogue_fn}

    # The audio cache is keyed on segment text only, so each backend gets its own
    # directory: an edge episode must never pick up a Gemini-voiced segment.
    cache_root = os.path.join(args.data_dir, "audio_cache")
    synth_cache_dir = (os.path.join(cache_root, "edge") if edge else cache_root) if args.audio_cache else None

    with evidence_pinning_client.EvidencePinningClient(store_path=evidence_store_path) as client:
        result = run_episode(
            args.date, registry, store, client, api_key,
            max_results_per_source=args.max_results_per_source, synth_delay_seconds=synth_delay_seconds,
            enable_narration=args.enable_narration, narration_success_threshold=args.narration_success_threshold,
            normalize_audio=args.normalize_audio, inter_segment_silence_ms=args.inter_segment_silence_ms,
            synth_cache_dir=synth_cache_dir,
            top_three_count=args.top_three_count, quick_hits_count=args.quick_hits_count,
            host_style=args.host_style, text_only=args.text_only, embed_delay_seconds=args.embed_delay_seconds,
            show_name=args.show_name, dedup_method=args.dedup_method, dedup_compare=args.dedup_compare,
            **voice_kwargs,
        )

    dedup_store.save_store(result["store"], store_path)

    os.makedirs(episode_dir, exist_ok=True)
    report = _report_json(result)
    report["voice_backend"] = args.voice_backend

    mp3_failed = False
    if edge and result["episode_audio"] is not None:
        try:
            mp3 = edge_voice.wav_to_mp3(result["episode_audio"]["full_episode_wav"])
        except edge_voice.VoiceBackendError as e:
            report["episode_mp3_error"] = str(e)
            mp3_failed = True
        else:
            with open(os.path.join(episode_dir, "episode.mp3"), "wb") as f:
                f.write(mp3)
            report["episode_mp3_bytes"] = len(mp3)

    with open(os.path.join(episode_dir, "report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    # The full script (unlike report.json's counts-only summary) is what
    # distribute.py (Phase 8b) needs to build a feed description and vault
    # note from real story content — persisted here since script.json's
    # segments are plain JSON-safe dicts (no raw audio bytes), the same
    # "pure data out, caller decides what to persist" boundary every
    # other stage already draws.
    with open(os.path.join(episode_dir, "script.json"), "w", encoding="utf-8") as f:
        json.dump(result["script"], f, indent=2)

    archive.write_archive(
        result["archive_entries"],
        archive.render_markdown(result["archive_entries"], args.date, show_name=result["script"]["show_name"]),
        os.path.join(args.data_dir, "archive"), args.date,
    )

    if result["episode_audio"] is not None:
        with open(os.path.join(episode_dir, "episode.wav"), "wb") as f:
            f.write(result["episode_audio"]["full_episode_wav"])

    print(json.dumps(report, indent=2))
    if args.text_only:
        return 0 if report["qa_passed"] else 1
    if mp3_failed:
        return 1
    return 0 if report["episode_produced"] else 1


if __name__ == "__main__":
    sys.exit(main())
