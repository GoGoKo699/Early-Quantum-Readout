"""Exact rational certificates for XOR readout converses at one and three levels.

The two-copy Walsh support consists of the empty subset and all pairs of eight
modes, with probabilities 4/32 and 1/32 respectively. A Kraus branch with a
single retained level can replace its amplitudes by absolute values in the
visibility upper bound. It then chooses an eligible endpoint on each of four
queries. A diagonal dual dominates every resulting weighted adjacency matrix.

For dimensions at most three, the cross-right-block pairs and their neighbors
form four two-query squares. Each square's two target matchings independently
split the four vertices into endpoints. The proof takes a convex combination
of the squared norm mismatch along the four edges and the error of identifying
the endpoint with two binary POVMs. The latter is upper-bounded by using two
projections, since the sum of successes is linear in each binary effect.
Jordan's two-projection lemma leaves one two-dimensional block and at most one
common (scalar) eigenspace. The second certificate bounds the smallest
eigenvalue of the resulting weighted Laplacian-plus-diagonal matrices by 0.09.
"""

from fractions import Fraction
from itertools import combinations, product


def verify_positive_definite(matrix):
    """Test positive definiteness by exact, unpivoted LDL elimination."""
    lower = [[Fraction(entry) for entry in row] for row in matrix]
    for i in range(len(lower)):
        pivot = lower[i][i]
        assert pivot > 0
        for j in range(i + 1, len(lower)):
            for k in range(j, len(lower)):
                lower[k][j] -= lower[k][i] * lower[j][i] / pivot


def xor_rank_one_bound():
    """Dominate the 16 endpoint maps with a single exact diagonal dual."""
    pairs = list(combinations(range(8), 2))
    parities = [0] + [(1 << left) | (1 << right) for left, right in pairs]
    indices = {parity: i for i, parity in enumerate(parities)}

    def dual_class(left, right):
        if right < 4:
            return 1 if left // 2 == right // 2 else 2
        if left >= 4:
            return 3 if left // 2 == right // 2 else 4
        return 5

    dual_by_class = [
        Fraction(numerator, 100000)
        for numerator in [94381, 109039, 32937, 54520, 94385, 75905]
    ]
    classes = [0] + [dual_class(left, right) for left, right in pairs]
    dual_diagonal = [dual_by_class[parity_class] for parity_class in classes]
    for endpoint_map in product(range(2), repeat=4):
        dual_minus_adjacency = [
            [diagonal if i == j else Fraction(0) for j in range(len(parities))]
            for i, diagonal in enumerate(dual_diagonal)
        ]
        for shift, left in enumerate(endpoint_map):
            right = 4 + (left ^ shift)
            edge = (1 << left) | (1 << right)
            for i, parity in enumerate(parities):
                partner = indices.get(parity ^ edge)
                if partner is not None:
                    dual_minus_adjacency[i][partner] -= Fraction(1, 4)
        verify_positive_definite(dual_minus_adjacency)
    bound = (sum(dual_diagonal) + 3 * dual_diagonal[0]) / 32
    assert bound == Fraction(242841, 320000) < Fraction(759, 1000)
    return bound


def verify_square_laplacian():
    """Certify the 0.09 local deficit uniformly for a rank-three receiver."""
    weight = Fraction(7, 20)
    margin = Fraction(9, 100)

    def verify_potential(potential):
        matrix = [
            [
                2 * weight + (1 - weight) * potential[i] - margin
                if i == j
                else -weight if (i - j) % 4 in (1, 3) else Fraction(0)
                for j in range(4)
            ]
            for i in range(4)
        ]
        verify_positive_definite(matrix)

    # Only three common eigenprofiles are possible in the commuting case.
    verify_potential([0, 0, 0, 1])
    # Tangent half-angle parameter makes both trigonometric bounds rational.
    # Cosine decreases and sine increases throughout this range.
    for i in range(400):
        left = Fraction(i, 400)
        right = Fraction(i + 1, 400)
        upper_cos = (1 - left * left) / (1 + left * left)
        upper_sin = 2 * right / (1 + right * right)
        verify_potential([0, 1 - upper_sin, 1 - upper_cos, 1 - upper_sin])
    return margin


def verify_rank_three_bound():
    """Check the global visibility bound after optimizing the early weight."""
    square_deficit = verify_square_laplacian()
    sqrt2_upper = Fraction(1414214, 1000000)
    sqrt3_upper = Fraction(1732051, 1000000)
    assert sqrt2_upper**2 > 2 and sqrt3_upper**2 > 3
    # The square dual is 2 times its rescaled squared norms. A deficit of
    # square_deficit yields a relative loss of half that number on these edges.
    active_coefficient = (
        1 + sqrt3_upper / 2 + (1 - square_deficit / 2) * sqrt2_upper
    ) / 4
    bound = Fraction(879, 1000)
    assert active_coefficient**2 + Fraction(1, 8) < bound**2
    return bound


if __name__ == "__main__":
    print(f"XOR one-level visibility ≤ {float(xor_rank_one_bound()):.9f}")
    print(f"XOR visibility at dimensions ≤3 < {float(verify_rank_three_bound()):.3f}")
