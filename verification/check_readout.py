#!/usr/bin/env python3
"""Finite checks for reading one supplied bipartite phase state.

N is the number of sites per bank. All h high bits of the left endpoint
are emitted before the XOR shift s arrives. A late answer consists of the
remaining endpoint bits and a sign. Score one point for its correct parity.
Requires Python 3.10+ and NumPy. Run `python check_readout.py`.
"""

from itertools import combinations, permutations, product
from math import sqrt

import numpy as np


def walsh_sign(row, column):
    return 1 - 2 * ((row & column).bit_count() % 2)


def scalar_product(x, y):
    return float(np.vdot(x, y).real)


def translations(n):
    return [tuple(i ^ shift for i in range(n)) for shift in range(n)]


def field_multiply(a, b, n):
    """Multiply two elements of F4 or F8 in a polynomial basis."""
    modulus = {4: 0b111, 8: 0b1011}[n]
    value = 0
    for _ in range(n.bit_length() - 1):
        if b & 1:
            value ^= a
        a <<= 1
        if a & n:
            a ^= modulus
        b >>= 1
    return value


def field_affine(n):
    """Affine permutations on F4 or F8 in a polynomial basis."""
    return [tuple(field_multiply(a, x, n) ^ b for x in range(n))
            for a in range(1, n) for b in range(n)]


def payoff_matrices(n, questions):
    """Uniform prompt signs and question, averaged before the optimization."""
    identity = np.eye(2 * n)
    score = np.empty((len(questions), n, 2, 2 * n, 2 * n))
    for s, i, sign_index in product(range(len(questions)), range(n), range(2)):
        right = n + questions[s][i]
        matrix = identity.copy()
        matrix[i, right] = matrix[right, i] = 1 - 2 * sign_index
        score[s, i, sign_index] = matrix / (4 * n * len(questions))
    return score


