#!/usr/bin/env python3
"""Exhaust finite affine-plane lists to check the triple-uniform stability proof.

Requires Python 3.10+ and NumPy. Run python check_stability.py.
"""

from itertools import permutations
from math import pi, sqrt

import numpy as np


def ordered_planes():
    """Images of (0,1,2,3) in binary four-space and in the field plane F4^2."""
    binary = [(a, b, c, a ^ b ^ c) for a, b, c in permutations(range(16), 3)]
    # Multiplication by omega in F4 = F2[omega]/(omega^2 + omega + 1).
    omega = (0, 2, 3, 1)
    field = []
    for origin in range(16):
        for direction in range(1, 16):
            other = 4 * omega[direction // 4] + omega[direction % 4]
            field.append((origin, origin ^ direction, origin ^ other, origin ^ direction ^ other))
    return np.array(binary), np.array(field)


def complex_qubit_vectors():
    """A fixed noncommuting frame, with site-dependent phases and amplitudes."""
    j = np.arange(16)
    angle = 0.13 + 0.70 * ((7 * j + 2) % 17) / 16
    phase = 2 * pi * ((j * j + 3 * j + 1) % 19) / 19
    return np.column_stack((np.cos(angle), np.exp(1j * phase) * np.sin(angle)))


def spectrum_fraction(x):
    """Evaluate the matrix function f(X) = X(I+X)^(-1)."""
    return np.linalg.solve(np.eye(x.shape[-1]) + x, x)


def mean_gram_deficit(vectors, rows):
    columns = vectors[rows].swapaxes(1, 2)
    singular_values = np.linalg.svd(columns, compute_uv=False)
    return float(np.mean(rows.shape[1] - singular_values.sum(axis=1)))


def check_moments_and_increments(rows, vectors, triple_uniform):
    sites, dimension = vectors.shape
    count, length = rows.shape
    projectors = vectors[:, :, None] * vectors[:, None, :].conj()
    rho = projectors.mean(axis=0)
    tol = 1e-11
    c0 = (sqrt(2) - 1) / (6 * pi)
    max_first_error = max_second_error = 0.
    min_schur_margin = min_increment_margin = np.inf
    previous_norm = np.ones(count)
    for k in range(1, length):
        x = projectors[rows[:, :k]].sum(axis=1)
        x_plus_square = x + x @ x
        fraction = spectrum_fraction(x)
        c = vectors[rows[:, k]]
        overlap = np.einsum("bi,bij,bj->b", c.conj(), fraction, c).real
        columns = vectors[rows[:, :k + 1]].swapaxes(1, 2)
        singular = np.linalg.svd(columns, compute_uv=False)
        current_norm = singular.sum(axis=1)
        increment_deficit = 1 + previous_norm - current_norm
        min_increment_margin = min(min_increment_margin, (increment_deficit - c0 * overlap).min())
        previous_norm = current_norm

        for j in range(sites):
            selected = rows[:, k] == j
            assert selected.sum() == count // sites
            r = (sites * rho - projectors[j]) / (sites - 1)
            pair_product = ((sites - 1) * (r @ r) - r) / (sites - 2)
            second_prediction = 2 * k * r + k * (k - 1) * pair_product
            first_error = np.linalg.norm(x[selected].mean(axis=0) - k * r, ord=2)
            second_error = np.linalg.norm(x_plus_square[selected].mean(axis=0) - second_prediction, ord=2)
            max_first_error = max(max_first_error, first_error)
            max_second_error = max(max_second_error, second_error)
            schur = fraction[selected].mean(axis=0) - spectrum_fraction(k * r) / 2
            min_schur_margin = min(min_schur_margin, np.linalg.eigvalsh(schur).min())

        if triple_uniform:
            floor = k / (2 * (dimension + k)) - k / (2 * (sites - 1))
            assert overlap.mean() >= floor - tol

    assert max_first_error < tol and min_increment_margin >= -tol
    if triple_uniform:
        assert max_second_error < tol and min_schur_margin >= -tol
        assert dimension <= sites / 8 and length <= 2 * dimension
        deficit = (length - previous_norm).mean()
        lower = c0 * length * (length - 1) / (21 * dimension)
        assert deficit >= lower - tol

        # The square-root (pretty-good) decoder has p_i = (sqrt(G)_ii)^2.
        # Check the trace-norm upper bound on its mean correct-list count.
        columns = vectors[rows].swapaxes(1, 2)
        _, singular, vh = np.linalg.svd(columns, full_matrices=False)
        diag_root = (np.abs(vh) ** 2 * singular[:, :, None]).sum(axis=1)
        correct = (diag_root ** 2).sum(axis=1)
        assert np.min(previous_norm - correct) >= -tol
        print(f"Binary qubit frame: mean L-tr(sqrt(G)) {deficit:.8f}, "
              f"proved lower bound {lower:.8f}; mean correct-list count "
              f"{correct.mean():.8f} <= mean tr(sqrt(G)) {previous_norm.mean():.8f}.")
    else:
        # The conditional second-moment identity needs more than pair uniformity.
        assert max_second_error > 1e-3
    family = "Binary" if triple_uniform else "Field"
    print(f"{family}, {count} ordered lists: max conditional moment errors "
          f"{max_first_error:.2e} (first), {max_second_error:.2e} (second); "
          f"min increment margin {min_increment_margin:.2e}, "
          f"min conditional Schur margin {min_schur_margin:.2e}.")


def main():
    binary, field = ordered_planes()
    assert binary.shape == (3360, 4) and field.shape == (240, 4)
    vectors = complex_qubit_vectors()
    assert np.allclose(np.linalg.norm(vectors, axis=1), 1)
    check_moments_and_increments(binary, vectors, True)
    check_moments_and_increments(field, vectors, False)

    # A fixed linear projection F4^2 -> F4 encodes each site by a bin basis vector.
    bin_vectors = np.eye(4)[np.arange(16) // 4]
    field_deficit = mean_gram_deficit(bin_vectors, field)
    binary_deficit = mean_gram_deficit(bin_vectors, binary)
    assert abs(field_deficit - 2 / 5) < 1e-12
    assert abs(binary_deficit - (74 - 36 * sqrt(2)) / 35) < 1e-12
    print(f"Four-bin frame: field mean deficit {field_deficit:.8f}, "
          f"binary mean deficit {binary_deficit:.8f}.")


if __name__ == "__main__":
    main()
