#!/usr/bin/env python3
"""Exact certificates for the Dahl row-margin questions from the coffee diary."""

import argparse
from functools import cache
from itertools import product


def index_bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def subset_sums(values):
    sums = [0]
    for value in values:
        sums.extend(partial + value for partial in sums[:])
    return sums


def band_neighbourhoods(n, band):
    return tuple(
        sum(1 << i for i in range(max(0, j - band), min(n, j + band + 1)))
        for j in range(n)
    )


def band_rank(columns, band, capacity):
    neighbours = band_neighbourhoods(len(columns), band)
    return [
        sum(min(column, capacity * (cut & mask).bit_count())
            for column, mask in zip(columns, neighbours))
        for cut in range(1 << len(columns))
    ]


def worst_cut(rows, columns, band, capacity):
    """Return maximum Ore--Ryser violation and a cut attaining it.

    Row and column indices are zero-based. The caller separately checks equal
    totals, nonnegative margins and the column capacity bounds.
    """
    n = len(rows)
    if len(columns) != n:
        raise ValueError("a square band is required")
    window = (1 << (2 * band)) - 1
    states = {0: 0}
    history = []
    for i in range(n + band):
        next_states = {}
        predecessors = {}
        for state, score in states.items():
            for selected in (range(2) if i < n else range(1)):
                extended = 2 * state + selected
                new_score = score
                if selected:
                    new_score += rows[i]
                if i >= band:
                    new_score -= min(columns[i - band], capacity * extended.bit_count())
                new_state = extended & window
                if new_state not in next_states or new_score > next_states[new_state]:
                    next_states[new_state] = new_score
                    predecessors[new_state] = (state, selected)
        states = next_states
        history.append(predecessors)
    state = max(states, key=states.get)
    score = states[state]
    cut_bytes = bytearray((n + 7) // 8)
    for i in reversed(range(n + band)):
        state, selected = history[i][state]
        if selected:
            cut_bytes[i // 8] |= 1 << (i % 8)
    return score, int.from_bytes(cut_bytes, "little")


def tridiagonal_realization(rows, columns, lower, diagonal, upper):
    """Return the three diagonals within the supplied capacities, or None."""
    n = len(rows)
    if len(columns) != n or len(diagonal) != n or len(lower) != max(0, n - 1) \
            or len(upper) != max(0, n - 1):
        raise ValueError("incompatible margin and diagonal lengths")
    if any(entry < 0 for entries in (rows, columns, lower, diagonal, upper) for entry in entries):
        raise ValueError("margins and capacities must be nonnegative")
    if sum(rows) != sum(columns):
        return None

    intervals = [(0, 0)]
    differences = [0]
    for i in range(n):
        previous = differences[-1]
        delta = previous + rows[i] - columns[i]
        differences.append(delta)
        if i == n - 1:
            left, right = 0, 0
        else:
            left, right = max(0, delta), min(upper[i], lower[i] + delta)
        prev_left, prev_right = intervals[-1]
        total = rows[i] + previous
        next_left = max(left, total - diagonal[i] - prev_right)
        next_right = min(right, total - prev_left)
        if next_left > next_right:
            return None
        intervals.append((next_left, next_right))

    a = [0] * (n + 1)
    for i in reversed(range(n)):
        a[i] = max(intervals[i][0], rows[i] + differences[i] - diagonal[i] - a[i + 1])
    below = tuple(a[i] - differences[i] for i in range(1, n))
    main = tuple(rows[i] + differences[i] - a[i] - a[i + 1] for i in range(n))
    return below, main, tuple(a[1:n])


def independent_feasible_rows(columns, band, capacity):
    neighbours = band_neighbourhoods(len(columns), band)
    feasible = {tuple(0 for _ in columns)}
    for j, column in enumerate(columns):
        positions = tuple(index_bits(neighbours[j]))
        contributions = []
        for values in product(range(capacity + 1), repeat=len(positions)):
            if sum(values) == column:
                contribution = [0] * len(columns)
                for position, value in zip(positions, values):
                    contribution[position] = value
                contributions.append(contribution)
        feasible = {
            tuple(a + b for a, b in zip(row, contribution))
            for row in feasible
            for contribution in contributions
        }
    return feasible


@cache
def boxed_margins(n, band, capacity):
    bounds = [capacity * mask.bit_count() for mask in band_neighbourhoods(n, band)]
    grouped = [[] for _ in range(sum(bounds) + 1)]
    for margins in product(*(range(bound + 1) for bound in bounds)):
        grouped[sum(margins)].append(margins)
    return grouped


def minimal_masks(masks):
    kept = []
    for mask in sorted(set(masks), key=lambda mask: (mask.bit_count(), mask)):
        if not any(previous & mask == previous for previous in kept):
            kept.append(mask)
    return tuple(kept)


def cover_instance(columns, band, capacity, check_dp=False):
    n = len(columns)
    rank = band_rank(columns, band, capacity)
    rows_by_total = boxed_margins(n, band, capacity)[sum(columns)]
    all_cuts = range(1, (1 << n) - 1)
    bounds = [capacity * mask.bit_count() for mask in band_neighbourhoods(n, band)]
    bound_sums = subset_sums(bounds)
    candidates = [cut for cut in all_cuts if rank[cut] < min(bound_sums[cut], sum(columns))]
    bad = {}
    feasible = set()
    for rows in rows_by_total:
        row_sums = subset_sums(rows)
        violations = sum(1 << cut for cut in candidates if row_sums[cut] > rank[cut])
        if check_dp:
            score, cut = worst_cut(rows, columns, band, capacity)
            assert score == max(a - b for a, b in zip(row_sums, rank))
            assert score == row_sums[cut] - rank[cut]
        if violations:
            bad.setdefault(violations, rows)
        else:
            feasible.add(rows)
    return minimal_masks(bad), bad, feasible


def minimum_hitting_sets(clauses, count_all=True):
    """Return an exact minimum cover size and minimum covers as bit masks."""
    @cache
    def search(remaining):
        if not remaining:
            return (0, frozenset((0,)))
        if not count_all:
            coverage = {}
            for position, clause in enumerate(remaining):
                for index in index_bits(clause):
                    coverage[index] = coverage.get(index, 0) | (1 << position)
            preferred = 0
            accepted = []
            for index in sorted(coverage, key=lambda i: -coverage[i].bit_count()):
                covered = coverage[index]
                if not any(other & covered == covered for other in accepted):
                    preferred |= 1 << index
                    accepted.append(covered)
            simplified = minimal_masks(clause & preferred for clause in remaining)
            if simplified != remaining:
                return search(simplified)
        clause = remaining[0]
        if count_all:
            best_size = 1 + len(remaining)
            solutions = set()
            choices = index_bits(clause)
        else:
            initial = greedy_cover(remaining)
            best_size = initial.bit_count()
            solutions = {initial}
            choices = sorted(index_bits(clause), key=lambda i: -coverage[i].bit_count())
        for index in choices:
            bit = 1 << index
            following = tuple(other for other in remaining if not (other & bit))
            if not count_all and 1 + disjoint_clause_count(following) >= best_size:
                continue
            size, tail = search(following)
            size += 1
            if size > best_size:
                continue
            if size < best_size:
                best_size = size
                solutions.clear()
            if count_all:
                solutions.update(bit | cover for cover in tail)
            elif not solutions:
                solutions.add(bit | next(iter(tail)))
        return best_size, frozenset(solutions)

    return search(clauses)


def disjoint_clause_count(clauses):
    used = 0
    result = 0
    for clause in clauses:
        if not clause & used:
            used |= clause
            result += 1
    return result


def greedy_cover(clauses):
    chosen = 0
    while clauses:
        counts = {}
        for clause in clauses:
            for index in index_bits(clause):
                counts[index] = counts.get(index, 0) + 1
        bit = 1 << max(counts, key=counts.get)
        chosen |= bit
        clauses = tuple(clause for clause in clauses if not clause & bit)
    return chosen


def components(vertices, hyperedges):
    groups = [1 << i for i in index_bits(vertices)]
    for edge in hyperedges:
        merged = 0
        untouched = []
        for group in groups:
            if group & edge:
                merged |= group
            else:
                untouched.append(group)
        if merged:
            untouched.append(merged)
        groups = untouched
    return groups


@cache
def alternating_runs(block):
    rows = tuple(index_bits(block))
    words = []
    for first in range(1, len(rows)):
        for last in range(first, len(rows)):
            cut = sum(
                1 << row for i, row in enumerate(rows, 1)
                if max(0, min(i - 1, last) - first + 1) % 2 == 0
            )
            words.extend((cut, block ^ cut))
    return tuple(words)


def proper_subsets(block):
    cut = (block - 1) & block
    while cut:
        yield cut
        cut = (cut - 1) & block


def facet_cuts(columns, band, capacity):
    """Sufficient Hall cuts from facets and fixed component-sum equations."""
    n = len(columns)
    full = (1 << n) - 1
    neighbours = band_neighbourhoods(n, band)
    bounds = subset_sums([capacity * mask.bit_count() for mask in neighbours])
    total = sum(columns)
    variable = [mask for s, mask in zip(columns, neighbours) if 0 < s < capacity * mask.bit_count()]
    necessary = set()
    for block in components(full, variable):
        if block != full:
            necessary.update((block, full ^ block))
        cuts = alternating_runs(block) if band == 1 else proper_subsets(block)
        for cut in cuts:
            other = block ^ cut
            inside = []
            outside = []
            for s, mask in zip(columns, neighbours):
                i_mask = cut & mask
                o_mask = other & mask
                inside_capacity = capacity * i_mask.bit_count()
                outside_capacity = capacity * o_mask.bit_count()
                if 0 < s < inside_capacity:
                    inside.append(i_mask)
                if 0 < s - inside_capacity < outside_capacity:
                    outside.append(o_mask)
            if len(components(cut, inside)) == 1 and len(components(other, outside)) == 1:
                necessary.add(cut)
    return {
        cut for cut in necessary
        if sum(min(s, capacity * (cut & mask).bit_count()) for s, mask in zip(columns, neighbours))
        < min(total, bounds[cut])
    }


def label_cut(cut):
    return tuple(i + 1 for i in index_bits(cut))


def label_cover(cover):
    return [label_cut(cut) for cut in index_bits(cover)]


def verify_forced_cut(columns, band, selected_rows, exchanges, capacity=1):
    """Check a single-cut witness from the lower-bound constructions."""
    n = len(columns)
    inside = set(selected_rows)
    outside = set(range(1, n + 1)) - inside
    neighbours = band_neighbourhoods(n, band)
    bounds = [capacity * mask.bit_count() for mask in neighbours]
    rows = [0] * n
    assert len({j for _, _, j in exchanges}) == len(exchanges)
    forced = {j: (left, right) for left, right, j in exchanges}
    for j, (column, mask) in enumerate(zip(columns, neighbours), 1):
        support = {i + 1 for i in index_bits(mask)}
        assert j not in forced or set(forced[j]) <= support
        left, right = forced.get(j, (0, 0))
        inside_demand = min(column, capacity * len(support & inside))
        for side, demand in ((inside, inside_demand), (outside, column - inside_demand)):
            remaining = demand - int(left in side)
            assert remaining >= 0
            for i in sorted(support & side):
                initial = int(i == left)
                room = capacity - initial - int(i == right)
                additional = min(remaining, room)
                rows[i - 1] += initial + additional
                remaining -= additional
            assert remaining == 0
    rows[min(outside) - 1] -= 1
    rows[max(inside) - 1] += 1
    assert all(0 <= row <= bound for row, bound in zip(rows, bounds))
    rank = band_rank(columns, band, capacity)
    violations = [cut for cut, (left, right) in enumerate(zip(subset_sums(rows), rank)) if left > right]
    assert violations == [sum(1 << (i - 1) for i in inside)]


def verify_lower_bounds():
    count_tridiagonal = {1: 0, 2: 0}
    count_pentadiagonal = 0
    for n in range(4, 10):
        for capacity in (1, 2):
            if capacity == 1:
                columns = tuple(1 if j % 2 or j == n else 2 for j in range(1, n + 1))
            else:
                columns = (1, *((capacity + 1,) * (n - 2)), 1)
            expected = n * (n - 1) // 2 - 3 if capacity == 1 else n * (n - 3) + 4
            cuts = facet_cuts(columns, 1, capacity)
            assert len(cuts) == expected
            for cut in cuts:
                inside = label_cut(cut)
                outside = label_cut(((1 << n) - 1) ^ cut)
                switches = [i for i in range(1, n) if (i in inside) != (i + 1 in inside)]
                paths = []
                for side in (inside, outside):
                    for left, right in zip(side, side[1:]):
                        column = left if right == left + 1 and right <= switches[0] else left + 1
                        paths.append((left, right, column))
                verify_forced_cut(columns, 1, inside, paths, capacity)
                count_tridiagonal[capacity] += 1
        m = n // 2
        widths = band_neighbourhoods(n, 2)
        columns = tuple(1 if j % 2 else mask.bit_count() - 1 for j, mask in enumerate(widths, 1))
        for choices in product(range(2), repeat=m):
            inside = tuple(2 * t + 1 + choice for t, choice in enumerate(choices))
            outside = tuple(2 * t + 2 - choice for t, choice in enumerate(choices))
            paths = [
                *((left, right, 2 * t + 1) for t, (left, right) in enumerate(zip(inside, inside[1:]), 1)),
                *((left, right, 2 * t) for t, (left, right) in enumerate(zip(outside, outside[1:]), 1)),
            ]
            if n % 2:
                paths.append((outside[-1], n, 2 * m))
            verify_forced_cut(columns, 2, inside, paths)
            count_pentadiagonal += 1
    print(f"Lower-bound certificates for n=4..9: {count_tridiagonal[1]} binary tridiagonal, "
          f"{count_tridiagonal[2]} ternary tridiagonal, {count_pentadiagonal} pentadiagonal")


def verify_example():
    columns = (1, 2, 1, 2)
    clauses, bad, feasible = cover_instance(columns, 1, 1, check_dp=True)
    assert feasible == independent_feasible_rows(columns, 1, 1)
    rank = band_rank(columns, 1, 1)
    size, solutions = minimum_hitting_sets(clauses)
    assert size == 4
    assert rank[0b1010] == 4
    for candidate in boxed_margins(4, 1, 1)[sum(columns)]:
        actual = tridiagonal_realization(candidate, columns, (1,) * 3, (1,) * 4, (1,) * 3)
        assert (actual is not None) == (candidate in feasible)
        if actual is not None:
            below, main, above = actual
            assert tuple(a + b + c for a, b, c in zip((0, *below), main, (*above, 0))) == candidate
            assert tuple(a + b + c for a, b, c in zip((0, *above), main, (*below, 0))) == columns
    print(f"S={columns}: feasible row margins={len(feasible)}, minimum={size}, "
          f"number of minimum families={len(solutions)}")
    for cover in sorted(solutions):
        print("minimum family:", [(label_cut(cut), rank[cut]) for cut in index_bits(cover)])
    rows = (0, 3, 1, 2)
    violations = sum(
        1 << cut for cut, (left, right) in enumerate(zip(subset_sums(rows), rank)) if left > right
    )
    print("witness", rows, "violates", label_cover(violations))
    print("minimal witness masks:")
    for clause in clauses:
        print(bad[clause], label_cover(clause))


def exhaustive_minimax(n, band, capacity, count_all):
    margins = boxed_margins(n, band, capacity)
    worst_size = 0
    worst_columns = None
    worst_count = 0
    representatives = (s for group in margins for s in group if s <= s[::-1])
    if count_all:
        work = ((None, s) for s in representatives)
    else:
        work = sorted(((len(facet_cuts(s, band, capacity)), s) for s in representatives), reverse=True)
    for upper, columns in work:
        if upper is not None and upper <= worst_size:
            break
        clauses, _, _ = cover_instance(columns, band, capacity)
        if not count_all and greedy_cover(clauses).bit_count() <= worst_size:
            continue
        size, covers = minimum_hitting_sets(clauses, count_all)
        if size > worst_size:
            worst_size = size
            worst_columns = columns
        worst_count = max(worst_count, len(covers))
    print(f"n={n}, band={band}, capacity={capacity}: minimax={worst_size}, "
          f"witness S={worst_columns}, "
          f"max number of minimum families={worst_count if count_all else 'not counted'}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minimax", type=int, help="compute all sizes up to n")
    parser.add_argument("--band", type=int, default=1)
    parser.add_argument("--capacity", type=int, default=1)
    parser.add_argument("--count-family", action="store_true")
    args = parser.parse_args()
    if args.minimax is None:
        verify_example()
        verify_lower_bounds()
    else:
        for n in range(1, args.minimax + 1):
            exhaustive_minimax(n, args.band, args.capacity, args.count_family)


if __name__ == "__main__":
    main()
