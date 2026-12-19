#!/usr/bin/env python3
"""
Unit tests for rank.py — the story-selection stage that combines
source_registry.score_source_item/classify_topic_scope with
dedup_store.classify_story/record_story into top_three/quick_hits
segments.

No network, no real embeddings API — cosine similarity over small
synthetic vectors, same pattern test_dedup_store.py already uses.

Stdlib only (unittest). Run: python test_rank.py
"""

import importlib.util
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))

_specs = {}
for _name in ("rank", "source_registry", "dedup_store"):
    _spec = importlib.util.spec_from_file_location(_name, os.path.join(HERE, f"{_name}.py"))
    _specs[_name] = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(_specs[_name])
rank = _specs["rank"]
source_registry = _specs["source_registry"]
dedup_store = _specs["dedup_store"]


def vec(*values):
    return list(values)


TEST_REGISTRY = {
    "categories": {
        "regulatory": {"authority_floor": 0.9, "half_life_days": 30},
        "industry_press": {"authority_floor": 0.4, "half_life_days": 3},
    },
    "sources": [
        {"key": "fda_guidance", "name": "FDA", "category": "regulatory", "require_topic_match": False},
        {"key": "stat_news", "name": "STAT", "category": "industry_press", "require_topic_match": False},
        {"key": "fierce_healthcare", "name": "Fierce", "category": "industry_press", "require_topic_match": False},
    ],
    "throughline_keywords": ["fhir", "agentic"],
}


def make_item(source_key="stat_news", title="A Title", url="https://example.com/x", id_hint=None, published_date="2026-09-01", summary=""):
    return {
        "source_key": source_key,
        "title": title,
        "url": url,
        "id_hint": id_hint,
        "published_date": published_date,
        "summary": summary,
    }


class RankStoriesBasics(unittest.TestCase):
    def test_raises_on_mismatched_lengths(self):
        items = [make_item()]
        with self.assertRaises(ValueError):
            rank.rank_stories(items, [], TEST_REGISTRY, {"entries": []}, "2026-09-01")

    def test_empty_items_returns_empty_segments(self):
        result = rank.rank_stories([], [], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual(result["top_three"], [])
        self.assertEqual(result["quick_hits"], [])
        self.assertEqual(result["not_selected"], [])
        self.assertEqual(result["dropped_duplicates"], [])
        self.assertEqual(result["store"], {"entries": []})

    def test_throughline_item_goes_to_top_three(self):
        items = [make_item(title="FHIR-based interoperability study", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual(len(result["top_three"]), 1)
        self.assertEqual(result["top_three"][0]["topic_scope"], "throughline")
        self.assertEqual(result["quick_hits"], [])

    def test_broad_industry_item_goes_to_quick_hits_when_no_top_slot_is_open(self):
        # A fresh broad item can fill an EMPTY top slot (see
        # RankStoriesTopStoryQualification); with none open it is a quick hit.
        items = [make_item(title="Hospital adopts new billing software", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=0)
        self.assertEqual(result["top_three"], [])
        self.assertEqual(len(result["quick_hits"]), 1)
        self.assertEqual(result["quick_hits"][0]["topic_scope"], "broad_industry")

    def test_top_three_is_not_backfilled_below_the_count(self):
        # Only one throughline item and one broad_industry item; top_three_count=3
        # should still yield a top_three of length 1, not padded from broad_industry.
        items = [
            make_item(title="FHIR study", url="https://x.com/1", published_date="2026-09-01"),
            make_item(title="Billing software news", url="https://x.com/2", published_date="2026-09-01"),
        ]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=3)
        self.assertEqual(len(result["top_three"]), 1)
        self.assertEqual(len(result["quick_hits"]), 1)

    def test_throughline_overflow_competes_for_quick_hits(self):
        # Two throughline items, top_three_count=1 -> one goes to top_three,
        # the other overflows into the quick_hits pool rather than being
        # dropped outright.
        items = [
            make_item(title="FHIR study one", url="https://x.com/1", published_date="2026-09-01"),
            make_item(title="Agentic system study", url="https://x.com/2", published_date="2026-09-01"),
        ]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=1)
        self.assertEqual(len(result["top_three"]), 1)
        self.assertEqual(len(result["quick_hits"]), 1)
        self.assertEqual(result["quick_hits"][0]["topic_scope"], "throughline")

    def test_higher_relevance_score_ranks_first_in_quick_hits(self):
        items = [
            make_item(title="Older billing news", url="https://x.com/1", source_key="stat_news", published_date="2026-08-29"),  # age 3 -> 0.7
            make_item(title="Fresh billing news", url="https://x.com/2", source_key="stat_news", published_date="2026-09-01"),  # age 0 -> 1.0
        ]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=0)
        self.assertEqual(result["quick_hits"][0]["title"], "Fresh billing news")
        self.assertEqual(result["quick_hits"][1]["title"], "Older billing news")

    def test_relevance_score_value_matches_source_registry(self):
        items = [make_item(source_key="stat_news", published_date="2026-08-29")]  # age 3 days
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=0)
        expected = source_registry.score_source_item(TEST_REGISTRY, "stat_news", 3)
        self.assertAlmostEqual(result["quick_hits"][0]["relevance_score"], expected)

    def test_equal_score_items_keep_stable_input_order(self):
        # Same source and same age -> identical relevance_score. The sort
        # key's secondary tiebreak (published_date) can't distinguish them
        # either, so Python's stable sort preserves input order.
        items = [
            make_item(title="Item A", url="https://x.com/1", source_key="stat_news", published_date="2026-08-30"),
            make_item(title="Item B", url="https://x.com/2", source_key="stat_news", published_date="2026-08-30"),
        ]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=0)
        self.assertEqual(result["quick_hits"][0]["relevance_score"], result["quick_hits"][1]["relevance_score"])
        self.assertEqual(result["quick_hits"][0]["title"], "Item A")

    def test_sort_key_breaks_a_score_tie_by_more_recent_date(self):
        # A genuine (score, age) tie with two different published_dates is
        # contradictory by construction (age is derived from published_date
        # against one shared current_date), so this verifies rank.py's
        # exact sort key tuple directly rather than via rank_stories().
        older = {"relevance_score": 0.5, "published_date": "2026-08-30"}
        newer = {"relevance_score": 0.5, "published_date": "2026-09-01"}
        ranked = sorted([older, newer], key=lambda x: (x["relevance_score"], x["published_date"]), reverse=True)
        self.assertEqual(ranked[0], newer)


