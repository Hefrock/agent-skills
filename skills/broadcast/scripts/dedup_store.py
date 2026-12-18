#!/usr/bin/env python3
"""Rolling dedup / story-continuity store for the daily healthcare AI briefing.

Two dedup layers, per the design handoff:

  - Same-day: canonical ID exact-match first (DOI/PMID/URL), then embedding
    similarity for near-duplicates — catches two outlets covering the same
    story on the same day. A true duplicate: drop it, don't cite it twice.
  - Rolling window (default 14 days): catches a story still trending days
    later, so the ingest stage can mark it a follow-up rather than
    re-reporting it as new. NOT a duplicate to drop — a classification
    signal for the script-generation stage to use.

Deliberately skill-specific, not shared infrastructure — an earlier version
of this design assumed a "paper-scout" skill existed to share this store
with; it doesn't exist anywhere in this repo, so this store only ever serves
this skill. Lives entirely outside the Obsidian vault (no query dependency
on vault search, which has a confirmed-reproducible frontmatter parser bug
unrelated to this skill but relevant to why nothing here touches it).

Embedding generation is deliberately NOT part of this module. Every
similarity check here takes a pre-computed embedding vector (a list of
floats) as a plain argument — matching and storage logic never calls out to
a network. embed_text() is the one function that does, kept separate so
match logic can be unit-tested with small synthetic vectors instead of
requiring a live embeddings API call. The pipeline is expected to call
embed_text() once per ingested item and pass the result in.

stdlib only, matching this repo's other reference tooling — no numpy; at the
vector dimensions and daily item volumes this pipeline deals with, plain
Python cosine similarity is fast enough and keeps this dependency-free.
"""

import hashlib
import json
import math
import os
import re
import sys
import time
import urllib.request
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gemini_retry  # noqa: E402

DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+")
PMID_URL_RE = re.compile(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", re.IGNORECASE)

DEFAULT_RETENTION_DAYS = 14
DEFAULT_SIMILARITY_THRESHOLD = 0.92


# ── Canonical ID (same shape as evidence-pinning-mcp's, reimplemented in
#    Python rather than shared across a TypeScript/Python boundary — see the
#    module docstring) ─────────────────────────────────────────────────────

def canonicalize_id(url: str, id_hint: str | None = None) -> str:
    """DOI/PMID/docket extraction from a URL or id_hint, falling back to a
    hash of the URL itself when none are present. Deterministic, no I/O.
    docket: (an FDA/regulations.gov docket number, e.g. FDA-2026-D-0042)
    is recognized the same way as doi:/pmid: — it's a stable,
    human-citable identifier a regulatory document ingest adapter can
    supply, not something extractable from the URL itself the way a DOI
    or PMID is."""
    if id_hint:
        if id_hint.startswith("doi:"):
            return f"doi:{id_hint[4:].lower()}"
        if id_hint.startswith("pmid:"):
            return f"pmid:{id_hint[5:]}"
        if id_hint.startswith("docket:"):
            return f"docket:{id_hint[7:]}"
    doi_match = DOI_RE.search(url)
    if doi_match:
        return f"doi:{doi_match.group(0).lower()}"
    pmid_match = PMID_URL_RE.search(url)
    if pmid_match:
        return f"pmid:{pmid_match.group(1)}"
    digest = hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]
    return f"url:{digest}"


# ── Pure vector math ─────────────────────────────────────────────────────

# ── No-key lexical fingerprints (the alternative to Gemini embeddings) ──
#
# The podcast's voices no longer use Google, so the embedding call per story
# was the last thing that needed GEMINI_API_KEY. A fingerprint is a bag of
# content words and adjacent word pairs from title + summary, compared by
# the same cosine similarity. Canonical-ID matching (classify_story) already
# catches the same item twice; similarity only has to catch the same story
# at a different URL. DEFAULT_LEXICAL_SIMILARITY_THRESHOLD is provisional,
# chosen to be about as strict as the embedding threshold (near-identical
# text only) until compare_methods() has been run on real days.

DEFAULT_LEXICAL_SIMILARITY_THRESHOLD = 0.8

