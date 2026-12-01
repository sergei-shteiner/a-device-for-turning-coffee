#!/usr/bin/env python3
"""Count all forests of labelled complete bipartite graphs, including the empty forest."""

import argparse
from math import comb, factorial


def forest_count(left, right):
    """Return the number of forests on the fixed vertices of K_(left,right)."""
    if left < 0 or right < 0:
        raise ValueError("The part sizes must be nonnegative")
    total = 0
    for k in range(min(left, right) + 1):
        matching_count = comb(left, k) * comb(right, k) * factorial(k)
        powers = (right + 1) ** (left - k) * (left + 1) ** (right - k)
        total += (-1) ** k * (k + 1) * matching_count * powers
    return total


def main():
    parser = argparse.ArgumentParser(description="Print n and A297077(n) for each requested n.")
    parser.add_argument("sizes", type=int, nargs="+")
    args = parser.parse_args()
    if min(args.sizes) < 0:
        parser.error("Sizes must be nonnegative")
    for n in args.sizes:
        print(n, forest_count(n, n))


if __name__ == "__main__":
    main()
