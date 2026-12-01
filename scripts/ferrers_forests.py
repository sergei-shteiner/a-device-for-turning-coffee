#!/usr/bin/env python3
"""Count forests by number of edges in a bipartite graph with nested rows."""

import argparse
from collections import Counter
from itertools import product
from math import comb


def forest_polynomial(row_degrees, *, track_edges=True):
    """Return coefficient tuple, or a singleton containing the total.

    Isolated rows and columns do not affect the answer. Process the other
    rows in increasing order of degree. A state records the number of
    introduced columns in each connected component. Isolated rows can be
    forgotten because they have no edges to any future vertex.
    """
    distribution = {((), 0): 1}
    old_degree = 0
    for degree in sorted(row_degrees):
        if degree < 0:
            raise ValueError("Row degrees must be nonnegative")
        introduced = degree - old_degree
        old_degree = degree
        updated = Counter()
        for (partition, edge_count), weight in distribution.items():
            groups = Counter(partition)
            groups[1] += introduced
            sizes = tuple(sorted(size for size in groups if groups[size]))
            choices = (range(groups[size] + 1) for size in sizes)
            for selection in product(*choices):
                merged_size = 0
                new_edges = 0
                multiplicity = weight
                survivors = []
                for size, picked in zip(sizes, selection):
                    survivors.extend([size] * (groups[size] - picked))
                    merged_size += size * picked
                    new_edges += picked
                    multiplicity *= comb(groups[size], picked) * size**picked
                if merged_size:
                    survivors.append(merged_size)
                state = tuple(sorted(survivors))
                updated[state, edge_count + new_edges if track_edges else 0] += multiplicity
        distribution = updated

    coefficients = [0] * (1 + max(count for _, count in distribution))
    for (_, count), weight in distribution.items():
        coefficients[count] += weight
    return tuple(coefficients)


def row_degrees(family, n):
    if family == "triangular":
        return range(1, n + 1)
    if family == "northern":
        return range(n, 0, -2)
    if family == "complete":
        return (n,) * n
    raise ValueError(f"Unknown family: {family}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", choices=["triangular", "northern", "complete"])
    parser.add_argument("n", type=int, help="largest side length")
    parser.add_argument("--polynomial", action="store_true", help="print coefficients by edge count")
    args = parser.parse_args()
    if args.n < 0:
        parser.error("n must be nonnegative")
    for n in range(1, args.n + 1):
        coefficients = forest_polynomial(row_degrees(args.family, n), track_edges=args.polynomial)
        if args.polynomial:
            print(n, sum(coefficients), *coefficients)
        else:
            print(n, coefficients[0])


if __name__ == "__main__":
    main()
