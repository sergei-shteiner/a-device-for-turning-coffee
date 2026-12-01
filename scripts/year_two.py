#!/usr/bin/env python3
"""Certify the edge-weight recurrences and Hankel determinants from topics/extensions."""

from band_forests import band_layers, repeating_transfer


def polynomial(x, coefficients):
    """Horner evaluation, with coefficients in increasing degree."""
    value = 0
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value


def four_coefficients(q):
    return [1 + 4*q + 9*q**2, -q**2 * (3 + 8*q + 6*q**2),
            2*q**4 * (1+q) * (1+3*q), -q**4 * (1+q)**2 * (1+3*q)**2,
            q**6 * (1+q)**4]


def five_coefficients(q):
    return [1 + 5*q + 15*q**2, q**2 * polynomial(q, [-3,-2,10]),
            -q**2 * polynomial(q, [2,23,105,222,165]),
            -q**4 * polynomial(q, [-4,-24,-27,42,85]),
            q**4 * polynomial(q, [1,19,144,563,1221,1428,648]),
            -q**6 * (1+q) * polynomial(q, [2,25,106,218,200,85]),
            -q**7 * (1+q)**2 * polynomial(q, [1,14,79,229,332,165]),
            q**9 * (1+q)**3 * polynomial(q, [1,8,31,38,10]),
            q**11 * (1+q)**5 * (1+3*q) * (1+5*q), -q**13 * (1+q)**7]


def four_hankel(q):
    return 8 * q**39 * (1+q)**8 * (1+4*q)**4 * (1+3*q+4*q**2)**2


def five_hankel(q):
    a = polynomial(q, [1,30,449,3960,22266,83724,217342,388904,445581,273910,60025])
    b = polynomial(q, [4,125,1785,15620,94025,411653,1344643,3295094,5989491,
                       7834668,6952220,3721600,896000])
    return -65536 * q**144 * (1+q)**22 * a**2 * b**2


def determinant(matrix):
    """Fraction-free Gaussian elimination on an integer matrix."""
    rows = [row[:] for row in matrix]
    denominator, sign = 1, 1
    for i in range(len(rows) - 1):
        pivot_row = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot_row is None:
            return 0
        if i != pivot_row:
            rows[i], rows[pivot_row] = rows[pivot_row], rows[i]
            sign = -sign
        pivot = rows[i][i]
        for j in range(i + 1, len(rows)):
            for k in range(i + 1, len(rows)):
                numerator = pivot * rows[j][k] - rows[j][i] * rows[i][k]
                rows[j][k], remainder = divmod(numerator, denominator)
                if remainder:
                    raise ArithmeticError('Non-exact division in Bareiss elimination')
            rows[j][i] = 0
        denominator = pivot
    return sign * rows[-1][-1]


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def certify(offsets, order, coefficients, expected_hankel):
    # The determinant's degree is at most order*(2*order+1). The vector
    # recurrence has degree at most len(offsets)*order in each coordinate.
    determinant_bound = order * (2 * order + 1)
    recurrence_bound = len(offsets) * order
    for q in range(1, determinant_bound + 2):
        _, initial, matrix = repeating_transfer(band_layers(3, 3, offsets), q)
        powers = [[1] * len(initial)]
        for _ in range(2 * order - 2):
            powers.append([dot(row, powers[-1]) for row in matrix])
        if q <= recurrence_bound + 1:
            cs = coefficients(q)
            for i, vector_entry in enumerate(powers[order]):
                rhs = dot(cs, [p[i] for p in reversed(powers[:order])])
                if vector_entry != rhs:
                    raise ValueError(f'Vector identity failed for offsets={offsets}, q={q}, i={i}')
        totals = [dot(initial, power) for power in powers]
        hankel = [totals[i:i+order] for i in range(order)]
        if determinant(hankel) != expected_hankel(q):
            raise ValueError(f'Hankel identity failed for offsets={offsets}, q={q}')
    print(f'{len(offsets)} diagonals: vector certificate at {recurrence_bound+1} weights; '
          f'Hankel certificate at {determinant_bound+1} weights; minimal order {order}.')


if __name__ == '__main__':
    certify((-1, 0, 1, 2), 5, four_coefficients, four_hankel)
    certify((-2, -1, 0, 1, 2), 10, five_coefficients, five_hankel)