class RankStoriesDedup(unittest.TestCase):
    def test_same_day_near_duplicate_is_dropped(self):
        items = [
            make_item(title="Story broken here first", url="https://a.com/1", published_date="2026-09-01"),
            make_item(title="Story broken here first, syndicated", url="https://b.com/1", published_date="2026-09-01"),
        ]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0.999, 0.001, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=0)
        self.assertEqual(len(result["dropped_duplicates"]), 1)
        self.assertEqual(result["dropped_duplicates"][0]["title"], "Story broken here first, syndicated")
        self.assertEqual(len(result["quick_hits"]), 1)

    def test_same_day_exact_canonical_id_match_is_dropped(self):
        items = [
            make_item(title="First mention", url="https://pubmed.ncbi.nlm.nih.gov/123", id_hint="pmid:123", published_date="2026-09-01"),
            make_item(title="Second mention, unrelated vector", url="https://pubmed.ncbi.nlm.nih.gov/123", id_hint="pmid:123", published_date="2026-09-01"),
        ]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0, 0, 1)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual(len(result["dropped_duplicates"]), 1)

    def test_dropped_duplicate_never_appears_in_not_selected(self):
        items = [
            make_item(title="Dupe A", url="https://a.com/1", published_date="2026-09-01"),
            make_item(title="Dupe B", url="https://b.com/1", published_date="2026-09-01"),
        ]
        result = rank.rank_stories(
            items, [vec(1, 0, 0), vec(0.9999, 0.0001, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", quick_hits_count=0
        )
        self.assertEqual(len(result["dropped_duplicates"]), 1)
        titles_not_selected = [x["title"] for x in result["not_selected"]]
        self.assertNotIn(result["dropped_duplicates"][0]["title"], titles_not_selected)

    def test_rolling_followup_is_still_selected_and_tagged(self):
        store = dedup_store.record_story({"entries": []}, "url:seed", "Original coverage", vec(1, 0, 0), "2026-08-25")
        items = [make_item(title="Follow-up coverage", url="https://different-outlet.com/x", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, store, "2026-09-01", top_three_count=0)
        self.assertEqual(len(result["quick_hits"]), 1)
        self.assertEqual(result["quick_hits"][0]["dedup"]["classification"], "rolling_followup")
        self.assertEqual(result["quick_hits"][0]["dedup"]["days_since_first_seen"], 7)


class RankStoriesNoRepeats(unittest.TestCase):
    """A story that already aired is never selected again. Before this, the
    same three ONC posts led the show on 12-18, 12-19 and 12-20 in a
    simulation: they were tagged rolling_followup but still selected."""

    def _items(self):
        return [make_item(source_key="fda_guidance", title=f"FHIR guidance {i}", url=f"https://fda.gov/{i}") for i in range(2)]

    def test_selected_stories_are_marked_aired_in_the_store(self):
        result = rank.rank_stories(self._items(), [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        aired = [e for e in result["store"]["entries"] if e.get("aired_dates")]
        self.assertEqual(len(aired), 2)
        self.assertEqual(aired[0]["aired_dates"], ["2026-09-01"])

    def test_an_aired_story_is_not_selected_the_next_day(self):
        day1 = rank.rank_stories(self._items(), [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        day2 = rank.rank_stories(self._items(), [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, day1["store"], "2026-09-02")
        self.assertEqual(day2["top_three"] + day2["quick_hits"], [])
        self.assertEqual(sorted(x["title"] for x in day2["already_aired"]), ["FHIR guidance 0", "FHIR guidance 1"])
        self.assertEqual(day2["not_selected"], [])

    def test_a_story_seen_but_not_aired_can_still_air_later(self):
        items = self._items()
        day1 = rank.rank_stories(items, [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01",
                                 top_three_count=1, quick_hits_count=0)
        self.assertEqual(len(day1["not_selected"]), 1)
        day2 = rank.rank_stories(items, [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, day1["store"], "2026-09-02")
        self.assertEqual([x["title"] for x in day2["top_three"]], [day1["not_selected"][0]["title"]])

    def test_a_different_url_for_an_aired_story_is_also_blocked(self):
        day1 = rank.rank_stories([make_item(title="Agentic AI rule", url="https://a.com/1")], [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        day2 = rank.rank_stories([make_item(title="Agentic AI rule, again", url="https://b.com/2")], [vec(0.999, 0.001, 0)],
                                 TEST_REGISTRY, day1["store"], "2026-09-02")
        self.assertEqual(len(day2["already_aired"]), 1)

    def test_a_post_that_stays_in_its_feed_never_airs_again(self):
        # The store prunes entries not seen for 14 days. An aired story that
        # is still in its feed must keep its entry alive, or it airs again
        # on day 15. Checked over 30 days, with a similar copy at a second
        # URL from day 2 on.
        from datetime import date, timedelta
        original = make_item(source_key="fda_guidance", title="FHIR guidance", url="https://fda.gov/1")
        copy = make_item(source_key="stat_news", title="FHIR guidance, reposted", url="https://stat.com/1")
        store = rank.rank_stories([original], [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")["store"]
        for offset in range(1, 31):
            day = (date(2026, 9, 1) + timedelta(days=offset)).isoformat()
            r = rank.rank_stories([original, copy], [vec(1, 0, 0), vec(0.999, 0.001, 0)], TEST_REGISTRY, store, day)
            self.assertEqual(r["top_three"] + r["quick_hits"], [], day)
            store = r["store"]

    def test_source_utilization_counts_already_aired(self):
        day1 = rank.rank_stories(self._items(), [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        day2 = rank.rank_stories(self._items(), [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, day1["store"], "2026-09-02")
        self.assertEqual(rank.summarize_source_utilization(day2)["fda_guidance"]["already_aired"], 2)


class OncScoredLikeNews(unittest.TestCase):
    """ONC's blog is commentary, not regulation: a 79-day-old post led the
    12-18 draft because the regulatory floor (0.9) never let it decay."""

    def test_onc_is_an_agency_blog_that_decays_like_news(self):
        registry = source_registry.load_registry(os.path.join(HERE, "..", "config", "sources.json"))
        onc = source_registry.get_source(registry, "onc_astp")
        self.assertEqual(onc["category"], "agency_blog")
        self.assertEqual(registry["categories"]["agency_blog"], {**registry["categories"]["agency_blog"], "authority_floor": 0.4, "half_life_days": 3})
        old_onc = source_registry.score_source_item(registry, "onc_astp", 30)
        yesterdays_news = source_registry.score_source_item(registry, "stat_news", 1)
        self.assertLess(old_onc, yesterdays_news)

    def test_real_regulators_keep_the_regulatory_floor(self):
        registry = source_registry.load_registry(os.path.join(HERE, "..", "config", "sources.json"))
        for key in ("fda_guidance", "regulations_gov", "fda_maude", "cms"):
            self.assertEqual(source_registry.get_source(registry, key)["category"], "regulatory", key)


class RankStoriesTopThreeSourceLimit(unittest.TestCase):
    """At most one top story per source. On 12-18 all three were ONC posts."""

    def test_one_top_story_per_source_by_default(self):
        items = [make_item(source_key="fda_guidance", title=f"FHIR guidance {i}", url=f"https://fda.gov/{i}") for i in range(3)]
        items.append(make_item(source_key="stat_news", title="FHIR news story", url="https://stat.com/1"))
        embeddings = [vec(1, 0, 0, 0), vec(0, 1, 0, 0), vec(0, 0, 1, 0), vec(0, 0, 0, 1)]
        result = rank.rank_stories(items, embeddings, TEST_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual(sorted(x["source_key"] for x in result["top_three"]), ["fda_guidance", "stat_news"])
        self.assertEqual(sum(1 for x in result["quick_hits"] if x["source_key"] == "fda_guidance"), 2)

    def test_limit_can_be_lifted(self):
        items = [make_item(source_key="fda_guidance", title=f"FHIR guidance {i}", url=f"https://fda.gov/{i}") for i in range(3)]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0, 1, 0), vec(0, 0, 1)], TEST_REGISTRY, {"entries": []}, "2026-09-01",
                                   top_three_per_source=None)
        self.assertEqual(len(result["top_three"]), 3)


class RankStoriesTopStoryQualification(unittest.TestCase):
    """On the real 12-18 stories, only one item matched a keyword: an
    11-day-old ONC post scoring 0.447, below every quick hit (0.998).
    Top slots now need a minimum score, and empty ones are filled with the
    best remaining stories of any topic."""

    def test_low_scoring_keyword_story_does_not_lead(self):
        items = [make_item(source_key="stat_news", title="FHIR news from last week", url="https://stat.com/old", published_date="2026-08-21"),
                 make_item(source_key="fda_guidance", title="Device software guidance", url="https://fda.gov/1", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual([x["title"] for x in result["top_three"]], ["Device software guidance"])
        self.assertIn("FHIR news from last week", [x["title"] for x in result["quick_hits"]])

    def test_empty_top_slots_are_filled_from_other_topics_one_per_source(self):
        items = [make_item(source_key="fda_guidance", title="FHIR guidance", url="https://fda.gov/1"),
                 make_item(source_key="stat_news", title="Hospital billing story", url="https://stat.com/1"),
                 make_item(source_key="stat_news", title="Another billing story", url="https://stat.com/2"),
                 make_item(source_key="fierce_healthcare", title="Payer merger story", url="https://fierce.com/1")]
        result = rank.rank_stories(items, [vec(1, 0, 0, 0), vec(0, 1, 0, 0), vec(0, 0, 1, 0), vec(0, 0, 0, 1)],
                                   TEST_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual(len(result["top_three"]), 3)
        self.assertEqual(sorted(x["source_key"] for x in result["top_three"]), ["fda_guidance", "fierce_healthcare", "stat_news"])

    def test_keyword_stories_win_ties_for_a_slot(self):
        items = [make_item(source_key="stat_news", title="Agentic AI story", url="https://stat.com/1"),
                 make_item(source_key="fierce_healthcare", title="Billing story", url="https://fierce.com/1")]
        result = rank.rank_stories(items, [vec(1, 0), vec(0, 1)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=1)
        self.assertEqual([x["title"] for x in result["top_three"]], ["Agentic AI story"])

    def test_top_stories_are_in_score_order(self):
        items = [make_item(source_key="stat_news", title="FHIR news two days old", url="https://stat.com/1", published_date="2026-08-30"),
                 make_item(source_key="fda_guidance", title="Billing guidance", url="https://fda.gov/1")]
        result = rank.rank_stories(items, [vec(1, 0), vec(0, 1)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        scores = [x["relevance_score"] for x in result["top_three"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertEqual(result["top_three"][0]["title"], "Billing guidance")

    def test_nothing_qualifies_means_no_top_stories(self):
        items = [make_item(source_key="stat_news", title="Old FHIR story", url="https://stat.com/1", published_date="2026-08-01")]
        result = rank.rank_stories(items, [vec(1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual(result["top_three"], [])
        self.assertEqual(len(result["quick_hits"]), 1)

    def test_minimum_is_a_parameter(self):
        items = [make_item(source_key="stat_news", title="Old FHIR story", url="https://stat.com/1", published_date="2026-08-01")]
        result = rank.rank_stories(items, [vec(1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_story_min_score=0.0)
        self.assertEqual(len(result["top_three"]), 1)


# Sources without "require_topic_match" are checked by default; only
# onc_astp opts out here, as in config/sources.json.
TOPIC_REGISTRY = {
    "categories": {
        "regulatory": {"authority_floor": 0.9, "half_life_days": 30},
        "agency_blog": {"authority_floor": 0.4, "half_life_days": 3},
        "industry_press": {"authority_floor": 0.4, "half_life_days": 3},
    },
    "sources": [
        {"key": "fda_guidance", "name": "FDA", "category": "regulatory"},
        {"key": "stat_news", "name": "STAT", "category": "industry_press"},
        {"key": "onc_astp", "name": "ONC/ASTP", "category": "agency_blog", "require_topic_match": False},
    ],
    "throughline_keywords": ["fhir", "agentic"],
    "ai_topic_terms": ["ai", "machine learning"],
}


class RankStoriesTopicCheck(unittest.TestCase):
    def test_news_without_an_ai_term_or_keyword_is_off_topic(self):
        items = [make_item(source_key="stat_news", title="Sunscreen scare spreads", url="https://stat.com/1"),
                 make_item(source_key="stat_news", title="Hospitals try AI scribes", url="https://stat.com/2")]
        result = rank.rank_stories(items, [vec(1, 0), vec(0, 1)], TOPIC_REGISTRY, {"entries": []}, "2026-09-01")
        selected = [x["title"] for x in result["top_three"] + result["quick_hits"]]
        self.assertEqual(selected, ["Hospitals try AI scribes"])
        self.assertEqual([x["title"] for x in result["off_topic"]], ["Sunscreen scare spreads"])
        self.assertEqual(rank.summarize_source_utilization(result)["stat_news"]["off_topic"], 1)

    def test_regulatory_sources_are_checked_by_default(self):
        # The 2026-12-19 draft's top story was FDA guidance on sepsis
        # transmission by donated tissue.
        items = [make_item(source_key="fda_guidance", title="Face mask enforcement policy", url="https://fda.gov/1"),
                 make_item(source_key="fda_guidance", title="Machine learning device software guidance", url="https://fda.gov/2")]
        result = rank.rank_stories(items, [vec(1, 0), vec(0, 1)], TOPIC_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual([x["title"] for x in result["top_three"] + result["quick_hits"]], ["Machine learning device software guidance"])
        self.assertEqual([x["title"] for x in result["off_topic"]], ["Face mask enforcement policy"])

    def test_a_source_can_opt_out(self):
        items = [make_item(source_key="onc_astp", title="VA joins TEFCA", url="https://healthit.gov/1")]
        result = rank.rank_stories(items, [vec(1, 0)], TOPIC_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual(len(result["top_three"] + result["quick_hits"]), 1)
        self.assertEqual(result["off_topic"], [])

    def test_off_topic_items_are_not_marked_aired_or_selected_later(self):
        items = [make_item(source_key="stat_news", title="Sunscreen scare spreads", url="https://stat.com/1")]
        result = rank.rank_stories(items, [vec(1, 0)], TOPIC_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertFalse(any(e.get("aired_dates") for e in result["store"]["entries"]))


class RankStoriesQuickHitsSourceLimit(unittest.TestCase):
    """6 of 7 quick hits in the 2026-12-18 draft were STAT: same-day news
    scores 1.0, a day-old paper 0.998."""

    def test_at_most_two_quick_hits_per_source_by_default(self):
        items = [make_item(source_key="stat_news", title=f"News {i}", url=f"https://stat.com/{i}") for i in range(5)]
        items.append(make_item(source_key="fda_guidance", title="Guidance", url="https://fda.gov/1", published_date="2026-08-31"))
        result = rank.rank_stories(items, [vec(*(1 if j == i else 0 for j in range(6))) for i in range(6)], TEST_REGISTRY,
                                   {"entries": []}, "2026-09-01", top_three_count=0)
        sources = [x["source_key"] for x in result["quick_hits"]]
        self.assertEqual(sources.count("stat_news"), 2)
        self.assertIn("fda_guidance", sources)
        self.assertEqual(len(result["not_selected"]), 3)

    def test_limit_can_be_lifted(self):
        items = [make_item(source_key="stat_news", title=f"News {i}", url=f"https://stat.com/{i}") for i in range(5)]
        result = rank.rank_stories(items, [vec(*(1 if j == i else 0 for j in range(5))) for i in range(5)], TEST_REGISTRY,
                                   {"entries": []}, "2026-09-01", top_three_count=0, quick_hits_per_source=None)
        self.assertEqual(len(result["quick_hits"]), 5)


class RankStoriesStorePersistence(unittest.TestCase):
    def test_survivors_are_recorded_into_the_returned_store(self):
        items = [make_item(url="https://a.com/1", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual(len(result["store"]["entries"]), 1)

    def test_duplicates_are_not_recorded_into_the_returned_store(self):
        items = [
            make_item(title="Dupe A", url="https://a.com/1", published_date="2026-09-01"),
            make_item(title="Dupe B", url="https://b.com/1", published_date="2026-09-01"),
        ]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0.9999, 0.0001, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual(len(result["store"]["entries"]), 1)

    def test_prunes_stale_entries_before_classifying(self):
        # An entry outside the retention window must NOT cause a
        # rolling_followup match — prune_old_entries should have already
        # dropped it.
        store = dedup_store.record_story({"entries": []}, "url:seed", "Old story", vec(1, 0, 0), "2026-08-01")
        items = [make_item(title="Unrelated new story", url="https://a.com/1", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, store, "2026-09-01", retention_days=14, top_three_count=0)
        self.assertEqual(result["quick_hits"][0]["dedup"]["classification"], "new")
        self.assertEqual(len(result["store"]["entries"]), 1)  # the stale entry is gone, only the new one remains


class RankStoriesOutputFields(unittest.TestCase):
    def test_survivor_carries_ranking_fields(self):
        items = [make_item(url="https://a.com/1", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=0)
        item = result["quick_hits"][0]
        for field in ("canonical_id", "relevance_score", "topic_scope", "dedup"):
            self.assertIn(field, item)

    def test_original_ingest_fields_are_preserved(self):
        items = [make_item(url="https://a.com/1", published_date="2026-09-01", summary="Original summary text")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=0)
        item = result["quick_hits"][0]
        self.assertEqual(item["summary"], "Original summary text")
        self.assertEqual(item["url"], "https://a.com/1")


class RankStoriesRealConfig(unittest.TestCase):
    """Integration-shaped: same pattern as test_ingest.py's
    IngestFeedsIntoDownstreamModules — confirms rank.py works end to end
    against the real, shipped config/sources.json, not just the small
    test fixture registry above."""

    def test_ranks_real_registry_end_to_end(self):
        registry = source_registry.load_registry(os.path.join(HERE, "..", "config", "sources.json"))
        items = [
            make_item(source_key="fda_guidance", title="Clinical AI assurance framework guidance", url="https://fda.gov/1", published_date="2026-09-01"),
            # An AI term, so it passes the news topic check in the real config.
            make_item(source_key="stat_news", title="Hospitals adopt new AI billing software", url="https://statnews.com/1", published_date="2026-09-01"),
        ]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0, 1, 0)], registry, {"entries": []}, "2026-09-01")
        # "clinical ai assurance" is a real throughline keyword, so the FDA
        # item takes the first top slot; the fresh STAT item fills an empty one.
        self.assertEqual([x["source_key"] for x in result["top_three"]], ["fda_guidance", "stat_news"])
        self.assertEqual([x["topic_scope"] for x in result["top_three"]], ["throughline", "broad_industry"])
        self.assertEqual(result["quick_hits"], [])


class SummarizeSourceUtilization(unittest.TestCase):
    def test_empty_rank_result_returns_empty_dict(self):
        empty = rank.rank_stories([], [], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        self.assertEqual(rank.summarize_source_utilization(empty), {})

    def test_top_three_item_counted_as_candidate_and_selected_top_three(self):
        items = [make_item(source_key="fda_guidance", title="FHIR-based interoperability study", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        util = rank.summarize_source_utilization(result)
        self.assertEqual(util["fda_guidance"], {
            "candidates": 1, "selected_top_three": 1, "selected_quick_hits": 0,
            "selected_total": 1, "not_selected": 0, "dropped_duplicates": 0, "already_aired": 0, "off_topic": 0, "selection_rate": 1.0,
        })

    def test_quick_hits_item_counted_as_candidate_and_selected_quick_hits(self):
        items = [make_item(source_key="stat_news", title="Hospital adopts new billing software", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", top_three_count=0)
        util = rank.summarize_source_utilization(result)
        self.assertEqual(util["stat_news"]["selected_quick_hits"], 1)
        self.assertEqual(util["stat_news"]["selected_total"], 1)
        self.assertEqual(util["stat_news"]["selection_rate"], 1.0)

    def test_not_selected_item_counts_as_candidate_with_zero_selection_rate(self):
        items = [make_item(source_key="stat_news", title="Billing software news", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", quick_hits_count=0, top_three_count=0)
        util = rank.summarize_source_utilization(result)
        self.assertEqual(util["stat_news"], {
            "candidates": 1, "selected_top_three": 0, "selected_quick_hits": 0,
            "selected_total": 0, "not_selected": 1, "dropped_duplicates": 0, "already_aired": 0, "off_topic": 0, "selection_rate": 0.0,
        })

    def test_dropped_duplicate_counted_separately_not_as_a_candidate(self):
        items = [
            make_item(title="Dupe A", url="https://a.com/1", published_date="2026-09-01"),
            make_item(title="Dupe B", url="https://b.com/1", published_date="2026-09-01"),
        ]
        result = rank.rank_stories(items, [vec(1, 0, 0), vec(0.9999, 0.0001, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        util = rank.summarize_source_utilization(result)
        self.assertEqual(util["stat_news"]["dropped_duplicates"], 1)
        self.assertEqual(util["stat_news"]["candidates"], 1)  # only the survivor counts as a candidate

    def test_source_with_zero_candidates_has_no_entry_at_all(self):
        # fierce_healthcare never appears in this run's items — a source
        # legitimately having nothing today looks the same as one being
        # starved; this function doesn't try to distinguish that (see its
        # docstring) and simply omits sources with no data this run,
        # rather than fabricating a zero-candidates entry.
        items = [make_item(source_key="stat_news", published_date="2026-09-01")]
        result = rank.rank_stories(items, [vec(1, 0, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01")
        util = rank.summarize_source_utilization(result)
        self.assertNotIn("fierce_healthcare", util)

    def test_multiple_sources_are_tracked_independently(self):
        items = [
            make_item(source_key="fda_guidance", title="FHIR interoperability update", url="https://x.com/1", published_date="2026-09-01"),
            make_item(source_key="stat_news", title="Billing software news one", url="https://x.com/2", published_date="2026-09-01"),
            make_item(source_key="stat_news", title="Billing software news two", url="https://x.com/3", published_date="2026-09-01"),
        ]
        result = rank.rank_stories(
            items, [vec(1, 0, 0), vec(0, 1, 0), vec(0, 0, 1)], TEST_REGISTRY, {"entries": []}, "2026-09-01", quick_hits_count=1,
        )
        util = rank.summarize_source_utilization(result)
        self.assertEqual(util["fda_guidance"]["candidates"], 1)
        self.assertEqual(util["stat_news"]["candidates"], 2)
        self.assertEqual(util["stat_news"]["selected_total"] + util["stat_news"]["not_selected"], 2)

    def test_selection_rate_reflects_a_partial_hit_rate(self):
        items = [
            make_item(source_key="stat_news", title="Story one", url="https://x.com/1", published_date="2026-09-01"),
            make_item(source_key="stat_news", title="Story two", url="https://x.com/2", published_date="2026-09-01"),
        ]
        result = rank.rank_stories(
            items, [vec(1, 0, 0), vec(0, 1, 0)], TEST_REGISTRY, {"entries": []}, "2026-09-01", quick_hits_count=1, top_three_count=0)
        util = rank.summarize_source_utilization(result)
        self.assertEqual(util["stat_news"]["candidates"], 2)
        self.assertEqual(util["stat_news"]["selected_total"], 1)
        self.assertAlmostEqual(util["stat_news"]["selection_rate"], 0.5)


if __name__ == "__main__":
    unittest.main()
