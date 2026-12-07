"""Certify the one-level two-copy field-affine visibility bound V <= 0.7226.

The signed Fourier coefficients use 29 parity labels (the empty set and
all two-element subsets of eight modes). The upper-bound certificate is
a diagonal matrix Gamma. It must dominate the average signed matrix for
every rule selecting one of the two eligible endpoints after the query.
A uniform F4-affine query gives each ordered pair of distinct right
partners once. The certificate checks these endpoint rules by exact
integer Bareiss elimination, with no floating-point arithmetic.
"""

from itertools import combinations, permutations, product


LEFT = range(4)
RIGHT = range(4, 8)
ELIGIBLE = (0, 1)
LABELS = [frozenset()] + [frozenset(pair) for pair in combinations(range(8), 2)]
LABEL_INDEX = {label: index for index, label in enumerate(LABELS)}
AMPLITUDE_WEIGHTS = [2] + [1] * 28


def diagonal_category(label):
    """Use categories invariant under all required left and right relabelings."""
    if not label:
        return 0
    if label <= set(LEFT):
        i, j = sorted(label)
        return 1 if i // 2 == j // 2 else 2
    return 3 if label <= set(RIGHT) else 4


def canonical_selectors():
    """Reduce endpoint rules by right permutations and a left endpoint swap."""
    partner_lists = tuple(permutations(RIGHT, 2))
    selectors = set()
    for selected_endpoints in product(ELIGIBLE, repeat=len(partner_lists)):
        counts = [[0, 0] for _ in RIGHT]
        for partners, endpoint in zip(partner_lists, selected_endpoints):
            counts[partners[endpoint] - RIGHT.start][endpoint] += 1
        ordered = tuple(sorted(map(tuple, counts)))
        exchanged = tuple(sorted((right, left) for left, right in counts))
        selectors.add(min(ordered, exchanged))
    return selectors


def scaled_certificate(counts, diagonal):
    """Return 240000 times Gamma minus the average signed matrix."""
    matrix = [
        [24 * entry if i == j else 0 for j in range(len(LABELS))]
        for i, entry in enumerate(diagonal)
    ]
    for partner, multiplicities in zip(RIGHT, counts):
        for left, frequency in zip(ELIGIBLE, multiplicities):
            edge = frozenset((left, partner))
            for i, label in enumerate(LABELS):
                j = LABEL_INDEX.get(label ^ edge)
                if j is not None:
                    matrix[i][j] -= (
                        625 * frequency * AMPLITUDE_WEIGHTS[i] * AMPLITUDE_WEIGHTS[j]
                    )
    return matrix


def assert_positive_definite(matrix):
    """Check Sylvester's criterion using exact fraction-free elimination."""
    previous = 1
    for i in range(len(matrix)):
        pivot = matrix[i][i]
        assert pivot > 0
        for j in range(i + 1, len(matrix)):
            for k in range(i + 1, len(matrix)):
                numerator = pivot * matrix[j][k] - matrix[j][i] * matrix[i][k]
                quotient, remainder = divmod(numerator, previous)
                assert remainder == 0
                matrix[j][k] = quotient
        previous = pivot


def xor_rank_one_lower_bound():
    """Verify the XOR comparison row and its selected-query visibility."""
    numerators = (
        250, 176, 125, 125, 229, 52, 229, 52, 125, 125, 229, 52, 229, 52,
        0, 85, 0, 85, 0, 85, 0, 85, 0, 125, 246, 28, 28, 0, 125,
    )
    weights = dict(zip(LABELS, numerators))
    orbits = {
        "empty": (62500, [frozenset()]),
        "selected_left_pair": (31250, [frozenset(ELIGIBLE)]),
        "cross_left_pairs": (62500, [frozenset((a, b)) for a in ELIGIBLE for b in (2, 3)]),
        "within_prefix_right_pairs": (31250, [frozenset((4, 5)), frozenset((6, 7))]),
        "cross_prefix_right_pairs": (62500, [frozenset((a, b)) for a in (4, 5) for b in (6, 7)]),
        "mixed_pairs": (250000, [frozenset((a, b)) for a in LEFT for b in RIGHT]),
    }
    for quota, labels in orbits.values():
        assert sum(weights[label] ** 2 for label in labels) <= quota
    twice_visibility = 0
    for shift in range(4):
        left = shift % 2
        edge = frozenset((left, 4 + (left ^ shift)))
        twice_visibility += sum(
            weight * weights.get(label ^ edge, 0)
            for label, weight in weights.items()
        )
    assert twice_visibility == 2 * 732376
    return twice_visibility // 2


def main():
    diagonal_numerators = (1114, 232, 109, 266, 226)
    diagonal = [diagonal_numerators[diagonal_category(label)] for label in LABELS]
    selectors = canonical_selectors()
    assert len(LABELS) == 29 and len(selectors) == 88
    for counts in selectors:
        assert_positive_definite(scaled_certificate(counts, diagonal))
    assert sum(diagonal) == 7226
    print("88 selector orbits verified. Affine rank-one visibility <= 7226 / 10000.")
    numerator = xor_rank_one_lower_bound()
    assert numerator > 100 * sum(diagonal)
    print(f"XOR rank-one receiver verified. Visibility >= {numerator} / 1000000.")


if __name__ == "__main__":
    main()