_STOPWORDS = frozenset("""
a about above after again against all also am an and any are as at be because been before being below between
both but by can could did do does doing down during each few for from further had has have having he her here hers
him his how i if in into is it its itself just me more most my new no nor not now of off on once only or other our
ours out over own said same says she should so some such than that the their theirs them then there these they
this those through to too under until up very via was we were what when where which while who whom why will with
would you your
""".split())
_WORD_RE = re.compile(r"[a-z0-9]+")


def _content_words(text: str) -> list[str]:
    words = []
    for word in _WORD_RE.findall(text.lower()):
        if word in _STOPWORDS or (len(word) < 2 and not word.isdigit()):
            continue
        if len(word) > 3 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
            word = word[:-1]  # crude plural folding: "hospitals" and "hospital" match
        words.append(word)
    return words


def lexical_fingerprint(text: str) -> dict[str, int]:
    """Counts of content words and adjacent content-word pairs. Pure."""
    words = _content_words(text)
    counts: dict[str, int] = {}
    for token in words + [f"{a} {b}" for a, b in zip(words, words[1:])]:
        counts[token] = counts.get(token, 0) + 1
    return counts


def embed_lexical(text: str, api_key=None) -> dict[str, int]:
    """Drop-in for embed_text's (text, api_key) signature; needs no key."""
    return lexical_fingerprint(text)


def cosine_similarity(a, b) -> float:
    """Cosine similarity of two dense vectors (lists) or two sparse
    fingerprints (dicts). A vector and a fingerprint come from different
    methods and are never comparable: 0.0, so state saved by one method is
    never matched against the other."""
    if isinstance(a, dict) or isinstance(b, dict):
        if not (isinstance(a, dict) and isinstance(b, dict)) or not a or not b:
            return 0.0
        dot = sum(count * b.get(token, 0) for token, count in a.items())
        norm_a = math.sqrt(sum(c * c for c in a.values()))
        norm_b = math.sqrt(sum(c * c for c in b.values()))
        return dot / (norm_a * norm_b) if norm_a and norm_b else 0.0
    if len(a) != len(b):
        raise ValueError(f"Embedding dimension mismatch: {len(a)} vs {len(b)}")
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


# ── Store shape ───────────────────────────────────────────────────────────
#
# {
#   "entries": [
#     {
#       "story_id": "<sha256 of canonical_id>[:16]",
#       "canonical_id": "doi:... | pmid:... | url:...",
#       "title": "...",
#       "embedding": [0.1, ...],
#       "first_seen_date": "YYYY-MM-DD",
#       "last_seen_date": "YYYY-MM-DD",
#       "run_ids": ["YYYY-MM-DD", ...]   # every run that surfaced this story
#     },
#     ...
#   ]
# }

def story_id(canonical_id: str) -> str:
    """Public since rank.py needs to build same_day_entries dicts (which
    require a story_id, per classify_story's contract) for items it hasn't
    persisted yet — record_story() also uses this internally so a
    freshly-added entry's story_id always matches what a same-run caller
    would compute for the same canonical_id."""
    return hashlib.sha256(canonical_id.encode("utf-8")).hexdigest()[:16]


def load_store(path: str) -> dict:
    if not os.path.exists(path):
        return {"entries": []}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_store(store: dict, path: str) -> None:
    """Atomic write — temp file in the same dir, then rename — so a run that
    dies mid-write never leaves a corrupt store for the next run to load."""
    directory = os.path.dirname(os.path.abspath(path)) or "."
    os.makedirs(directory, exist_ok=True)
    tmp_path = f"{path}.tmp-{os.getpid()}-{int(time.time() * 1000)}"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(store, f, indent=2)
    os.replace(tmp_path, path)


def prune_old_entries(store: dict, current_date: str, retention_days: int = DEFAULT_RETENTION_DAYS) -> dict:
    """Drop entries whose last_seen_date has fallen outside the retention
    window. Call this once per run before classifying new items, so the
    store stays bounded and old entries don't linger forever as phantom
    rolling-window matches."""
    cutoff = date.fromisoformat(current_date) - timedelta(days=retention_days)
    kept = [e for e in store["entries"] if date.fromisoformat(e["last_seen_date"]) >= cutoff]
    return {"entries": kept}


