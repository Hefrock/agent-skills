#!/usr/bin/env python3
"""Tests for script_gen.py — pure logic, no network, no spawned server
(unlike test_evidence.py/test_evidence_pinning_client.py): pinned results
here are hand-constructed dicts in evidence.py's real return shape, not
driven through a live client, since generate_script() only ever reads
that shape and never calls the client itself.

Run: python test_script_gen.py"""

import importlib.util
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "script_gen.py")

spec = importlib.util.spec_from_file_location("script_gen", SCRIPT)
script_gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(script_gen)

REGISTRY = {
    "categories": {
        "peer_reviewed": {"authority_floor": 0.9, "half_life_days": 30},
        "industry_press": {"authority_floor": 0.4, "half_life_days": 3},
    },
    "sources": [
        {"key": "pubmed", "name": "PubMed / NCBI E-utilities", "category": "peer_reviewed"},
        {"key": "stat_news", "name": "STAT News", "category": "industry_press"},
    ],
    "throughline_keywords": ["fhir"],
}


def make_item(canonical_id, title="A Title", source_key="pubmed", summary="A summary."):
    return {
        "source_key": source_key,
        "title": title,
        "url": f"https://example.com/{canonical_id}",
        "id_hint": None,
        "published_date": "2026-09-01",
        "summary": summary,
        "canonical_id": canonical_id,
        "relevance_score": 0.9,
        "topic_scope": "throughline",
        "dedup": {"classification": "new"},
    }


def make_pinned_entry(item, claim_id="claim-1", source_id="url:abc"):
    return {"item": item, "source_id": source_id, "claim_id": claim_id}


def make_rank_result(top_three=(), quick_hits=()):
    return {"top_three": list(top_three), "quick_hits": list(quick_hits), "not_selected": [], "dropped_duplicates": [], "store": {}}


class FormatDateForSpeech(unittest.TestCase):
    def test_strips_leading_zero_from_day(self):
        self.assertEqual(script_gen._format_date_for_speech("2026-09-02"), "September 2, 2026")

    def test_double_digit_day_unaffected(self):
        self.assertEqual(script_gen._format_date_for_speech("2026-09-21"), "September 21, 2026")


LONG_ABSTRACT = " ".join(f"Sentence number {i} has exactly eight words here." for i in range(1, 41))  # 40 x 8 = 320 words


class LeadSentences(unittest.TestCase):
    """The first real episode ran 24 minutes: quick hits read whole PubMed
    abstracts (214-446 words each). The spoken text now keeps the source's
    own leading sentences, whole, up to a word budget."""

    def test_short_text_is_unchanged(self):
        self.assertEqual(script_gen._lead_sentences("One. Two three.", 60), "One. Two three.")

    def test_keeps_whole_sentences_within_the_budget(self):
        out = script_gen._lead_sentences(LONG_ABSTRACT, 20)
        self.assertEqual(out, "Sentence number 1 has exactly eight words here. Sentence number 2 has exactly eight words here.")

    def test_never_cuts_mid_sentence_even_when_the_first_is_too_long(self):
        first = " ".join(["word"] * 90) + "."
        self.assertEqual(script_gen._lead_sentences(first + " Next one.", 60), first)

    def test_abbreviations_followed_by_lowercase_do_not_split(self):
        text = "U.S. non-federal acute care hospitals made progress. Second sentence here."
        self.assertEqual(script_gen._lead_sentences(text, 8), "U.S. non-federal acute care hospitals made progress.")

    def test_output_is_a_verbatim_prefix_of_the_source(self):
        out = script_gen._lead_sentences(LONG_ABSTRACT, 60)
        self.assertTrue(LONG_ABSTRACT.startswith(out))


class ClosingSentences(unittest.TestCase):
    """Research abstracts open with background and end with the finding.
    On the 2026-12-18 quick hits, the closing sentences carried the result
    in 5 of 7; the opening sentences in none."""

    def test_keeps_whole_closing_sentences_within_the_budget(self):
        out = script_gen._closing_sentences(LONG_ABSTRACT, 20)
        self.assertEqual(out, "Sentence number 39 has exactly eight words here. Sentence number 40 has exactly eight words here.")

    def test_never_cuts_mid_sentence_even_when_the_last_is_too_long(self):
        last = "Word " + " ".join(["word"] * 89) + "."
        self.assertEqual(script_gen._closing_sentences("First one. " + last, 60), last)

    def test_short_text_is_unchanged(self):
        self.assertEqual(script_gen._closing_sentences("One. Two three.", 60), "One. Two three.")

    def test_output_is_a_verbatim_suffix_of_the_source(self):
        out = script_gen._closing_sentences(LONG_ABSTRACT, 60)
        self.assertTrue(LONG_ABSTRACT.endswith(out))


