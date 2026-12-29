"""Recalculate the two summaries from aggregate data. Python 3.10+, offline."""

import csv
from itertools import combinations
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def read_csv(name):
    with (DATA / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def coverage():
    """Return each model's set of observed patterns."""
    rows = read_csv("coverage.csv")
    pattern_ids = list(rows[0])[2:]
    if any(r[k] not in {"0", "1"} for r in rows for k in pattern_ids):
        raise ValueError("All coverage indicators must be binary")
    result = {r["model"]: {k for k in pattern_ids if r[k] == "1"} for r in rows}
    if len(result) != len(rows):
        raise ValueError("Duplicate model")
    return result


def compare_teams(models):
    """Try every nonempty subset, counting each observed pattern once."""
    for size in range(1, len(models) + 1):
        for group in combinations(models, size):
            yield group, set().union(*(models[name] for name in group))


def shortlist_summary(source):
    rows = [r for r in read_csv("shortlists.csv") if r["source"] == source]
    if not rows or len({r["model"] for r in rows}) != len(rows):
        raise ValueError("Expected one row for each model")
    pairs = sum(int(r["pairs"]) for r in rows)
    means = [sum(float(r[key]) for r in rows) / pairs for key in
             ("first_total", "random_expected_total", "prefer_new_total")]
    return pairs, means


def main():
    models = coverage()
    all_patterns = set().union(*models.values())
    teams = list(compare_teams(models))
    full = [names for names, patterns in teams if patterns == all_patterns]
    minimum = min(map(len, full))
    print(f"{len(models)} models | {len(teams)} subsets | {len(all_patterns)} patterns")
    print("Smallest teams covering every observed pattern")
    for names in full:
        if len(names) == minimum:
            print("  " + " + ".join(names))
    print("\nSeparate archived shortlist study | mean distinct matches per 20 slots")
    for source in ("ordinary", "probability"):
        pairs, (first, random, new) = shortlist_summary(source)
        print(f"{source} ({pairs} pairs) | first {first:.2f} | "
              f"random expectation {random:.2f} | prefer new {new:.2f}")


if __name__ == "__main__":
    main()
