#!/usr/bin/env python3
"""Exact frontier counts for the diary's cube and expander examples."""

import argparse
from collections import Counter


def canonical(partition):
    labels = {}
    return tuple(labels.setdefault(label, len(labels)) for label in partition)


def count_forests(vertex_count, edges):
    """Count all acyclic edge subsets. Parallel copies are distinguishable."""
    incoming = [Counter() for _ in range(vertex_count)]
    last_use = list(range(vertex_count))
    for a, b in edges:
        if not (0 <= a < vertex_count and 0 <= b < vertex_count):
            raise ValueError(f"Edge {(a, b)} is outside the vertex set")
        if a == b:
            continue
        u, v = sorted((a, b))
        incoming[v][u] += 1
        last_use[u] = max(last_use[u], v)

    active = []
    counts = {(): 1}
    for v in range(vertex_count):
        counts = {state + (max(state, default=-1) + 1,): w for state, w in counts.items()}
        positions = {u: i for i, u in enumerate(active)}
        for u, multiplicity in incoming[v].items():
            idx = positions[u]
            updated = Counter(counts)
            for state, weight in counts.items():
                a, b = state[idx], state[-1]
                if a != b:
                    merged = canonical(a if c == b else c for c in state)
                    updated[merged] += weight * multiplicity
            counts = updated

        active.append(v)
        keep = [i for i, u in enumerate(active) if last_use[u] > v]
        if len(keep) != len(active):
            reduced = Counter()
            for state, weight in counts.items():
                reduced[canonical(state[i] for i in keep)] += weight
            counts = reduced
            active = [active[i] for i in keep]
    return counts[()]


def cube(dimension):
    return [
        (v, v ^ (1 << bit))
        for v in range(1 << dimension)
        for bit in range(dimension)
        if v & (1 << bit) == 0
    ]


def margulis(modulus):
    """Four forward affine generators, one undirected edge for each source."""
    edges = []
    for x in range(modulus):
        for y in range(modulus):
            source = modulus * x + y
            for a, b in ((x + 2 * y, y), (x + 2 * y + 1, y),
                         (x, y + 2 * x), (x, y + 2 * x + 1)):
                edges.append((source, modulus * (a % modulus) + b % modulus))
    return edges


def bipartite_double_cover(vertex_count, edges):
    return [(u, vertex_count + v) for a, b in edges for u, v in ((a, b), (b, a))]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", choices=["cube", "margulis", "margulis-cover"])
    parser.add_argument("n", type=int)
    parser.add_argument("--simple", action="store_true", help="discard loops and parallel copies after construction")
    args = parser.parse_args()
    if args.n < 1:
        parser.error("n must be positive")
    for n in range(1, args.n + 1):
        if args.family == "cube":
            vertices, edges = 1 << n, cube(n)
        else:
            vertices, edges = n * n, margulis(n)
            if args.family == "margulis-cover":
                edges = bipartite_double_cover(vertices, edges)
                vertices *= 2
        if args.simple:
            edges = sorted({tuple(sorted((u, v))) for u, v in edges if u != v})
        print(n, count_forests(vertices, edges), flush=True)


if __name__ == "__main__":
    main()
