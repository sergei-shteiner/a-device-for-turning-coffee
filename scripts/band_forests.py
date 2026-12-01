#!/usr/bin/env python3
"""Count forests on matrix supports and rectangular grids with Python integers."""

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import product


def canonical(labels):
    blocks = {}
    return tuple(blocks.setdefault(label, len(blocks)) for label in labels)


def advance(states, active, added, edges, kept, colors):
    """Introduce vertices, choose an acyclic subset of new edges, forget vertices."""
    vertices = active + added
    positions = {vertex: index for index, vertex in enumerate(vertices)}
    next_states = {}
    for state, count in states.items():
        first_new_block = max(state, default=-1) + 1
        singletons = tuple(range(first_new_block, first_new_block + len(added)))
        next_states[state + singletons] = count
    for left, right in edges:
        left_index, right_index = positions[left], positions[right]
        previous = next_states
        next_states = defaultdict(int, previous)
        for state, count in previous.items():
            left_block, right_block = state[left_index], state[right_index]
            if left_block != right_block and colors:
                merged = canonical(
                    left_block if label == right_block else label for label in state
                )
                next_states[merged] += colors * count

    kept_indices = tuple(positions[vertex] for vertex in kept)
    projected = defaultdict(int)
    for state, count in next_states.items():
        reduced = canonical(state[index] for index in kept_indices)
        projected[reduced] += count
    return dict(projected)


def band_layers(rows, columns, offsets):
    """Yield the vertices and edges introduced at each max(i,j) index."""
    offsets = tuple(sorted(set(offsets)))
    upper = max(0, max(offsets, default=0))
    lower = max(0, -min(offsets, default=0))
    for layer in range(max(rows, columns)):
        added = tuple(
            vertex for vertex, length in ((2 * layer, rows), (2 * layer + 1, columns))
            if layer < length
        )
        edges = []
        for offset in offsets:
            row = layer - max(offset, 0)
            column = layer + min(offset, 0)
            if 0 <= row < rows and 0 <= column < columns:
                edges.append((2 * row, 2 * column + 1))
        kept_rows = range(max(0, layer + 1 - upper), min(layer + 1, rows))
        kept_columns = range(max(0, layer + 1 - lower), min(layer + 1, columns))
        kept = tuple(sorted([2 * row for row in kept_rows]
                            + [2 * column + 1 for column in kept_columns]))
        yield added, edges, kept


def grid_layers(height, length):
    """Yield the new vertices, vertical edges and horizontal edges of each column."""
    for column in range(length):
        first = column * height
        added = tuple(range(first, first + height))
        edges = [(vertex - 1, vertex) for vertex in added[1:]]
        if column:
            edges.extend((vertex - height, vertex) for vertex in added)
        yield added, edges, added


def counts(layers, colors):
    """Return the number of forests at each prefix, including the empty graph."""
    states, active = {(): 1}, ()
    yield 1
    for added, edges, kept in layers:
        states = advance(states, active, added, edges, kept, colors)
        active = kept
        yield sum(states.values())


def repeating_transfer(layers, colors):
    """Use the final layer as a repeating step and return its reachable matrix."""
    layers = list(layers)
    initial, active = {(): 1}, ()
    for added, edges, kept in layers[:-1]:
        initial = advance(initial, active, added, edges, kept, colors)
        active = kept
    added, edges, kept = layers[-1]
    if len(active) != len(kept):
        raise ValueError("a repeating step must preserve the frontier length")

    transitions = {}
    pending = list(initial)
    while pending:
        state = pending.pop()
        if state not in transitions:
            successors = advance({state: 1}, active, added, edges, kept, colors)
            transitions[state] = successors
            pending.extend(successors.keys() - transitions.keys())
    partitions = sorted(transitions)
    row_vector = [initial.get(state, 0) for state in partitions]
    matrix = [[transitions[state].get(next_state, 0) for next_state in partitions]
              for state in partitions]
    return partitions, row_vector, matrix


