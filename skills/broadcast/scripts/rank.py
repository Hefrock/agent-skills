#!/usr/bin/env python3
"""Rank / story-selection stage for the daily healthcare AI briefing
(Phase 3c) — the piece source_registry.py's docstring calls out as "the
ranking stage's job, not this module's": combining relevance_score,
topic_scope, and dedup classification into the two segments the handoff's
episode structure names — "top three" (throughline-anchored) and "quick
hits" (everything else healthcare-AI-relevant).

Pure data transformation, no I/O and no network calls, same discipline as
every other stage in this pipeline: embeddings are computed elsewhere
(dedup_store.embed_text, a network call) and passed in already-computed,
same as dedup_store's own functions expect. This module's only job is to
combine primitives that already exist and are already independently
tested (source_registry.score_source_item/classify_topic_scope,
dedup_store.classify_story/record_story/canonicalize_id) — it doesn't
reimplement any of them.

Segment sizes: "top three" throughline slots is a real constraint (named
in source_registry.py's docstring, itself from the design handoff).
"Quick hits" count has no handoff-specified number — DEFAULT_QUICK_HITS
below is a documented judgment call, not a validated one, exactly like
source_registry.py's authority floors and half-lives; revisit once a real
run's output can be judged against actual episodes.

If there are fewer than top_three_count throughline stories on a given
day, top_three is simply shorter — it is never backfilled with
broad_industry stories to hit a fixed count. A throughline story that
doesn't make the top-three cut (there were more than top_three_count
that day) competes for a quick_hits slot on the same relevance_score
footing as broad_industry stories, rather than being dropped outright.

stdlib only, matching this repo's other reference tooling.
"""

import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dedup_store  # noqa: E402
import source_registry  # noqa: E402

DEFAULT_TOP_THREE_COUNT = 3
DEFAULT_QUICK_HITS_COUNT = 7
# At most this many top stories from one source. On 2026-12-18 all three
# top stories were ONC blog posts. None lifts the limit.
DEFAULT_TOP_THREE_PER_SOURCE = 1
# A top story must score at least this. Regulatory and peer-reviewed items
# (floor 0.9) always clear it; news and agency-blog items (floor 0.4,
# 3-day half-life) clear it for about 4.7 days. Provisional: set after an
# 11-day-old ONC post (0.447) led the 2026-12-18 replay over 0.998 papers.
DEFAULT_TOP_STORY_MIN_SCORE = 0.6
# At most this many quick hits from one source. 6 of 7 quick hits in the
# 2026-12-18 draft were STAT (same-day news scores 1.0, a day-old paper
# 0.998). None lifts the limit.
DEFAULT_QUICK_HITS_PER_SOURCE = 2