# ── Classification ───────────────────────────────────────────────────────

def classify_story(
    canonical_id: str,
    title: str,
    embedding: list[float],
    store: dict,
    current_date: str,
    same_day_entries: list[dict] | None = None,
    similarity_threshold: float = DEFAULT_SIMILARITY_THRESHOLD,
) -> dict:
    """Classify one ingested item against everything already seen.

    same_day_entries: entries already recorded THIS run (before this item),
    passed separately from `store` because they may not be saved yet — the
    caller is expected to accumulate these across a single run and pass the
    growing list in, then merge them into `store` at the end of the run via
    record_story(). Same-day matches take priority over rolling-window
    matches: a story matched today is a duplicate to drop outright, not a
    follow-up.

    Returns one of:
      {"classification": "new"}
      {"classification": "same_day_duplicate", "matched_story_id": ..., "matched_title": ...,
       "match": "canonical_id" | "similarity", "similarity": float | None}
      {"classification": "rolling_followup", "matched_story_id": ..., "matched_title": ...,
       "first_seen_date": ..., "days_since_first_seen": N}
    """
    same_day_entries = same_day_entries or []

    # Same-day: canonical ID exact match first, then embedding similarity.
    for entry in same_day_entries:
        if entry["canonical_id"] == canonical_id:
            return {"classification": "same_day_duplicate", "matched_story_id": entry["story_id"], "matched_title": entry["title"],
                    "match": "canonical_id", "similarity": None}
    for entry in same_day_entries:
        similarity = cosine_similarity(embedding, entry["embedding"])
        if similarity >= similarity_threshold:
            return {"classification": "same_day_duplicate", "matched_story_id": entry["story_id"], "matched_title": entry["title"],
                    "match": "similarity", "similarity": round(similarity, 4)}

    # Rolling window: same idea, against the persisted store (already pruned
    # to the retention window by the caller via prune_old_entries).
    for entry in store["entries"]:
        if entry["canonical_id"] == canonical_id:
            return _rolling_followup(entry, current_date)
    for entry in store["entries"]:
        if cosine_similarity(embedding, entry["embedding"]) >= similarity_threshold:
            return _rolling_followup(entry, current_date)

    return {"classification": "new"}


def _rolling_followup(entry: dict, current_date: str) -> dict:
    days_since = (date.fromisoformat(current_date) - date.fromisoformat(entry["first_seen_date"])).days
    return {
        "classification": "rolling_followup",
        "matched_story_id": entry["story_id"],
        "matched_title": entry["title"],
        "first_seen_date": entry["first_seen_date"],
        "days_since_first_seen": days_since,
    }


def record_story(store: dict, canonical_id: str, title: str, embedding: list[float], current_date: str) -> dict:
    """Add a new entry, or update last_seen_date/run_ids on an existing one
    (a rolling-window match, or a repeat call for the same story within a
    run). Returns the updated store; does not write to disk."""
    sid = story_id(canonical_id)
    for entry in store["entries"]:
        if entry["story_id"] == sid:
            entry["last_seen_date"] = current_date
            if current_date not in entry["run_ids"]:
                entry["run_ids"].append(current_date)
            return store
    store["entries"].append({
        "story_id": sid,
        "canonical_id": canonical_id,
        "title": title,
        "embedding": embedding,
        "first_seen_date": current_date,
        "last_seen_date": current_date,
        "run_ids": [current_date],
    })
    return store


def touch(store: dict, story_id_value: str, current_date: str) -> dict:
    """Update last_seen_date on an existing entry by story_id. Used for an
    item blocked as already aired: it is still in its feed, so its aired
    entry must not age out of the 14-day window (it would air again)."""
    for entry in store["entries"]:
        if entry["story_id"] == story_id_value:
            entry["last_seen_date"] = max(entry["last_seen_date"], current_date)
            return store
    return store


