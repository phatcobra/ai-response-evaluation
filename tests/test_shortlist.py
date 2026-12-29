"""Run with python -m unittest -v from the project root."""

import unittest
from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import combinations, product

from shortlist import Scores, compare, main, prefer_new


class TestShortlist(unittest.TestCase):
    def test_examples_show_a_gain_and_a_loss(self):
        with redirect_stdout(StringIO()) as out:
            main()
        self.assertIn("first 2, expected random 4.25, history-aware 6", out.getvalue())
        self.assertIn("first 1, expected random 1.50, history-aware 1", out.getvalue())

    def test_repeated_leaders(self):
        rows = [["A", "B", "C", "D"], ["A", "B", "E", "F"], ["A", "B", "C", "D"]]
        self.assertEqual(compare(rows, 2), Scores(2, Fraction(17, 4), 6))

    def test_no_lookahead_can_lose_to_random(self):
        scores = compare([["Ana", "Ben"], ["Ana"]], 1)
        self.assertEqual(scores, Scores(1, Fraction(3, 2), 1))

    def test_seen_means_selected_not_merely_available(self):
        rows = [["A", "B"], ["A", "B"]]
        self.assertEqual(compare(rows, 1).history_aware, 2)

    def test_fills_remaining_slots_in_original_order(self):
        self.assertEqual(prefer_new(["A", "B", "C", "D"], {"A", "C"}, 3), ["B", "D", "A"])

    def test_duplicates_do_not_change_eligibility_or_order(self):
        rows = [["C", "C", "A", "B"], ["C", "A", "A"]]
        self.assertEqual(compare(rows, 2), Scores(2, Fraction(8, 3), 2))

    def test_spare_slots_expire(self):
        self.assertEqual(compare([[], ["A"], ["B", "C", "D"]], 2), Scores(3, Fraction(3), 3))
        self.assertEqual(compare([], 1), Scores(0, Fraction(0), 0))

    def test_random_expectation_against_exhaustive_draws(self):
        rows = [["A", "B", "C"], ["A", "C", "D", "E"], ["B", "C"]]
        for quota in (1, 2, 3, 4):
            with self.subTest(quota=quota):
                choices = [combinations(row, min(quota, len(row))) for row in rows]
                counts = [len(set().union(*draw)) for draw in product(*choices)]
                self.assertEqual(
                    compare(rows, quota).expected_random, Fraction(sum(counts), len(counts))
                )

    def test_invalid_quota(self):
        for bad in (0, -1, 1.5, True):
            with self.subTest(quota=bad), self.assertRaises(ValueError):
                compare([["A"]], bad)


if __name__ == "__main__":
    unittest.main()
