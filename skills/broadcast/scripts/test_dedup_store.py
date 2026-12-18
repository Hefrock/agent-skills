#!/usr/bin/env python3
"""
Unit tests for dedup_store.py.

Covers canonical ID extraction (DOI/PMID/URL fallback), cosine similarity,
same-day vs. rolling-window classification (including that same-day always
wins over a rolling match, and that the exact-ID path and the embedding
path both work independently), pruning, and store persistence (atomic
write, round-trip). embed_text() — the one network-touching function — is
deliberately not covered here; everything else in the module takes
pre-computed embedding vectors as plain arguments, which is the entire
point of the split (see the module docstring).

Stdlib only (unittest). Run: python test_dedup_store.py
"""

import importlib.util
import json
import os
import shutil
import sys
import tempfile
import unittest
import urllib.error
from email.message import Message
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "dedup_store.py")

spec = importlib.util.spec_from_file_location("dedup_store", SCRIPT)
dedup_store = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dedup_store)


def vec(*values):
    return list(values)


class StoryId(unittest.TestCase):
    def test_deterministic(self):
        self.assertEqual(dedup_store.story_id("doi:10.1/a"), dedup_store.story_id("doi:10.1/a"))

    def test_different_ids_hash_differently(self):
        self.assertNotEqual(dedup_store.story_id("doi:10.1/a"), dedup_store.story_id("doi:10.1/b"))

    def test_matches_what_record_story_assigns(self):
        # rank.py builds same_day_entries dicts with this before the item is
        # persisted — must match record_story()'s own assignment exactly.
        store = dedup_store.record_story({"entries": []}, "doi:10.1/a", "Title A", vec(1, 0, 0), "2026-09-01")
        self.assertEqual(store["entries"][0]["story_id"], dedup_store.story_id("doi:10.1/a"))


class CanonicalizeId(unittest.TestCase):
    def test_extracts_doi_from_url(self):
        self.assertEqual(dedup_store.canonicalize_id("https://doi.org/10.1000/xyz1"), "doi:10.1000/xyz1")

    def test_extracts_pmid_from_pubmed_url(self):
        self.assertEqual(dedup_store.canonicalize_id("https://pubmed.ncbi.nlm.nih.gov/12345678"), "pmid:12345678")

    def test_falls_back_to_url_hash(self):
        result = dedup_store.canonicalize_id("https://statnews.com/some-article")
        self.assertTrue(result.startswith("url:"))

    def test_url_hash_is_deterministic(self):
        a = dedup_store.canonicalize_id("https://statnews.com/x")
        b = dedup_store.canonicalize_id("https://statnews.com/x")
        self.assertEqual(a, b)

    def test_different_urls_hash_differently(self):
        a = dedup_store.canonicalize_id("https://statnews.com/x")
        b = dedup_store.canonicalize_id("https://statnews.com/y")
        self.assertNotEqual(a, b)

    def test_id_hint_forces_doi_over_url_parsing(self):
        result = dedup_store.canonicalize_id("https://example.com/report", id_hint="doi:10.2000/forced")
        self.assertEqual(result, "doi:10.2000/forced")

    def test_id_hint_forces_pmid(self):
        result = dedup_store.canonicalize_id("https://example.com/report", id_hint="pmid:999")
        self.assertEqual(result, "pmid:999")

    def test_doi_lowercased(self):
        result = dedup_store.canonicalize_id("https://doi.org/10.1000/XYZ1")
        self.assertEqual(result, "doi:10.1000/xyz1")

    def test_id_hint_forces_docket(self):
        result = dedup_store.canonicalize_id("https://www.fda.gov/some-guidance", id_hint="docket:FDA-2026-D-0042")
        self.assertEqual(result, "docket:FDA-2026-D-0042")

    def test_docket_not_lowercased(self):
        # Unlike DOIs, docket numbers are conventionally uppercase
        # (FDA-2026-D-0042) — preserve case rather than normalizing it away.
        result = dedup_store.canonicalize_id("https://example.com/x", id_hint="docket:fda-2026-d-0042")
        self.assertEqual(result, "docket:fda-2026-d-0042")


