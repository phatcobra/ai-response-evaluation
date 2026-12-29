import json
import unittest
from pathlib import Path

from analyze import compare_teams, coverage, read_csv, shortlist_summary


class TestAggregates(unittest.TestCase):
    def test_dashboard_matches_published_data(self):
        # The HTML embeds its data so the demo also works offline.
        html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
        decoder = json.JSONDecoder()
        models, _ = decoder.raw_decode(html.split("const models = ", 1)[1])
        patterns, _ = decoder.raw_decode(html.split("const patterns = ", 1)[1])
        expected = coverage()
        self.assertEqual(len(models), len(expected))
        self.assertEqual({m["name"]: set(m["ids"]) for m in models}, expected)
        self.assertEqual(set(patterns), set().union(*expected.values()))

    def test_all_teams_counted_once(self):
        models = coverage()
        teams = list(compare_teams(models))
        self.assertEqual(len(models), 9)
        self.assertEqual(len(teams), 511)
        self.assertEqual(len({frozenset(t) for t, _ in teams}), 511)

    def test_smallest_complete_teams(self):
        teams = list(compare_teams(coverage()))
        target = set().union(*(s for _, s in teams))
        self.assertEqual(len(target), 13)
        self.assertTrue(all(s != target for t, s in teams if len(t) < 3))
        full = [t for t, s in teams if len(t) == 3 and s == target]
        self.assertEqual(len(full), 3)
        self.assertEqual(set.intersection(*map(set, full)), {"Gemma 4 12B"})

    def test_aggregate_totals(self):
        for row in read_csv("shortlists.csv"):
            self.assertEqual(sum(int(row[k]) for k in
                                 ("higher_than_random", "equal_to_random", "lower_than_random")),
                             int(row["pairs"]))
            self.assertLessEqual(int(row["prefer_new_total"]), int(row["filled_slots"]))
            self.assertLessEqual(int(row["filled_slots"]), 20 * int(row["pairs"]))
        for source, expected in [("ordinary", [6.43, 13.41, 18.10]),
                                 ("probability", [7.22, 13.58, 18.19])]:
            pairs, means = shortlist_summary(source)
            self.assertEqual(pairs, 320)
            self.assertEqual([round(n, 2) for n in means], expected)
