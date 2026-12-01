#!/usr/bin/env python3
"""Reproduce the November multigraph experiment and search an offline OEIS export."""

import argparse
import gzip
import hashlib
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path


PREFIXES = {
    "five diagonals": (328, 6688, 134092, 2680600, 53541544),
    "upper triangular": (2, 8, 60, 776, 15944, 484912),
    "cube, diary": (2, 15, 2656),
    "cube, extended": (2, 15, 2656, 619801985),
    "expander, diary": (1, 4, 3417, 761496),
    "simplified cover, diary": (2, 2656),
    "simplified cover, extended": (2, 2656, 239108985612),
    "northern": (2, 4, 16, 60, 432, 2712),
}


@lru_cache(maxsize=None)
def join_components(partition, u, v):
    """The updated forest partition, or None if the new edge closes a cycle."""
    left, right = partition[u], partition[v]
    if left == right:
        return None
    return tuple(left if label == right else label for label in partition)


def multigraphs():
    n, edge_limit = 6, 6
    edges = list(combinations_with_replacement(range(n), 2))
    # Each coordinate is <= 2 * edge_limit, even when all edges are loops.
    base = 2 * edge_limit + 1
    increments = [base**u + base**v for u, v in edges]
    # Each bit stands for one of the 64 labelled two-colourings.
    allowed = [
        sum(1 << c for c in range(1 << n) if ((c >> u) & 1) != ((c >> v) & 1))
        for u, v in edges
    ]
    per_size = Counter()

    def visit(selected, first, degrees, forests, colourings):
        forest_count = sum(forests.values())
        gap = len(degrees) - forest_count
        bipartite = bool(colourings)
        if gap < 0 or (gap == 0) != bipartite:
            raise ValueError(f"Mismatch on {selected}: gap={gap}, bipartite={bipartite}")
        per_size[len(selected), bipartite] += 1
        if len(selected) == edge_limit:
            return

        # Nondescending edge types enumerate each multiset exactly once.
        # Copies are still distinct choices when enumerating its subforests.
        for i in range(first, len(edges)):
            u, v = edges[i]
            more_degrees = degrees | {value + increments[i] for value in degrees}
            more_forests = forests.copy()
            for partition, count in forests.items():
                target = join_components(partition, u, v)
                if target is not None:
                    more_forests[target] += count
            visit(selected + (edges[i],), i, more_degrees, more_forests, colourings & allowed[i])

    visit((), 0, {0}, Counter({tuple(range(n)): 1}), (1 << (1 << n)) - 1)
    print("edges  equality/bipartite  strict/non-bipartite")
    for h in range(edge_limit + 1):
        equal, strict = per_size[h, True], per_size[h, False]
        if equal + strict != comb(len(edges) + h - 1, h):
            raise ValueError(f"Incomplete enumeration at edge count {h}")
        print(f"{h:5}  {equal:18}  {strict:20}")
    equal = sum(per_size[h, True] for h in range(edge_limit + 1))
    total = sum(per_size.values())
    print(f"Total: {total}; equality: {equal}; strict: {total - equal}.")


def oeis(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    print(f"Compressed-file SHA-256: {digest.hexdigest()}")

    # The export stores comma-delimited integers. Add a comma at either end
    # so 15 cannot match inside 115 or -15. Look anywhere in each main list.
    patterns = {
        label: b"," + b",".join(str(x).encode("ascii") for x in prefix) + b","
        for label, prefix in PREFIXES.items()
    }
    matches = {label: [] for label in patterns}
    records = 0
    with gzip.open(path, "rb") as source:
        for line in source:
            if not line.startswith(b"A"):
                continue
            accession, raw_terms = line.split(None, 1)
            terms = b"," + b"".join(raw_terms.split()).strip(b",") + b","
            records += 1
            for label, pattern in patterns.items():
                if pattern in terms:
                    matches[label].append(accession.decode("ascii"))
    print(f"Main term lists scanned: {records}")
    for label, ids in matches.items():
        print(f"{label} {PREFIXES[label]}: {', '.join(ids) if ids else 'no match'}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("multigraphs", help="enumerate six labelled vertices and up to six edges")
    search = commands.add_parser("oeis", help="search the main term lists in a local stripped.gz")
    search.add_argument("archive", type=Path)
    args = parser.parse_args()
    if args.command == "oeis":
        oeis(args.archive)
    else:
        multigraphs()


if __name__ == "__main__":
    main()
