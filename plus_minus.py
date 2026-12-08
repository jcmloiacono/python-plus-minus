"""Calculate the proportions of positive, negative and zero values."""

import argparse
from collections.abc import Sequence


def proportions(numbers: Sequence[int]) -> tuple[float, float, float]:
    """Return positive, negative and zero proportions for a non-empty sequence."""
    if not numbers:
        raise ValueError("Provide at least one number.")
    positive = sum(number > 0 for number in numbers)
    negative = sum(number < 0 for number in numbers)
    zero = len(numbers) - positive - negative
    return positive / len(numbers), negative / len(numbers), zero / len(numbers)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numbers", nargs="+", type=int, help="one or more integers")
    args = parser.parse_args()
    for value in proportions(args.numbers):
        print(f"{value:.6f}")


if __name__ == "__main__":
    main()