def rank_stories(
    items: list[dict],
    embeddings: list[list[float]],
    registry: dict,
    store: dict,
    current_date: str,
    top_three_count: int = DEFAULT_TOP_THREE_COUNT,
    quick_hits_count: int = DEFAULT_QUICK_HITS_COUNT,
    retention_days: int = dedup_store.DEFAULT_RETENTION_DAYS,
    similarity_threshold: float = dedup_store.DEFAULT_SIMILARITY_THRESHOLD,
    top_three_per_source: int | None = DEFAULT_TOP_THREE_PER_SOURCE,
    top_story_min_score: float = DEFAULT_TOP_STORY_MIN_SCORE,
    quick_hits_per_source: int | None = DEFAULT_QUICK_HITS_PER_SOURCE,
) -> dict:
    """items is a list of ingest.py-shaped normalized items (any source);
    embeddings[i] must be the pre-computed embedding for items[i] (same
    convention as dedup_store.classify_story — this function never calls
    embed_text itself). registry is a loaded config/sources.json (via
    source_registry.load_registry). store is a loaded dedup store (via
    dedup_store.load_store) — this function prunes it, classifies every
    item against it, and records every surviving (non-duplicate) item
    into it; the caller is expected to persist the returned store via
    dedup_store.save_store(), same as every other stateful step in this
    pipeline leaves persistence to the caller.

    Returns:
      {
        "top_three": [...],       # throughline items, highest score first
        "quick_hits": [...],      # everything else selected, highest score first
        "not_selected": [...],    # considered, not a duplicate, but cut for space
        "dropped_duplicates": [...],  # same_day_duplicate — never shown, never selected
        "already_aired": [...],   # matched a story that aired on an earlier day — never selected again
        "off_topic": [...],       # category requires a topic match and the item has no AI term or keyword
        "store": {...},           # updated store; caller must save_store() it
      }

    Every selected story (top_three + quick_hits) is marked aired in the
    returned store (aired_dates on its entry). A later run that matches an
    aired entry, by canonical ID or by similarity, puts the item in
    already_aired instead of selecting it again. Before this, a story only
    seen (not selected) and a story that aired were the same to the store,
    so ONC posts that stay in their feed for months led every episode. A
    story seen but never selected can still air later. The aired mark
    only persists if the caller saves the store, which the episode
    workflow does only when an episode is published.

    Top stories are chosen in two passes, both requiring a score of at
    least top_story_min_score and at most top_three_per_source per source:
    first throughline (keyword) items, best first; then, for any slot
    still empty, the best remaining items of any topic. The chosen top
    stories are returned in score order. Everything not chosen competes
    for quick hits, at most quick_hits_per_source per source.

    Items from every source not opted out of require_topic_match in
    config/sources.json must match the show's topic (source_registry.matches_show_topic: an AI
    term or a throughline keyword) or go to off_topic. The check runs after
    duplicate detection, so a syndicated copy of an off-topic story is
    still reported as a duplicate; off-topic items are not recorded in
    the store.

    Every surviving item in top_three/quick_hits/not_selected carries the
    original ingest.py fields plus: canonical_id, relevance_score,
    topic_scope, and dedup (the raw classify_story() result — "new" or
    "rolling_followup", since "same_day_duplicate" items are filtered out
    into dropped_duplicates instead).

    Raises ValueError if items and embeddings aren't the same length —
    fail loudly here rather than silently misaligning story N with
    embedding N+1 three lines later."""
    if len(items) != len(embeddings):
        raise ValueError(f"items and embeddings must be the same length, got {len(items)} and {len(embeddings)}")

    store = dedup_store.prune_old_entries(store, current_date, retention_days)

    same_day_entries: list[dict] = []
    dropped_duplicates: list[dict] = []
    already_aired: list[dict] = []
    off_topic: list[dict] = []
    aired_story_ids = {e["story_id"] for e in store["entries"] if e.get("aired_dates")}
    throughline_candidates: list[dict] = []
    broad_candidates: list[dict] = []

    for item, embedding in zip(items, embeddings):
        canonical_id = dedup_store.canonicalize_id(item["url"], item.get("id_hint"))
        # A future-dated published_date (clock skew, a regulatory effective
        # date) is clamped to "brand new" rather than raising — this is a
        # batch stage over data another stage already validated at ingest
        # time; one odd date shouldn't take down the whole day's ranking.
        age_days = max(0, (date.fromisoformat(current_date) - date.fromisoformat(item["published_date"])).days)
        score = source_registry.score_source_item(registry, item["source_key"], age_days)
        scope = source_registry.classify_topic_scope(f"{item['title']} {item['summary']}", registry["throughline_keywords"])
        dedup_result = dedup_store.classify_story(
            canonical_id, item["title"], embedding, store, current_date, same_day_entries, similarity_threshold
        )

        ranked_item = {
            **item,
            "canonical_id": canonical_id,
            "relevance_score": score,
            "topic_scope": scope,
            "dedup": dedup_result,
        }

        if dedup_result["classification"] == "same_day_duplicate":
            dropped_duplicates.append(ranked_item)
            continue
        if dedup_result["classification"] == "rolling_followup" and dedup_result["matched_story_id"] in aired_story_ids:
            already_aired.append(ranked_item)
            # Still in its feed: keep the aired entry from aging out of the
            # retention window. No entry of its own is recorded, so a copy
            # at another URL keeps matching the aired one.
            store = dedup_store.touch(store, dedup_result["matched_story_id"], current_date)
            continue

        same_day_entries.append({
            "story_id": dedup_store.story_id(canonical_id),
            "canonical_id": canonical_id,
            "title": item["title"],
            "embedding": embedding,
        })
        if source_registry.source_requires_topic_match(registry, item["source_key"]) and not source_registry.matches_show_topic(
            f"{item['title']} {item['summary']}", registry
        ):
            off_topic.append(ranked_item)
            continue
        store = dedup_store.record_story(store, canonical_id, item["title"], embedding, current_date)

        if scope == "throughline":
            throughline_candidates.append(ranked_item)
        else:
            broad_candidates.append(ranked_item)

    # Highest score first; among ties, the more recently published item
    # first — ISO date strings sort lexicographically the same as
    # chronologically, so this needs no parsing.
    sort_key = lambda x: (x["relevance_score"], x["published_date"])  # noqa: E731

    throughline_candidates.sort(key=sort_key, reverse=True)
    broad_candidates.sort(key=sort_key, reverse=True)
    top_three: list[dict] = []
    per_source: dict[str, int] = {}
    for pool in (throughline_candidates, broad_candidates):
        for candidate in pool:
            if len(top_three) == top_three_count:
                break
            if candidate["relevance_score"] < top_story_min_score:
                continue
            if top_three_per_source is not None and per_source.get(candidate["source_key"], 0) >= top_three_per_source:
                continue
            top_three.append(candidate)
            per_source[candidate["source_key"]] = per_source.get(candidate["source_key"], 0) + 1
    top_three.sort(key=sort_key, reverse=True)
    top_ids = {x["canonical_id"] for x in top_three}

    quick_hits_pool = [x for x in throughline_candidates + broad_candidates if x["canonical_id"] not in top_ids]
    quick_hits_pool.sort(key=sort_key, reverse=True)
    quick_hits: list[dict] = []
    quick_per_source: dict[str, int] = {}
    for candidate in quick_hits_pool:
        if len(quick_hits) == quick_hits_count:
            break
        if quick_hits_per_source is not None and quick_per_source.get(candidate["source_key"], 0) >= quick_hits_per_source:
            continue
        quick_hits.append(candidate)
        quick_per_source[candidate["source_key"]] = quick_per_source.get(candidate["source_key"], 0) + 1

    selected_canonical_ids = {x["canonical_id"] for x in top_three} | {x["canonical_id"] for x in quick_hits}
    not_selected = [x for x in throughline_candidates + broad_candidates if x["canonical_id"] not in selected_canonical_ids]

    for item in top_three + quick_hits:
        store = dedup_store.mark_aired(store, item["canonical_id"], current_date)

    return {
        "top_three": top_three,
        "quick_hits": quick_hits,
        "not_selected": not_selected,
        "dropped_duplicates": dropped_duplicates,
        "already_aired": already_aired,
        "off_topic": off_topic,
        "store": store,
    }