class SpokenLength(unittest.TestCase):
    def _text(self, segment_type, summary, source_key="pubmed", **kwargs):
        item = make_item("c1", title="T", summary=summary, source_key=source_key)
        pinned = {"pinned": [make_pinned_entry(item)]}
        rr = make_rank_result(top_three=[item]) if segment_type == "top_three_item" else make_rank_result(quick_hits=[item])
        result = script_gen.generate_script(rr, pinned, REGISTRY, "2026-09-02", **kwargs)
        [seg] = [s for s in result["segments"] if s["segment_type"] == segment_type]
        return seg["text"]

    def test_research_quick_hit_reads_its_closing_sentences(self):
        text = self._text("quick_hits_item", LONG_ABSTRACT)
        self.assertTrue(text.startswith("T. Sentence number 34 has"), text[:60])
        self.assertNotIn("Sentence number 33 has", text)
        self.assertTrue(text.endswith("Sentence number 40 has exactly eight words here. Source: PubMed / NCBI E-utilities."))

    def test_research_top_story_gets_a_larger_budget(self):
        text = self._text("top_three_item", LONG_ABSTRACT)
        self.assertIn("Sentence number 26 has", text)
        self.assertNotIn("Sentence number 25 has", text)

    def test_preprint_reads_its_closing_sentences_too(self):
        registry = {**REGISTRY, "categories": {**REGISTRY["categories"], "preprint": {"authority_floor": 0.5, "half_life_days": 7}},
                    "sources": REGISTRY["sources"] + [{"key": "arxiv", "name": "arXiv", "category": "preprint"}]}
        item = make_item("c1", title="T", summary=LONG_ABSTRACT, source_key="arxiv")
        result = script_gen.generate_script(make_rank_result(quick_hits=[item]), {"pinned": [make_pinned_entry(item)]}, registry, "2026-09-02")
        self.assertIn("Sentence number 40 has", result["segments"][-2]["text"])

    def test_news_quick_hit_reads_its_opening_sentences(self):
        text = self._text("quick_hits_item", LONG_ABSTRACT, source_key="stat_news")
        self.assertIn("Sentence number 7 has", text)
        self.assertNotIn("Sentence number 8 has", text)
        self.assertTrue(text.endswith("Source: STAT News."))

    def test_news_top_story_gets_a_larger_budget(self):
        text = self._text("top_three_item", LONG_ABSTRACT, source_key="stat_news")
        self.assertIn("Sentence number 15 has", text)
        self.assertNotIn("Sentence number 16 has", text)

    def test_title_ending_in_a_question_mark_gets_no_extra_period(self):
        item = make_item("c1", title="One if by FHIR, two if by TEFCA?", summary="Short.")
        pinned = {"pinned": [make_pinned_entry(item)]}
        result = script_gen.generate_script(make_rank_result(top_three=[item]), pinned, REGISTRY, "2026-09-02")
        self.assertTrue(result["segments"][2]["text"].startswith("One if by FHIR, two if by TEFCA? Short."))

    def test_budgets_are_parameters(self):
        text = self._text("quick_hits_item", LONG_ABSTRACT, source_key="stat_news", quick_hit_max_words=16)
        self.assertIn("Sentence number 2 has", text)
        self.assertNotIn("Sentence number 3 has", text)


class SourceLine(unittest.TestCase):
    def _story_text(self, **item_kwargs):
        item = make_item("c1", **{"title": "T", "summary": "Short.", **item_kwargs})
        pinned = {"pinned": [make_pinned_entry(item)]}
        result = script_gen.generate_script(make_rank_result(top_three=[item]), pinned, REGISTRY, "2026-09-02")
        return result["segments"][2]["text"]

    def test_journal_is_named_instead_of_the_database(self):
        item = make_item("c1", title="T", summary="Short.")
        item["journal"] = "JMIR formative research"
        pinned = {"pinned": [make_pinned_entry(item)]}
        result = script_gen.generate_script(make_rank_result(quick_hits=[item]), pinned, REGISTRY, "2026-09-02")
        self.assertTrue(result["segments"][-2]["text"].endswith("Short. Published in JMIR formative research."))

    def test_no_journal_keeps_the_source_name(self):
        self.assertTrue(self._story_text().endswith("Short. Source: PubMed / NCBI E-utilities."))

    def test_summary_without_closing_punctuation_gets_a_period(self):
        # 2026-12-19: "Regulated product: Biologics Source: FDA Guidance Documents."
        text = self._story_text(summary="Regulated product: Biologics")
        self.assertTrue(text.endswith("Regulated product: Biologics. Source: PubMed / NCBI E-utilities."))

    def test_summary_that_repeats_the_title_is_not_read(self):
        # cms.gov's description is often the title again.
        text = self._story_text(title="Final Guidance for 2028", summary="Final  Guidance for 2028")
        self.assertEqual(text, "Final Guidance for 2028. Source: PubMed / NCBI E-utilities.")