class CosineSimilarity(unittest.TestCase):
    def test_identical_vectors_are_1(self):
        self.assertAlmostEqual(dedup_store.cosine_similarity(vec(1, 0, 0), vec(1, 0, 0)), 1.0)

    def test_orthogonal_vectors_are_0(self):
        self.assertAlmostEqual(dedup_store.cosine_similarity(vec(1, 0), vec(0, 1)), 0.0)

    def test_opposite_vectors_are_negative_1(self):
        self.assertAlmostEqual(dedup_store.cosine_similarity(vec(1, 0), vec(-1, 0)), -1.0)

    def test_zero_vector_returns_0_not_a_crash(self):
        self.assertEqual(dedup_store.cosine_similarity(vec(0, 0), vec(1, 1)), 0.0)

    def test_dimension_mismatch_raises(self):
        with self.assertRaises(ValueError):
            dedup_store.cosine_similarity(vec(1, 2), vec(1, 2, 3))

    def test_scaled_vectors_have_same_similarity_as_unscaled(self):
        a, b = vec(1, 2, 3), vec(2, 4, 6)
        self.assertAlmostEqual(dedup_store.cosine_similarity(a, b), 1.0)


class Classify(unittest.TestCase):
    def setUp(self):
        self.store = {"entries": []}

    def test_new_story_with_empty_store(self):
        result = dedup_store.classify_story("doi:10.1/a", "Title A", vec(1, 0, 0), self.store, "2026-09-01")
        self.assertEqual(result["classification"], "new")

    def test_same_day_duplicate_by_exact_canonical_id(self):
        same_day = [{"story_id": "s1", "canonical_id": "doi:10.1/a", "title": "Title A", "embedding": vec(0, 1, 0)}]
        result = dedup_store.classify_story("doi:10.1/a", "Title A (rehosted)", vec(1, 0, 0), self.store, "2026-09-01", same_day_entries=same_day)
        self.assertEqual(result["classification"], "same_day_duplicate")
        self.assertEqual(result["matched_story_id"], "s1")

    def test_same_day_duplicate_by_embedding_similarity(self):
        same_day = [{"story_id": "s1", "canonical_id": "url:aaa", "title": "Outlet A's headline", "embedding": vec(1, 0, 0)}]
        # Different canonical_id (different outlet's URL), near-identical embedding.
        result = dedup_store.classify_story("url:bbb", "Outlet B's slightly different headline", vec(0.999, 0.001, 0), self.store, "2026-09-01", same_day_entries=same_day)
        self.assertEqual(result["classification"], "same_day_duplicate")

    def test_same_day_duplicate_says_it_matched_by_canonical_id(self):
        same_day = [{"story_id": "s1", "canonical_id": "doi:10.1/a", "title": "Title A", "embedding": vec(0, 1, 0)}]
        result = dedup_store.classify_story("doi:10.1/a", "Title A", vec(1, 0, 0), self.store, "2026-09-01", same_day_entries=same_day)
        self.assertEqual(result["match"], "canonical_id")
        self.assertIsNone(result["similarity"])

    def test_same_day_duplicate_says_it_matched_by_similarity_and_how_closely(self):
        same_day = [{"story_id": "s1", "canonical_id": "url:aaa", "title": "A", "embedding": vec(1, 0, 0)}]
        result = dedup_store.classify_story("url:bbb", "B", vec(0.999, 0.001, 0), self.store, "2026-09-01", same_day_entries=same_day)
        self.assertEqual(result["match"], "similarity")
        self.assertAlmostEqual(result["similarity"], 1.0, places=3)

    def test_same_day_below_threshold_is_new(self):
        same_day = [{"story_id": "s1", "canonical_id": "url:aaa", "title": "Unrelated story", "embedding": vec(1, 0, 0)}]
        result = dedup_store.classify_story("url:bbb", "A different story entirely", vec(0, 1, 0), self.store, "2026-09-01", same_day_entries=same_day)
        self.assertEqual(result["classification"], "new")

    def test_rolling_followup_by_exact_canonical_id(self):
        self.store["entries"].append({
            "story_id": "s1", "canonical_id": "doi:10.1/a", "title": "Original coverage",
            "embedding": vec(1, 0, 0), "first_seen_date": "2026-08-25", "last_seen_date": "2026-08-25", "run_ids": ["2026-08-25"],
        })
        result = dedup_store.classify_story("doi:10.1/a", "Follow-up coverage", vec(0, 1, 0), self.store, "2026-09-01")
        self.assertEqual(result["classification"], "rolling_followup")
        self.assertEqual(result["matched_story_id"], "s1")
        self.assertEqual(result["days_since_first_seen"], 7)

    def test_rolling_followup_by_embedding_similarity(self):
        self.store["entries"].append({
            "story_id": "s1", "canonical_id": "url:original", "title": "Original coverage",
            "embedding": vec(1, 0, 0), "first_seen_date": "2026-08-20", "last_seen_date": "2026-08-20", "run_ids": ["2026-08-20"],
        })
        result = dedup_store.classify_story("url:different-outlet", "Same story, different outlet", vec(0.999, 0.001, 0), self.store, "2026-09-01")
        self.assertEqual(result["classification"], "rolling_followup")
        self.assertEqual(result["days_since_first_seen"], 12)

    def test_same_day_match_wins_over_rolling_match(self):
        # A story that matches something from 10 days ago in the persisted
        # store, AND matches something ingested earlier in today's run — the
        # same-day duplicate classification must win (drop it), not the
        # rolling-followup one (which would otherwise cause it to be cited
        # twice in one episode as a "new" follow-up).
        self.store["entries"].append({
            "story_id": "old1", "canonical_id": "doi:10.1/a", "title": "Old coverage",
            "embedding": vec(1, 0, 0), "first_seen_date": "2026-08-22", "last_seen_date": "2026-08-22", "run_ids": ["2026-08-22"],
        })
        same_day = [{"story_id": "today1", "canonical_id": "doi:10.1/a", "title": "Today's first mention", "embedding": vec(1, 0, 0)}]
        result = dedup_store.classify_story("doi:10.1/a", "Today's second mention", vec(1, 0, 0), self.store, "2026-09-01", same_day_entries=same_day)
        self.assertEqual(result["classification"], "same_day_duplicate")
        self.assertEqual(result["matched_story_id"], "today1")

    def test_custom_similarity_threshold(self):
        same_day = [{"story_id": "s1", "canonical_id": "url:aaa", "title": "Story A", "embedding": vec(1, 0, 0)}]
        # 0.8 similarity: passes a loose 0.7 threshold, fails a strict 0.95 one.
        candidate_embedding = vec(0.8, 0.6, 0)
        loose = dedup_store.classify_story("url:bbb", "Story B", candidate_embedding, self.store, "2026-09-01", same_day_entries=same_day, similarity_threshold=0.7)
        strict = dedup_store.classify_story("url:bbb", "Story B", candidate_embedding, self.store, "2026-09-01", same_day_entries=same_day, similarity_threshold=0.95)
        self.assertEqual(loose["classification"], "same_day_duplicate")
        self.assertEqual(strict["classification"], "new")


