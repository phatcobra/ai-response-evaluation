import json
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from analyze import compare_teams, coverage, main, read_csv, shortlist_summary


class TestInputValidation(unittest.TestCase):
    def test_unusable_csv(self):
        cases = ("", "a,b\n", "a,b,b\n1,2,3", "a,b\n1", "a,b\n1,2,3")
        with TemporaryDirectory() as directory, patch("analyze.DATA", Path(directory)):
            for data in cases:
                with self.subTest(data=data):
                    Path(directory, "input.csv").write_text(data, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        read_csv("input.csv")

    def test_invalid_coverage(self):
        row = {"model": "A", "distinct_solutions": "1", "N1": "1"}
        for rows in ([row, row], [{**row, "N1": "2"}], [{"model": "A"}]):
            with self.subTest(rows=rows), patch("analyze.read_csv", return_value=rows):
                with self.assertRaises(ValueError):
                    coverage()

    def test_missing_source_or_invalid_pair_count(self):
        with self.assertRaises(ValueError):
            shortlist_summary("absent")
        row = {"model": "A", "source": "ordinary", "pairs": "0"}
        with patch("analyze.read_csv", return_value=[row]), self.assertRaises(ValueError):
            shortlist_summary("ordinary")


class TestAggregates(unittest.TestCase):
    def test_summary_command(self):
        with redirect_stdout(StringIO()) as out:
            main()
        report = out.getvalue()
        self.assertIn("9 models | 511 subsets | 13 patterns", report)
        self.assertEqual(report.count("Gemma 4 12B"), 3)
        self.assertIn("ordinary (320 pairs) | first 6.43", report)
        self.assertIn("probability (320 pairs) | first 7.22", report)

    def test_dashboard_matches_published_data(self):
        # The HTML embeds its data so the demo also works offline.
        html = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf-8")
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

    def test_removing_gemma_loses_only_l2_in_both_demo_selections(self):
        models = coverage()
        target = set().union(*models.values())
        trio = ("Gemma 4 12B", "Muse Glimmer 30B", "Mistral 7B")
        for team in (trio, tuple(models)):
            with self.subTest(team=team):
                covered = set().union(*(models[name] for name in team))
                without = set().union(*(models[name] for name in team if name != "Gemma 4 12B"))
                self.assertEqual(covered, target)
                self.assertEqual(target - without, {"L2"})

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
            self.assertEqual(
                sum(
                    int(row[k])
                    for k in ("higher_than_random", "equal_to_random", "lower_than_random")
                ),
                int(row["pairs"]),
            )
            self.assertLessEqual(int(row["prefer_new_total"]), int(row["filled_slots"]))
            self.assertLessEqual(int(row["filled_slots"]), 20 * int(row["pairs"]))
        for source, expected in [
            ("ordinary", [6.43, 13.41, 18.10]),
            ("probability", [7.22, 13.58, 18.19]),
        ]:
            pairs, means = shortlist_summary(source)
            self.assertEqual(pairs, 320)
            self.assertEqual([round(n, 2) for n in means], expected)