def recurrence(row_vector, matrix):
    """Find the minimal recurrence of u*T^n*1 over Q by Berlekamp–Massey."""
    dimension = len(matrix)
    sequence = []
    for _ in range(2 * dimension):
        sequence.append(sum(row_vector))
        row_vector = [sum(count * row[column] for count, row in zip(row_vector, matrix))
                      for column in range(dimension)]

    # coefficients encode a_n + c_1 a_(n-1) + ... + c_d a_(n-d) = 0.
    coefficients, previous = [Fraction(1)], [Fraction(1)]
    order, shift, previous_discrepancy = 0, 1, Fraction(1)
    for index, value in enumerate(sequence):
        discrepancy = value + sum(coefficients[j] * sequence[index - j]
                                  for j in range(1, order + 1))
        if discrepancy == 0:
            shift += 1
            continue
        old = coefficients.copy()
        coefficients.extend([Fraction(0)] * (len(previous) + shift - len(coefficients)))
        quotient = discrepancy / previous_discrepancy
        for j, coefficient in enumerate(previous):
            coefficients[j + shift] -= quotient * coefficient
        if 2 * order <= index:
            order = index + 1 - order
            previous, shift, previous_discrepancy = old, 1, discrepancy
        else:
            shift += 1

    # The residual has the same transfer matrix, so dim(T) zeros certify all others.
    assert 0 < order <= dimension
    residuals = [sum(coefficients[j] * sequence[index - j] for j in range(order + 1))
                 for index in range(order, order + dimension)]
    assert residuals == [0] * dimension
    return [-coefficient for coefficient in coefficients[1:order + 1]]


def direct_margin_count(rows, columns, offsets, colors):
    """Check small instances independently by enumerating the matrices themselves."""
    support = [(row, column) for row in range(rows) for column in range(columns)
               if column - row in offsets]
    margins = set()
    for values in product(range(colors + 1), repeat=len(support)):
        sums = [0] * (rows + columns)
        for (row, column), value in zip(support, values):
            sums[row] += value
            sums[rows + column] += value
        margins.add(tuple(sums))
    return len(margins)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="shape", required=True)
    for name in ("band", "grid"):
        command = commands.add_parser(name)
        command.add_argument("--colors", type=int, default=1)
        command.add_argument("--prefixes", action="store_true")
        command.add_argument("--recurrence", action="store_true")
        if name == "band":
            command.add_argument("rows", type=int)
            command.add_argument("columns", type=int)
            command.add_argument("offsets", type=int, nargs="+")
            command.add_argument("--brute-check", action="store_true")
        else:
            command.add_argument("height", type=int)
            command.add_argument("length", type=int)
    args = parser.parse_args()
    if args.shape == "band":
        dimensions = args.rows, args.columns
        layers = band_layers(*dimensions, args.offsets)
    else:
        dimensions = args.height, args.length
        layers = grid_layers(*dimensions)
    if min(*dimensions, args.colors) < 0:
        parser.error("sizes and color count must be nonnegative")
    if args.recurrence:
        if args.shape == "band":
            if args.rows != args.columns:
                parser.error("--recurrence for bands uses a square sequence")
            start = max(abs(offset) for offset in args.offsets)
            layers = band_layers(start + 1, start + 1, args.offsets)
        else:
            start = 1
            layers = grid_layers(args.height, 2)
        _, initial, matrix = repeating_transfer(layers, args.colors)
        coefficients = recurrence(initial, matrix)
        print("frontier states:", len(matrix))
        print("first recurrence index:", start + len(coefficients))
        print("coefficients, newest first:", *(str(c) for c in coefficients))
        return
    prefix_counts = counts(layers, args.colors)
    if args.prefixes:
        result = list(prefix_counts)
    else:
        for value in prefix_counts:
            pass
        result = [value]
    if args.shape == "band" and args.brute_check:
        brute = direct_margin_count(*dimensions, set(args.offsets), args.colors)
        if result[-1] != brute:
            parser.error(f"forest count {result[-1]} differs from margin count {brute}")
    print(*result)


if __name__ == "__main__":
    main()