class PruneOldEntries(unittest.TestCase):
    def test_drops_entries_outside_retention_window(self):
        store = {"entries": [
            {"story_id": "recent", "canonical_id": "a", "title": "Recent", "embedding": [], "first_seen_date": "2026-08-30", "last_seen_date": "2026-08-30", "run_ids": []},
            {"story_id": "stale", "canonical_id": "b", "title": "Stale", "embedding": [], "first_seen_date": "2026-08-01", "last_seen_date": "2026-08-01", "run_ids": []},
        ]}
        pruned = dedup_store.prune_old_entries(store, "2026-09-01", retention_days=14)
        ids = [e["story_id"] for e in pruned["entries"]]
        self.assertIn("recent", ids)
        self.assertNotIn("stale", ids)

    def test_entry_exactly_at_the_boundary_is_kept(self):
        store = {"entries": [
            {"story_id": "boundary", "canonical_id": "a", "title": "Boundary", "embedding": [], "first_seen_date": "2026-08-18", "last_seen_date": "2026-08-18", "run_ids": []},
        ]}
        # 2026-09-01 minus 14 days = 2026-08-18 exactly.
        pruned = dedup_store.prune_old_entries(store, "2026-09-01", retention_days=14)
        self.assertEqual(len(pruned["entries"]), 1)

    def test_empty_store_stays_empty(self):
        pruned = dedup_store.prune_old_entries({"entries": []}, "2026-09-01")
        self.assertEqual(pruned["entries"], [])


