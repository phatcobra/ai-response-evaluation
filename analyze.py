"""Recalculate the two summaries from aggregate data. Python 3.10+, offline."""

import csv
from collections.abc import Iterator
from itertools import combinations
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8", newline="") as fh:
        reader = csv.reader(fh, strict=True)
        header = next(reader, [])
        if not header or not all(header) or len(set(header)) != len(header):
            raise ValueError(f"{name} needs unique, nonempty column names")
        rows = [dict(zip(header, row, strict=True)) for row in reader]
    if not rows:
        raise ValueError(f"{name} has no data rows")
    return rows


def coverage() -> dict[str, set[str]]:
    """Return each model's set of observed patterns."""
    rows = read_csv("coverage.csv")
    columns = list(rows[0])
    if columns[:2] != ["model", "distinct_solutions"] or len(columns) < 3:
        raise ValueError("Expected model, distinct_solutions and pattern columns")
    pattern_ids = columns[2:]
    if any(r[k] not in {"0", "1"} for r in rows for k in pattern_ids):
        raise ValueError("All coverage indicators must be binary")
    result = {r["model"]: {k for k in pattern_ids if r[k] == "1"} for r in rows}
    if len(result) != len(rows):
        raise ValueError("Duplicate model")
    return result


def compare_teams(models: dict[str, set[str]]) -> Iterator[tuple[tuple[str, ...], set[str]]]:
    """Try every nonempty subset, counting each observed pattern once."""
    for size in range(1, len(models) + 1):
        for group in combinations(models, size):
            yield group, set[str]().union(*(models[name] for name in group))


def shortlist_summary(source: str) -> tuple[int, list[float]]:
    rows = [r for r in read_csv("shortlists.csv") if r["source"] == source]
    if not rows or len({r["model"] for r in rows}) != len(rows):
        raise ValueError("Expected one row for each model")
    counts = [int(r["pairs"]) for r in rows]
    if min(counts) <= 0:
        raise ValueError("Every model needs a positive pair count")
    pairs = sum(counts)
    means = [
        sum(float(r[key]) for r in rows) / pairs
        for key in ("first_total", "random_expected_total", "prefer_new_total")
    ]
    return pairs, means


def main() -> None:
    models = coverage()
    all_patterns = set[str]().union(*models.values())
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
        print(
            f"{source} ({pairs} pairs) | first {first:.2f} | "
            f"random expectation {random:.2f} | prefer new {new:.2f}"
        )


if __name__ == "__main__":
    main()
