#!/usr/bin/env python3
"""Verify the two-copy XOR receiver with integer and rational arithmetic.

The 16 main columns and terminal effects are explicit data. The other two
branches are the analytic four-mode spectator receivers. Independent address
translations, the common leading-bit-preserving shear, and private-sign
characters give the physical covariant receiver described in the proof.
"""

from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json


CERTIFICATE = Path(__file__).with_name("xor_rank10_receiver.json")


def dot(first, second):
    return sum(a * b for a, b in zip(first, second))


def check_strictly_positive(numerators):
    """Exact symmetric elimination. Positive pivots certify strict positivity."""
    dimension = len(numerators)
    matrix = [[Fraction(entry) for entry in row] for row in numerators]
    assert all(matrix[i][j] == matrix[j][i]
               for i in range(dimension) for j in range(dimension))
    for k in range(dimension):
        pivot = matrix[k][k]
        assert pivot > 0
        for i in range(k + 1, dimension):
            for j in range(k + 1, dimension):
                matrix[i][j] -= matrix[i][k] * matrix[k][j] / pivot


def main():
    data = json.loads(CERTIFICATE.read_text())
    denominator = data["scale"]
    regularizer = data["diagonal_regularizer"]
    dimension = data["dimension"]
    labels = data["main_labels"]
    weighted_columns = data["main_weighted_columns"]
    b = Fraction(data["satellite_b"])

    assert dimension == 10
    assert labels == [0] + [2**a + 2**c for a, c in combinations(range(8), 2)
                            if a not in (2, 3) and c not in (2, 3)]
    assert len(weighted_columns) == len(labels)
    assert all(len(row) == dimension for row in weighted_columns)
    weights = {label: Fraction(dot(row, row), denominator**2)
               for label, row in zip(labels, weighted_columns)}
    # Half the orbit size times the squared original sign-state amplitude.
    quotas = [(1/16, [0]), (1/32, [3]), (1/32, [48, 192]),
              (1/16, [80, 144, 96, 160]),
              (b/4, [label for label in labels if label & 3 and label & 240])]
    for quota, orbit in quotas:
        assert sum(weights[label] for label in orbit) <= Fraction(quota)

    effects_by_shift = data["xor_effect_numerators"]
    assert len(effects_by_shift) == 4
    main_visibility = Fraction(0)
    for shift, effects in enumerate(effects_by_shift):
        # Outcomes are (left 0,+), (left 0,−), (left 1,+), (left 1,−).
        # Complete the three rounded data matrices to a POVM before mixing
        # with the identity. Check every final numerator exactly.
        assert len(effects) == 3
        assert all(len(matrix) == dimension for matrix in effects)
        assert all(len(row) == dimension for matrix in effects for row in matrix)
        residual = [[denominator * (i == j) - sum(M[i][j] for M in effects)
                     for j in range(dimension)] for i in range(dimension)]
        effects = effects + [residual]
        for effect in effects:
            for j in range(dimension):
                effect[j][j] += regularizer
            check_strictly_positive(effect)
        effect_denominator = denominator + 4 * regularizer
        assert all(sum(M[i][j] for M in effects) == effect_denominator * (i == j)
                   for i in range(dimension) for j in range(dimension))

        for left in range(2):
            edge = (1 << left) | (1 << (4 + (left ^ shift)))
            plus = effects[2 * left]
            minus = effects[2 * left + 1]
            observable = [[plus[i][j] - minus[i][j] for j in range(dimension)]
                          for i in range(dimension)]
            numerator = sum(
                dot(row_a, [dot(line, row_c) for line in observable])
                for a, row_a in zip(labels, weighted_columns)
                for c, row_c in zip(labels, weighted_columns) if a ^ c == edge
            )
            main_visibility += Fraction(numerator, denominator**2 * effect_denominator * 2)

    # Two spectator branches of visibility sqrt((1-b)/128) each for each
    # prefix. Their combined visibility is sqrt((1-b)/8).
    spectator_squared = (1 - b) / 8
    spectator_lower = Fraction(14097, 100000)
    assert spectator_lower**2 <= spectator_squared
    total_lower = main_visibility + spectator_lower
    assert total_lower > Fraction(data["visibility_threshold"])
    print("all 16 terminal effects: exact positive pivots and completeness")
    print("all five main orbit budgets: exact feasibility")
    print(f"main visibility  {float(main_visibility):.10f}")
    print(f"total visibility > {float(total_lower):.10f}")
    print(f"worst-case joint TV < {float((1-total_lower)/2):.10f}")


if __name__ == "__main__":
    main()