def project_causal(matrices, blocks):
    """Orthogonal projection on all shift-independent marginal constraints."""
    questions, n, _, dimension, _ = matrices.shape
    grouped = matrices.reshape(questions, blocks, n // blocks, 2, dimension, dimension)
    marginal = grouped.sum(axis=(2, 3))
    common = marginal.mean(axis=0)
    common += (np.eye(dimension) - common.sum(axis=0)) / blocks
    corrections = (common - marginal) / (2 * n // blocks)
    return (grouped + corrections[:, :, None, None]).reshape(matrices.shape)


def project_positive(matrices):
    eigenvalues, eigenvectors = np.linalg.eigh(matrices)
    eigenvalues = np.maximum(eigenvalues, 0.0)
    return (eigenvectors * eigenvalues[..., None, :]) @ eigenvectors.swapaxes(-1, -2)


def solve_unrestricted(n, blocks, questions=None, tolerance=2e-10, max_iterations=20000):
    """ADMM over full PSD terminal effects; no input-specific instrument ansatz.

    Real symmetric effects suffice: averaging a Hermitian feasible point with
    its conjugate preserves the objective and constraints. Any feasible set
    of terminal POVMs is physically realizable by measuring its common early
    POVM and refining the chosen outcome after the shift is known. This SDP
    imposes no dimension cap on memory or classical records after the split.
    """
    if questions is None:
        questions = translations(n)
    score = payoff_matrices(n, questions)
    identity = np.eye(2 * n)
    interior = np.broadcast_to(identity / (2 * n), score.shape).copy()
    affine = interior.copy()
    dual = np.zeros_like(affine)
    penalty = 1 / (2 * n * len(questions))
    for iteration in range(1, max_iterations + 1):
        positive = project_positive(affine - dual + score / penalty)
        previous = affine
        affine = project_causal(positive + dual, blocks)
        dual += positive - affine
        primal_residual = float(np.linalg.norm(positive - affine))
        dual_residual = float(penalty * np.linalg.norm(affine - previous))
        if max(primal_residual, dual_residual) < tolerance:
            break
    else:
        raise AssertionError('ADMM did not reach tolerance')

    # Correct small PSD errors to produce feasible primal/dual objectives.
    # The dual belongs to the normal space of the affine set; remove drift.
    normal = penalty * dual
    normal -= project_causal(interior + normal, blocks) - interior
    shift = max(0., -float(np.linalg.eigvalsh(normal - score).min())) + 1e-12
    upper = scalar_product(normal + shift * identity, interior)
    defect = max(0., -float(np.linalg.eigvalsh(affine).min())) + 1e-12
    feasible = (affine + defect * identity) / (1 + 2 * n * defect)
    lower = scalar_product(feasible, score)
    marginal_error = float(np.max(np.abs(project_causal(feasible, blocks) - feasible)))
    return iteration, lower, upper, primal_residual, dual_residual, marginal_error


def compressed_instrument(n, blocks):
    """Kraus arrays for early output v, auxiliary classical Walsh index z."""
    low = n // blocks
    operators = np.zeros((blocks, blocks, 2 * low, 2 * n))
    for v, z in product(range(blocks), repeat=2):
        matrix = operators[v, z]
        for i in range(n):
            high, tail = divmod(i, low)
            if high == v:
                matrix[tail, i] = 1 / sqrt(blocks)
            matrix[low + tail, n + i] = walsh_sign(z, high) / blocks
    return operators


def verify_instrument(n, blocks):
    """Exhaust all input signs and shifts; compare every endpoint/sign mass."""
    low = n // blocks
    operators = compressed_instrument(n, blocks)
    kraus_sum = np.einsum('vzki,vzkj->ij', operators, operators)
    kraus_error = float(np.max(np.abs(kraus_sum - np.eye(2 * n))))
    signs = np.array(list(product((1, -1), repeat=2 * n)))
    states = signs / sqrt(2 * n)
    collapsed = np.einsum('vzdi,xi->vzxd', operators, states)
    joint_error = 0.
    classical_error = 0.
    for s in range(n):
        shift_high, shift_low = divmod(s, low)
        parity = signs[:, :n] * signs[:, n + (np.arange(n) ^ s)]
        masses = np.zeros((len(signs), n, 2))
        for v, z, t, out in product(range(blocks), range(blocks), range(low), range(2)):
            sign = 1 - 2 * out
            correction = walsh_sign(z, v ^ shift_high)
            left = collapsed[v, z, :, t]
            right = collapsed[v, z, :, low + (t ^ shift_low)]
            amp = (left + sign * correction * right) / sqrt(2)
            masses[:, v * low + t, out] += amp**2
        ideal = (1 + parity[:, :, None] * np.array([1, -1]) / sqrt(blocks)) / (2 * n)
        joint_error = max(joint_error, float(np.max(np.abs(masses - ideal))))
        if low == 1:
            # Measure bank +/- before s; later only relabel its classical output.
            alternative = np.zeros_like(masses)
            for v, z, raw in product(range(blocks), range(blocks), range(2)):
                left, right = collapsed[v, z].T
                p = (left + (1 - 2 * raw) * right)**2 / 2
                out = raw ^ int(walsh_sign(z, v ^ shift_high) < 0)
                alternative[:, v, out] += p
            classical_error = max(classical_error, float(np.max(np.abs(masses - alternative))))
    return kraus_error, joint_error, classical_error


def verify_general_filter(n, blocks, questions):
    """Test the row projector on the left and attenuation on the entire right.

    Pair in the question's basis after reading. For outcomes outside the
    announced block, emit an independent uniform permitted endpoint and sign.
    """
    low = n // blocks
    signs = np.array(list(product((1, -1), repeat=2 * n)))
    left, right = np.split(signs / sqrt(2 * n), 2, axis=1)
    index = np.arange(n)
    answer_signs = np.array([1, -1])
    maximum = 0.
    for question in questions:
        right_paired = right[:, question]
        masses = np.zeros((len(signs), n, 2))
        for v in range(blocks):
            keep = index // low == v
            projected_left = left * keep
            amplitudes = (projected_left[:, :, None]
                          + right_paired[:, :, None] * answer_signs / sqrt(blocks)) / sqrt(2)
            original = amplitudes**2
            missing = original[:, ~keep, :].sum(axis=(1, 2))
            masses[:, keep, :] = original[:, keep, :] + missing[:, None, None] / (2 * low)
        parity = signs[:, :n] * signs[:, n + np.array(question)]
        ideal = (1 + parity[:, :, None] * answer_signs / sqrt(blocks)) / (2 * n)
        maximum = max(maximum, float(np.max(np.abs(masses - ideal))))
    return maximum


def row_graph_clique(n, blocks, v, questions):
    """Right sites are adjacent iff they share the image of early block v."""
    low = n // blocks
    sites = range(v * low, (v + 1) * low)
    edges = set()
    for question in questions:
        edges.update(combinations(sorted(question[i] for i in sites), 2))
    for size in range(n, 0, -1):
        for clique in combinations(range(n), size):
            if all(pair in edges for pair in combinations(clique, 2)):
                return size
    raise AssertionError('a graph on at least one site must have a clique')


def verify_four_site_flats():
    """Compare the orbit of a 4-site row for AGL(2,4) and AGL(4,2)."""
    sites = range(16)
    # Any nonzero direction is an image of a fixed F4-line direction.
    # Encode (x,y) in F4² as the binary integer 4*x+y.
    directions = []
    for dx, dy in product(range(4), repeat=2):
        if dx or dy:
            directions.append([4 * field_multiply(a, dx, 4) + field_multiply(a, dy, 4)
                               for a in range(4)])
    lines = {frozenset(origin ^ delta for delta in direction)
             for direction in directions for origin in sites}
    # Distinct nonzero binary directions are linearly independent over F2.
    planes = {frozenset((o, o ^ u, o ^ v, o ^ u ^ v))
              for o in sites for u, v in combinations(range(1, 16), 2)}
    assert len(lines) == 20 and len(planes) == 140 and lines < planes

    def incidence(sets, size):
        return [sum(all(x in flat for x in subset) for flat in sets)
                for subset in combinations(sites, size)]

    pair_lines, pair_planes = incidence(lines, 2), incidence(planes, 2)
    triple_lines, triple_planes = incidence(lines, 3), incidence(planes, 3)
    assert set(pair_lines) == {1} and set(pair_planes) == {7}
    assert triple_lines.count(1) == 80 and triple_lines.count(0) == 480
    assert set(triple_planes) == {1}

    hashes = [[field_multiply(a, point // 4, 4) ^ field_multiply(b, point % 4, 4)
               for point in sites] for a, b in product(range(4), repeat=2) if a or b]
    def injective_count(flat):
        return sum(len({values[point] for point in flat}) == 4 for values in hashes)

    assert len(hashes) == 15
    assert {injective_count(line) for line in lines} == {12}
    assert {injective_count(plane) for plane in planes - lines} == {6}
    print('N=16, L=4: 20 F4 lines, 140 binary 2-flats; each pair occurs in '
          '1/20 or 7/140. All 560 triples occur in one binary flat; '
          '80 are on an F4 line. Of the 15 nonzero F4-linear hashes, '
          '12/15 are injective on each line and 6/15 on each remaining flat.')


def main():
    print('N h  D  steps    feasible lower    feasible upper    analytical     '
          'primal res   dual res     affine error  Kraus error  Born error   D=1 error')
    for n in (2, 4):
        for h in range(n.bit_length()):
            blocks = 1 << h
            dimension = 2 * n // blocks if blocks < n else 1
            target = (1 + 1 / sqrt(blocks)) / 2
            steps, lower, upper, primal, dual, marginal = solve_unrestricted(n, blocks)
            kraus, joint, classical = verify_instrument(n, blocks)
            assert lower <= target + 2e-10 and upper >= target - 2e-10
            assert upper - lower < 5e-8
            assert max(kraus, joint, classical, marginal) < 1e-10
            last = f'{classical:.2e}' if n == blocks else '  --'
            print(f'{n} {h} {dimension:2d} {steps:6d}    {lower:.11f}     {upper:.11f}    '
                  f'{target:.11f}    {primal:.2e}   {dual:.2e}   {marginal:.2e}   '
                  f'{kraus:.2e}   {joint:.2e}    {last}')

    n = 4
    all_questions = list(permutations(range(n)))
    field_questions = field_affine(n)
    assert len(set(field_questions)) == 12 and set(field_questions) <= set(all_questions)
    for h in range(3):
        error = verify_general_filter(n, 1 << h, all_questions)
        assert error < 1e-12
        print(f'S4 filter h={h}: 24 permutations, 256 sign prompts; max joint error {error:.2e}')
    steps, lower, upper, primal, dual, marginal = solve_unrestricted(n, 2, field_questions)
    target = (1 + 1 / sqrt(2)) / 2
    assert lower <= target + 2e-10 and upper >= target - 2e-10 and upper - lower < 5e-8
    print(f'F4 affine SDP h=1: {steps} steps, [{lower:.11f}, {upper:.11f}], '
          f'residuals {primal:.2e}, {dual:.2e}, affine defect {marginal:.2e}')
    for n in (4, 8):
        for family, questions in [('XOR', translations(n)), ('affine', field_affine(n))]:
            for h in range(n.bit_length()):
                blocks = 1 << h
                low = n // blocks
                sizes = {row_graph_clique(n, blocks, v, questions) for v in range(blocks)}
                expected = low if family == 'XOR' or low == 1 else n
                assert sizes == {expected}
                print(f'{family:6s} N={n}, h={h}: every right-row graph has clique number {expected}')
    verify_four_site_flats()


if __name__ == '__main__':
    main()
