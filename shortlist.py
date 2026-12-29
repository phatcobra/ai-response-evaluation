"""Compare three ways to pick a limited number of answers each round.

Inputs are already verified IDs with aliases resolved. Every method gets the
same ordered rounds. Unused slots expire each round. An ID counts once across
all rounds, even if selected repeatedly. The names below are fictional.
"""

from collections.abc import Iterable
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Scores:
    first: int
    expected_random: Fraction
    history_aware: int


def prefer_new(ids: list[str], seen: set[str], quota: int) -> list[str]:
    """Keep input order within each group. Fill spare slots with repeats."""
    new = [item for item in ids if item not in seen]
    repeats = [item for item in ids if item in seen]
    return (new + repeats)[:quota]


def compare(rounds: Iterable[Iterable[str]], quota: int) -> Scores:
    """Score both ordered rules and compute the exact random expectation."""
    if type(quota) is not int or quota < 1:
        raise ValueError("quota must be a positive integer")

    first: set[str] = set()
    history: set[str] = set()
    missed: dict[str, Fraction] = {}

    for row in rounds:
        ids = list(dict.fromkeys(row))  # One chance per ID in this round.
        if not ids:
            continue
        picks = min(quota, len(ids))
        first.update(ids[:picks])
        history.update(prefer_new(ids, history, picks))

        # A uniform draw without replacement misses each ID with probability
        # (size - picks) / size. Independent rounds multiply these probabilities.
        miss = Fraction(len(ids) - picks, len(ids))
        for item in ids:
            missed[item] = missed.get(item, Fraction(1)) * miss

    # Each ID contributes its probability of being selected at least once.
    expected = sum((1 - p for p in missed.values()), Fraction(0))
    return Scores(len(first), expected, len(history))


def main() -> None:
    examples: list[tuple[str, int, list[list[str]]]] = [
        (
            "Repeated leaders",
            2,
            [
                ["Ana", "Ben", "Cam", "Dee"],
                ["Ana", "Ben", "Eli", "Fay"],
                ["Ana", "Ben", "Cam", "Dee"],
            ],
        ),
        # Picking Ana first misses the only chance to select Ben.
        ("No lookahead", 1, [["Ana", "Ben"], ["Ana"]]),
    ]
    print("Fictional examples | distinct answers across all rounds")
    for name, quota, rounds in examples:
        scores = compare(rounds, quota)
        print(
            f"{name} (quota {quota}): first {scores.first}, "
            f"expected random {float(scores.expected_random):.2f}, "
            f"history-aware {scores.history_aware}"
        )


if __name__ == "__main__":
    main()