def mark_aired(store: dict, canonical_id: str, current_date: str) -> dict:
    """Record that this story aired on current_date. The entry must already
    exist (rank_stories() records every surviving item before selecting).
    Entries from state saved before this field existed have no
    aired_dates and count as never aired."""
    sid = story_id(canonical_id)
    for entry in store["entries"]:
        if entry["story_id"] == sid:
            dates = entry.setdefault("aired_dates", [])
            if current_date not in dates:
                dates.append(current_date)
            return store
    raise KeyError(f"no store entry for {canonical_id}; record_story() it first")


# ── Calibration ─────────────────────────────────────────────────────────

def compare_methods(
    texts: list[str],
    embeddings: list[list[float]],
    embedding_threshold: float = DEFAULT_SIMILARITY_THRESHOLD,
    lexical_thresholds: tuple = (0.5, 0.6, 0.7, 0.8, 0.9),
    top: int = 10,
) -> dict:
    """For one day's items, which pairs does each method call duplicates?
    The embedding method is the reference (it is what ran until now), not
    ground truth. Returns pair counts, per-lexical-threshold agreement with
    the embedding decisions, and the most lexically similar pairs with both
    scores, so the threshold can be chosen from real data. Pure."""
    if len(texts) != len(embeddings):
        raise ValueError(f"texts and embeddings must be the same length, got {len(texts)} and {len(embeddings)}")
    fingerprints = [lexical_fingerprint(t) for t in texts]
    pairs = []
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            pairs.append((i, j, cosine_similarity(embeddings[i], embeddings[j]), cosine_similarity(fingerprints[i], fingerprints[j])))
    reference = {(i, j) for i, j, emb, _ in pairs if emb >= embedding_threshold}
    rows = []
    for threshold in lexical_thresholds:
        lexical = {(i, j) for i, j, _, lex in pairs if lex >= threshold}
        rows.append({"threshold": threshold, "duplicates": len(lexical), "both": len(lexical & reference),
                     "embedding_only": len(reference - lexical), "lexical_only": len(lexical - reference)})
    ranked = sorted(pairs, key=lambda p: (p[3], p[2]), reverse=True)[:top]
    return {
        "pairs": len(pairs),
        "embedding_threshold": embedding_threshold,
        "embedding_duplicates": len(reference),
        "lexical": rows,
        "top_pairs": [{"a": i, "b": j, "embedding": round(emb, 3), "lexical": round(lex, 3),
                       "a_text": texts[i][:90], "b_text": texts[j][:90]} for i, j, emb, lex in ranked],
    }


# ── Network wrapper (not used by anything above) ────────────────────────

def embed_text(
    text: str,
    api_key: str,
    model: str = "gemini-embedding-001",
    timeout: float = 15.0,
    max_attempts: int = 5,
    backoff_base_seconds: float = 5.0,
) -> list[float]:
    """Call the Gemini API's embedContent endpoint. The one function in this
    module that touches the network — kept separate so everything above can
    be unit-tested without it. Requires outbound access to
    generativelanguage.googleapis.com; will fail under a default-deny egress
    policy that hasn't allowlisted that host (see mcp/evidence-pinning's
    README for the same class of constraint).

    Retries HTTP 429 and read timeouts (and nothing else) up to max_attempts
    times, honoring the server's Retry-After when it sends one, via the same
    gemini_retry policy narration and TTS use. Added after a live run
    (2026-12-17, 95 embeddings in about 36 seconds) got one 429 and, with a
    single attempt, lost that story from the day's ranking. A second live run
    (115 embeddings) still lost 2 to 429s that outlasted 4 attempts with
    2/4/8 s waits, which looks like a per-minute window, so the defaults now
    wait 5/10/20/40 s (75 s) before giving up; orchestrate also paces the
    calls so the window is rarely hit at all. Retries are not counted in
    orchestrate's call_counts, so those remain a lower bound on quota
    used."""""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:embedContent?key={api_key}"
    payload = json.dumps({"content": {"parts": [{"text": text}]}}).encode("utf-8")
    for attempt in range(max_attempts):
        try:
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            return body["embedding"]["values"]
        except Exception as e:
            if attempt == max_attempts - 1 or not gemini_retry.is_retryable(e):
                raise
            time.sleep(gemini_retry.retry_delay_seconds(e, attempt, backoff_base_seconds))
