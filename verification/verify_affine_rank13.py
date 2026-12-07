#!/usr/bin/env python3
"""Verify the two-copy field-affine receiver with integer and rational arithmetic.

The 16 main columns and terminal effects are explicit data. The other two
branches are the analytic six-mode spectator receivers. Left translations, right affine
permutations and private-sign masks give the covariant physical receiver.
"""

from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path
import json


CERTIFICATE = Path(__file__).with_name("affine_rank13_receiver.json")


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
    b = Fraction(data["spectator_b"])

    assert dimension == 13
    assert labels == [0] + [2**a + 2**c for a, c in combinations(range(8), 2)
                            if a not in (2, 3) and c not in (2, 3)]
    assert len(weighted_columns) == len(labels)
    assert all(len(row) == dimension for row in weighted_columns)
    weights = {label: Fraction(dot(row, row), denominator**2)
               for label, row in zip(labels, weighted_columns)}
    # Half the orbit size times the squared original sign-state amplitude.
    quotas = [(Fraction(1, 16), [0]), (Fraction(1, 32), [3]),
              (Fraction(3, 32), [label for label in labels if label and not label & 3]),
              (b/4, [label for label in labels if label & 3 and label & 240])]
    for quota, orbit in quotas:
        assert sum(weights[label] for label in orbit) <= Fraction(quota)

    effects_by_query = data["affine_effect_numerators"]
    partner_lists = [tuple(partners) for partners in data["partner_lists"]]
    assert set(partner_lists) == set(permutations(range(4), 2))
    assert len(effects_by_query) == len(partner_lists) == 12
    main_visibility = Fraction(0)
    for partners, effects in zip(partner_lists, effects_by_query):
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
            edge = (1 << left) | (1 << (4 + partners[left]))
            plus = effects[2 * left]
            minus = effects[2 * left + 1]
            observable = [[plus[i][j] - minus[i][j] for j in range(dimension)]
                          for i in range(dimension)]
            numerator = sum(
                dot(row_a, [dot(line, row_c) for line in observable])
                for a, row_a in zip(labels, weighted_columns)
                for c, row_c in zip(labels, weighted_columns) if a ^ c == edge
            )
            main_visibility += Fraction(numerator, denominator**2 * effect_denominator * 6)

    # Two spectator branches of visibility sqrt((1-b)/128) each for each
    # prefix. Their combined visibility is sqrt((1-b)/8).
    spectator_squared = (1 - b) / 8
    spectator_lower = Fraction(141421, 1000000)
    assert spectator_lower**2 <= spectator_squared
    total_lower = main_visibility + spectator_lower
    assert total_lower > Fraction(data["visibility_threshold"])
    print("all 48 terminal effects: exact positive pivots and completeness")
    print("all four main orbit budgets: exact feasibility")
    print(f"main visibility  {float(main_visibility):.10f}")
    print(f"total visibility > {float(total_lower):.10f}")
    print(f"worst-case joint TV < {float((1-total_lower)/2):.10f}")


if __name__ == "__main__":
    main()