class RecordStory(unittest.TestCase):
    def test_adds_a_new_entry(self):
        store = {"entries": []}
        store = dedup_store.record_story(store, "doi:10.1/a", "Title A", vec(1, 0, 0), "2026-09-01")
        self.assertEqual(len(store["entries"]), 1)
        self.assertEqual(store["entries"][0]["first_seen_date"], "2026-09-01")
        self.assertEqual(store["entries"][0]["run_ids"], ["2026-09-01"])

    def test_updates_last_seen_date_on_existing_story(self):
        store = {"entries": []}
        store = dedup_store.record_story(store, "doi:10.1/a", "Title A", vec(1, 0, 0), "2026-08-20")
        store = dedup_store.record_story(store, "doi:10.1/a", "Title A", vec(1, 0, 0), "2026-09-01")
        self.assertEqual(len(store["entries"]), 1)
        self.assertEqual(store["entries"][0]["first_seen_date"], "2026-08-20")
        self.assertEqual(store["entries"][0]["last_seen_date"], "2026-09-01")
        self.assertEqual(store["entries"][0]["run_ids"], ["2026-08-20", "2026-09-01"])

    def test_recording_the_same_run_id_twice_does_not_duplicate_it(self):
        store = {"entries": []}
        store = dedup_store.record_story(store, "doi:10.1/a", "Title A", vec(1, 0, 0), "2026-09-01")
        store = dedup_store.record_story(store, "doi:10.1/a", "Title A", vec(1, 0, 0), "2026-09-01")
        self.assertEqual(store["entries"][0]["run_ids"], ["2026-09-01"])


class StorePersistence(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmpdir, ignore_errors=True)
        self.path = os.path.join(self.tmpdir, "nested", "store.json")

    def test_load_missing_file_returns_empty_store(self):
        store = dedup_store.load_store(self.path)
        self.assertEqual(store, {"entries": []})

    def test_save_creates_parent_directories(self):
        dedup_store.save_store({"entries": []}, self.path)
        self.assertTrue(os.path.exists(self.path))

    def test_round_trip_preserves_content(self):
        store = {"entries": []}
        store = dedup_store.record_story(store, "doi:10.1/a", "Title A", vec(1, 0, 0), "2026-09-01")
        dedup_store.save_store(store, self.path)
        loaded = dedup_store.load_store(self.path)
        self.assertEqual(loaded, store)

    def test_save_does_not_leave_a_temp_file_behind(self):
        dedup_store.save_store({"entries": []}, self.path)
        siblings = os.listdir(os.path.dirname(self.path))
        self.assertEqual(siblings, ["store.json"])


class FakeResponse:
    def __init__(self, body: dict):
        self._raw = json.dumps(body).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def read(self):
        return self._raw


def http_error(code: int, retry_after: str | None = None) -> urllib.error.HTTPError:
    headers = Message()
    if retry_after is not None:
        headers["Retry-After"] = retry_after
    return urllib.error.HTTPError("https://example.invalid/embed", code, f"HTTP {code}", headers, None)


GOOD = FakeResponse({"embedding": {"values": [0.1, 0.2, 0.3]}})


class EmbedTextRetry(unittest.TestCase):
    """embed_text() had a single attempt, so one HTTP 429 dropped that story
    from the day's ranking. A live run on 2026-12-17 (95 embeddings in about 36
    seconds) hit exactly one 429. It now retries 429s and read timeouts with
    the server's Retry-After when given, and nothing else."""

    def _embed(self, side_effect, **kwargs):
        with mock.patch.object(dedup_store.urllib.request, "urlopen", side_effect=side_effect) as urlopen, \
             mock.patch.object(dedup_store.time, "sleep") as sleep:
            try:
                result = dedup_store.embed_text("some text", "fake-key", **kwargs)
                error = None
            except Exception as e:  # noqa: BLE001 - the test inspects whichever error escapes
                result, error = None, e
        return result, error, urlopen, sleep

    def test_success_on_first_try_never_sleeps(self):
        result, error, urlopen, sleep = self._embed([GOOD])
        self.assertEqual(result, [0.1, 0.2, 0.3])
        self.assertIsNone(error)
        self.assertEqual(urlopen.call_count, 1)
        sleep.assert_not_called()

    def test_429_with_retry_after_waits_that_long_then_succeeds(self):
        result, error, urlopen, sleep = self._embed([http_error(429, "3"), GOOD])
        self.assertEqual(result, [0.1, 0.2, 0.3])
        self.assertEqual(urlopen.call_count, 2)
        sleep.assert_called_once_with(3.0)

    def test_429_without_retry_after_uses_exponential_backoff(self):
        result, error, urlopen, sleep = self._embed(
            [http_error(429), http_error(429), GOOD], backoff_base_seconds=2.0
        )
        self.assertEqual(result, [0.1, 0.2, 0.3])
        self.assertEqual([c.args[0] for c in sleep.call_args_list], [2.0, 4.0])

    def test_read_timeout_is_retried(self):
        result, error, urlopen, sleep = self._embed([TimeoutError("timed out"), GOOD])
        self.assertEqual(result, [0.1, 0.2, 0.3])
        self.assertEqual(urlopen.call_count, 2)

    def test_client_errors_other_than_429_are_not_retried(self):
        result, error, urlopen, sleep = self._embed([http_error(400)])
        self.assertIsInstance(error, urllib.error.HTTPError)
        self.assertEqual(error.code, 400)
        self.assertEqual(urlopen.call_count, 1)
        sleep.assert_not_called()

    def test_server_errors_are_not_retried_either(self):
        # same policy as audio_synth/narrate: only 429 and timeouts are known-transient
        result, error, urlopen, sleep = self._embed([http_error(503)])
        self.assertEqual(error.code, 503)
        self.assertEqual(urlopen.call_count, 1)

    def test_gives_up_after_max_attempts_and_raises_the_last_429(self):
        result, error, urlopen, sleep = self._embed([http_error(429)] * 4, max_attempts=4)
        self.assertIsNone(result)
        self.assertEqual(error.code, 429)
        self.assertEqual(urlopen.call_count, 4)
        self.assertEqual(sleep.call_count, 3)

    def test_malformed_success_body_is_not_retried(self):
        result, error, urlopen, sleep = self._embed([FakeResponse({"unexpected": True})])
        self.assertIsInstance(error, KeyError)
        self.assertEqual(urlopen.call_count, 1)

    def test_default_attempt_budget_is_bounded(self):
        result, error, urlopen, sleep = self._embed([http_error(429)] * 20)
        self.assertEqual(urlopen.call_count, 5)

    def test_default_backoff_waits_long_enough_to_clear_a_per_minute_window(self):
        # A live run (2026-12-17) lost 2 of 115 embeddings to 429s that outlasted
        # 4 attempts with 2/4/8 s waits. The defaults now wait 5/10/20/40 s (75 s).
        result, error, urlopen, sleep = self._embed([http_error(429)] * 4 + [GOOD])
        self.assertEqual(result, [0.1, 0.2, 0.3])
        self.assertEqual([c.args[0] for c in sleep.call_args_list], [5.0, 10.0, 20.0, 40.0])