class GenerateScript(unittest.TestCase):
    def test_intro_and_outro_always_present(self):
        result = script_gen.generate_script(make_rank_result(), {"pinned": []}, REGISTRY, "2026-09-02")
        types = [s["segment_type"] for s in result["segments"]]
        self.assertEqual(types, ["intro", "disclosure", "outro"])

    def test_top_three_item_included_when_pinned(self):
        item = make_item("c1", title="Story One")
        pinned = {"pinned": [make_pinned_entry(item)]}
        result = script_gen.generate_script(make_rank_result(top_three=[item]), pinned, REGISTRY, "2026-09-02")
        types = [s["segment_type"] for s in result["segments"]]
        self.assertEqual(types, ["intro", "disclosure", "top_three_item", "outro"])
        self.assertEqual(result["excluded_no_evidence"], [])

    def test_top_three_item_excluded_when_not_pinned(self):
        item = make_item("c1", title="Story One")
        result = script_gen.generate_script(make_rank_result(top_three=[item]), {"pinned": []}, REGISTRY, "2026-09-02")
        types = [s["segment_type"] for s in result["segments"]]
        self.assertEqual(types, ["intro", "disclosure", "outro"])
        self.assertEqual(result["excluded_no_evidence"], [item])

    def test_quick_hits_transition_only_emitted_when_a_quick_hit_survives(self):
        item = make_item("c1", title="Quick Hit One", source_key="stat_news")
        pinned = {"pinned": [make_pinned_entry(item)]}
        result = script_gen.generate_script(make_rank_result(quick_hits=[item]), pinned, REGISTRY, "2026-09-02")
        types = [s["segment_type"] for s in result["segments"]]
        self.assertEqual(types, ["intro", "disclosure", "quick_hits_transition", "quick_hits_item", "outro"])

    def test_quick_hits_transition_suppressed_when_all_quick_hits_excluded(self):
        item = make_item("c1", title="Quick Hit One", source_key="stat_news")
        result = script_gen.generate_script(make_rank_result(quick_hits=[item]), {"pinned": []}, REGISTRY, "2026-09-02")
        types = [s["segment_type"] for s in result["segments"]]
        self.assertEqual(types, ["intro", "disclosure", "outro"])
        self.assertEqual(result["excluded_no_evidence"], [item])

    def test_story_segment_carries_canonical_id_claim_id_and_source_id(self):
        item = make_item("c1", title="Story One")
        pinned = {"pinned": [make_pinned_entry(item, claim_id="claim-xyz", source_id="url:xyz")]}
        result = script_gen.generate_script(make_rank_result(top_three=[item]), pinned, REGISTRY, "2026-09-02")
        story_segment = result["segments"][2]
        self.assertEqual(story_segment["canonical_id"], "c1")
        self.assertEqual(story_segment["claim_id"], "claim-xyz")
        self.assertEqual(story_segment["source_id"], "url:xyz")

    def test_connective_segments_carry_no_claim_id(self):
        result = script_gen.generate_script(make_rank_result(), {"pinned": []}, REGISTRY, "2026-09-02")
        for segment in result["segments"]:
            self.assertIsNone(segment["claim_id"])
            self.assertIsNone(segment["canonical_id"])
            self.assertIsNone(segment["source_id"])

    def test_story_text_includes_title_summary_and_resolved_source_name(self):
        item = make_item("c1", title="Story One", source_key="stat_news", summary="Here is the summary.")
        pinned = {"pinned": [make_pinned_entry(item)]}
        result = script_gen.generate_script(make_rank_result(top_three=[item]), pinned, REGISTRY, "2026-09-02")
        text = result["segments"][2]["text"]
        self.assertIn("Story One", text)
        self.assertIn("Here is the summary.", text)
        self.assertIn("STAT News", text)

    def test_top_three_items_precede_quick_hits_in_segment_order(self):
        top = make_item("c1", title="Top Story")
        quick = make_item("c2", title="Quick Story", source_key="stat_news")
        pinned = {"pinned": [make_pinned_entry(top, claim_id="claim-top"), make_pinned_entry(quick, claim_id="claim-quick")]}
        result = script_gen.generate_script(make_rank_result(top_three=[top], quick_hits=[quick]), pinned, REGISTRY, "2026-09-02")
        types = [s["segment_type"] for s in result["segments"]]
        self.assertEqual(types, ["intro", "disclosure", "top_three_item", "quick_hits_transition", "quick_hits_item", "outro"])

    def test_disclosure_segment_appears_exactly_once_right_after_intro(self):
        result = script_gen.generate_script(make_rank_result(), {"pinned": []}, REGISTRY, "2026-09-02")
        types = [s["segment_type"] for s in result["segments"]]
        self.assertEqual(types.count("disclosure"), 1)
        self.assertEqual(types.index("disclosure"), types.index("intro") + 1)

    def test_disclosure_segment_uses_the_default_text(self):
        result = script_gen.generate_script(make_rank_result(), {"pinned": []}, REGISTRY, "2026-09-02")
        disclosure_segment = next(s for s in result["segments"] if s["segment_type"] == "disclosure")
        self.assertEqual(disclosure_segment["text"], script_gen.DEFAULT_DISCLOSURE_TEXT)

    def test_disclosure_text_is_overridable(self):
        result = script_gen.generate_script(make_rank_result(), {"pinned": []}, REGISTRY, "2026-09-02", disclosure_text="Custom disclosure.")
        disclosure_segment = next(s for s in result["segments"] if s["segment_type"] == "disclosure")
        self.assertEqual(disclosure_segment["text"], "Custom disclosure.")

    def test_multiple_top_three_items_preserve_input_order(self):
        first = make_item("c1", title="First")
        second = make_item("c2", title="Second")
        pinned = {"pinned": [make_pinned_entry(first, claim_id="claim-1"), make_pinned_entry(second, claim_id="claim-2")]}
        result = script_gen.generate_script(make_rank_result(top_three=[first, second]), pinned, REGISTRY, "2026-09-02")
        story_segments = [s for s in result["segments"] if s["segment_type"] == "top_three_item"]
        self.assertEqual([s["canonical_id"] for s in story_segments], ["c1", "c2"])

    def test_intro_counts_only_included_stories_not_pre_exclusion_counts(self):
        included = make_item("c1", title="Included")
        excluded = make_item("c2", title="Excluded")
        pinned = {"pinned": [make_pinned_entry(included)]}
        result = script_gen.generate_script(make_rank_result(top_three=[included, excluded]), pinned, REGISTRY, "2026-09-02")
        self.assertIn("1 top story", result["segments"][0]["text"])
        self.assertEqual(result["excluded_no_evidence"], [excluded])

    def test_intro_pluralizes_correctly_for_multiple_stories(self):
        a = make_item("c1", title="A")
        b = make_item("c2", title="B", source_key="stat_news")
        pinned = {"pinned": [make_pinned_entry(a, claim_id="claim-a"), make_pinned_entry(b, claim_id="claim-b")]}
        result = script_gen.generate_script(make_rank_result(top_three=[a], quick_hits=[b]), pinned, REGISTRY, "2026-09-02")
        self.assertIn("1 top story", result["segments"][0]["text"])
        self.assertIn("1 quick hit", result["segments"][0]["text"])
        self.assertNotIn("1 quick hits", result["segments"][0]["text"])

    def test_join_is_by_canonical_id_value_not_object_identity(self):
        # A pinned entry whose "item" is a distinct-but-equal-canonical_id
        # dict (not the exact same object reference as the rank_result
        # item) must still be recognized as grounding that story — the
        # index join is value-based (canonical_id), matching the
        # docstring's stated contract.
        rank_item = make_item("c1", title="Story One")
        pinned_item_copy = make_item("c1", title="Story One")
        pinned = {"pinned": [make_pinned_entry(pinned_item_copy)]}
        result = script_gen.generate_script(make_rank_result(top_three=[rank_item]), pinned, REGISTRY, "2026-09-02")
        self.assertEqual(result["excluded_no_evidence"], [])

    def test_show_name_and_run_date_are_echoed_in_the_result(self):
        result = script_gen.generate_script(make_rank_result(), {"pinned": []}, REGISTRY, "2026-09-02", show_name="Custom Show")
        self.assertEqual(result["run_date"], "2026-09-02")
        self.assertEqual(result["show_name"], "Custom Show")

    def test_custom_show_name_appears_in_intro_and_outro_text(self):
        result = script_gen.generate_script(make_rank_result(), {"pinned": []}, REGISTRY, "2026-09-02", show_name="Custom Show")
        self.assertIn("Custom Show", result["segments"][0]["text"])
        self.assertIn("Custom Show", result["segments"][-1]["text"])

    def test_empty_selection_still_produces_a_valid_intro_and_outro(self):
        result = script_gen.generate_script(make_rank_result(), {"pinned": []}, REGISTRY, "2026-09-02")
        self.assertIn("0 top stories", result["segments"][0]["text"])
        self.assertIn("0 quick hits", result["segments"][0]["text"])


if __name__ == "__main__":
    unittest.main()