def summarize_source_utilization(rank_result: dict) -> dict:
    """Per-source breakdown of what happened to every candidate this run —
    not a hardcoded "expected vendors" checklist (that kind of list goes
    stale and only ever catches gaps someone already thought to define,
    see this project's own broadcast-coverage-review discussion), just an
    honest summary of data rank_stories() already computed. Pure
    observability, not a QA gate: nothing here fails a run or blocks
    episode_produced — a source legitimately having zero candidates on a
    given day (nothing newsworthy happened) looks identical in this
    summary to a source being structurally starved by scoring, and only a
    human looking at the trend across multiple days' report.json files
    (this function only ever sees one run) can tell those apart. That
    rolling view is a deliberately separate, not-yet-built next step, not
    something this function tries to fake from a single run's data.

    Takes rank_stories()'s own return dict directly, so it always reflects
    exactly what that run's selection actually did — no separate pass
    over the original items list, no chance of drifting out of sync with
    the real selection logic.

    "candidates" here means everything that survived same-day-duplicate
    filtering and was actually scored/classified (top_three + quick_hits
    + not_selected) — dropped_duplicates is reported separately since a
    same-day duplicate was never an independent candidate in the first
    place, just a repeat of a story another item (possibly from the same
    source, possibly from a different one) already represented that day.

    Returns {source_key: {"candidates", "selected_top_three",
    "selected_quick_hits", "selected_total", "not_selected",
    "dropped_duplicates", "selection_rate"}, ...} — selection_rate is
    selected_total / candidates, or None when candidates is 0 (avoids a
    misleading 0.0 that looks like "every candidate lost" rather than
    "there were no candidates to begin with")."""
    by_source: dict = {}

    def bucket(source_key: str) -> dict:
        return by_source.setdefault(source_key, {
            "candidates": 0, "selected_top_three": 0, "selected_quick_hits": 0,
            "selected_total": 0, "not_selected": 0, "dropped_duplicates": 0,
            "already_aired": 0, "off_topic": 0,
        })

    for item in rank_result["top_three"]:
        b = bucket(item["source_key"])
        b["candidates"] += 1
        b["selected_top_three"] += 1
        b["selected_total"] += 1

    for item in rank_result["quick_hits"]:
        b = bucket(item["source_key"])
        b["candidates"] += 1
        b["selected_quick_hits"] += 1
        b["selected_total"] += 1

    for item in rank_result["not_selected"]:
        b = bucket(item["source_key"])
        b["candidates"] += 1
        b["not_selected"] += 1

    for item in rank_result["dropped_duplicates"]:
        bucket(item["source_key"])["dropped_duplicates"] += 1

    for item in rank_result.get("already_aired", []):
        bucket(item["source_key"])["already_aired"] += 1

    for item in rank_result.get("off_topic", []):
        bucket(item["source_key"])["off_topic"] += 1

    for stats in by_source.values():
        stats["selection_rate"] = (stats["selected_total"] / stats["candidates"]) if stats["candidates"] else None

    return by_source