class LexicalFingerprint(unittest.TestCase):
    """The no-key replacement for Gemini embeddings: a bag of content words and
    word pairs from title + summary, compared by cosine similarity. Plain
    Python, no network, no key, and small enough to store per story."""

    def test_lowercases_and_drops_punctuation_and_stopwords(self):
        fp = dedup_store.lexical_fingerprint("The FDA Clears an AI Tool, for Sepsis!")
        self.assertIn("fda", fp)
        self.assertIn("sepsis", fp)
        self.assertNotIn("the", fp)
        self.assertNotIn("for", fp)
        self.assertFalse(any(not k.replace(" ", "").isalnum() for k in fp))

    def test_includes_adjacent_word_pairs(self):
        fp = dedup_store.lexical_fingerprint("clinical decision support")
        self.assertIn("clinical decision", fp)
        self.assertIn("decision support", fp)

    def test_folds_simple_plurals(self):
        self.assertEqual(dedup_store.lexical_fingerprint("hospitals models")["hospital"], 1)
        self.assertIn("model", dedup_store.lexical_fingerprint("models"))
        self.assertIn("access", dedup_store.lexical_fingerprint("access"))  # "ss" is not a plural

    def test_empty_text_is_an_empty_fingerprint(self):
        self.assertEqual(dedup_store.lexical_fingerprint("  the of and "), {})

    def test_embed_lexical_matches_the_embed_fn_signature_and_needs_no_key(self):
        self.assertEqual(dedup_store.embed_lexical("FDA clears AI tool", None), dedup_store.lexical_fingerprint("FDA clears AI tool"))


class CosineSimilarityAcrossMethods(unittest.TestCase):
    def test_identical_fingerprints_are_one(self):
        fp = dedup_store.lexical_fingerprint("FDA clears AI sepsis tool")
        self.assertAlmostEqual(dedup_store.cosine_similarity(fp, fp), 1.0)

    def test_disjoint_fingerprints_are_zero(self):
        a = dedup_store.lexical_fingerprint("sepsis prediction model")
        b = dedup_store.lexical_fingerprint("hospital scheduling software")
        self.assertEqual(dedup_store.cosine_similarity(a, b), 0.0)

    def test_dense_vectors_are_unchanged(self):
        self.assertAlmostEqual(dedup_store.cosine_similarity([1.0, 0.0], [1.0, 0.0]), 1.0)

    def test_a_dense_vector_and_a_fingerprint_are_never_compared(self):
        # state saved by one method must not be matched against the other
        self.assertEqual(dedup_store.cosine_similarity([1.0, 2.0], {"fda": 1}), 0.0)

    def test_empty_fingerprint_is_zero_not_an_error(self):
        self.assertEqual(dedup_store.cosine_similarity({}, {"fda": 1}), 0.0)

    def test_the_same_story_lightly_reworded_clears_the_default_lexical_threshold(self):
        a = dedup_store.lexical_fingerprint(
            "FDA clears AI tool that flags sepsis risk in emergency departments. "
            "The agency cleared the algorithm, which scores sepsis risk from vital signs and lab results in emergency departments."
        )
        b = dedup_store.lexical_fingerprint(
            "FDA clears AI tool that flags sepsis risk in emergency departments. "
            "The agency cleared the algorithm, which scores sepsis risk from vital signs and lab results in the emergency department."
        )
        self.assertGreaterEqual(dedup_store.cosine_similarity(a, b), dedup_store.DEFAULT_LEXICAL_SIMILARITY_THRESHOLD)

    def test_two_different_health_ai_stories_stay_below_it(self):
        a = dedup_store.lexical_fingerprint("FDA clears AI tool that flags sepsis risk. The algorithm scores sepsis risk in emergency departments.")
        b = dedup_store.lexical_fingerprint("FDA issues draft guidance on AI medical devices. The guidance covers change control plans for AI models.")
        self.assertLess(dedup_store.cosine_similarity(a, b), dedup_store.DEFAULT_LEXICAL_SIMILARITY_THRESHOLD)


class ClassifyWithLexicalFingerprints(unittest.TestCase):
    def test_a_reworded_repeat_from_another_url_is_a_same_day_duplicate(self):
        text = "FDA clears AI tool that flags sepsis risk in emergency departments."
        fp = dedup_store.lexical_fingerprint(text)
        same_day = [{"story_id": "s1", "canonical_id": "url:a", "title": text, "embedding": fp}]
        result = dedup_store.classify_story(
            "url:b", text, dedup_store.lexical_fingerprint(text + " Reported Tuesday."), {"entries": []}, "2026-12-17",
            same_day_entries=same_day, similarity_threshold=dedup_store.DEFAULT_LEXICAL_SIMILARITY_THRESHOLD,
        )
        self.assertEqual(result["classification"], "same_day_duplicate")


class CompareMethods(unittest.TestCase):
    """Calibration: on a real day's items, which pairs does each method call
    duplicates? The current embedding method is the reference, not ground
    truth; the comparison only shows where the two agree and disagree."""

    def setUp(self):
        self.texts = ["sepsis tool cleared", "sepsis tool cleared by fda", "scheduling software rollout"]
        self.embeddings = [[1.0, 0.0], [0.99, 0.141], [0.0, 1.0]]  # pair (0,1) is an embedding duplicate

    def test_counts_pairs_and_reference_duplicates(self):
        c = dedup_store.compare_methods(self.texts, self.embeddings, embedding_threshold=0.92, lexical_thresholds=(0.5, 0.9))
        self.assertEqual(c["pairs"], 3)
        self.assertEqual(c["embedding_duplicates"], 1)

    def test_reports_agreement_per_lexical_threshold(self):
        c = dedup_store.compare_methods(self.texts, self.embeddings, embedding_threshold=0.92, lexical_thresholds=(0.5, 0.9))
        by = {row["threshold"]: row for row in c["lexical"]}
        self.assertEqual(by[0.5], {"threshold": 0.5, "duplicates": 1, "both": 1, "embedding_only": 0, "lexical_only": 0})
        self.assertEqual(by[0.9]["both"], 0)
        self.assertEqual(by[0.9]["embedding_only"], 1)

    def test_lists_the_most_similar_pairs_with_both_scores(self):
        c = dedup_store.compare_methods(self.texts, self.embeddings, embedding_threshold=0.92, lexical_thresholds=(0.5,), top=1)
        top = c["top_pairs"][0]
        self.assertEqual((top["a"], top["b"]), (0, 1))
        self.assertGreater(top["embedding"], 0.92)
        self.assertGreater(top["lexical"], 0.5)
        # a person judges whether a pair is really the same story, so the text is included
        self.assertEqual(top["a_text"], "sepsis tool cleared")
        self.assertEqual(top["b_text"], "sepsis tool cleared by fda")

    def test_mismatched_lengths_are_an_error(self):
        with self.assertRaises(ValueError):
            dedup_store.compare_methods(["a"], [], embedding_threshold=0.92)


if __name__ == "__main__":
    unittest.main()
