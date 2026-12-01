"""Exact finite checks for the Haar label-parity and noisy-memory formulas."""

from collections import defaultdict
from functools import cache
from itertools import combinations, permutations, product
from math import comb, factorial

import sympy as sp
from sympy.polys.matrices import DomainMatrix


@cache
def tensor_labels(dimension, slot_count):
    return tuple(product(range(dimension), repeat=slot_count))


@cache
def slot_permutation(dimension, order):
    """Represent a permutation of the tensor factors in the label basis."""
    labels = tensor_labels(dimension, len(order))
    rows = {label: position for position, label in enumerate(labels)}
    entries = {
        (rows[tuple(label[i] for i in order)], column): 1
        for column, label in enumerate(labels)
    }
    return sp.ImmutableSparseMatrix(len(labels), len(labels), entries)


@cache
def symmetrizer(dimension, slots):
    matrix = sp.SparseMatrix(dimension**4, dimension**4, {})
    for ordering in permutations(slots):
        order = list(range(4))
        for destination, source in zip(slots, ordering):
            order[destination] = source
        matrix += slot_permutation(dimension, tuple(order))
    return sp.ImmutableSparseMatrix(matrix / factorial(len(slots)))


def tensor(*matrices):
    return sp.kronecker_product(*matrices)


def moments(dimension):
    d = dimension
    two_copy_dimension = comb(d + 1, 2)
    three_copy_dimension = comb(d + 2, 3)
    same = (
        symmetrizer(d, (0, 2, 3)) + symmetrizer(d, (1, 2, 3))
    ) / (2 * d * three_copy_dimension)
    different = (
        symmetrizer(d, (0, 2)) * symmetrizer(d, (1, 3))
        + symmetrizer(d, (0, 3)) * symmetrizer(d, (1, 2))
    ) / (2 * two_copy_dimension**2)
    return same, different


def symmetric_pair_basis(dimension, *, normalized):
    """Use an unnormalized rational basis for exact commutant ranks."""
    d = dimension
    columns = []
    for a in range(d):
        columns.append({a * d + a: 1})
    for a, b in combinations(range(d), 2):
        coefficient = 1 / sp.sqrt(2) if normalized else 1
        columns.append({a * d + b: coefficient, b * d + a: coefficient})
    return sp.SparseMatrix(
        d**2,
        len(columns),
        {(row, col): value for col, entries in enumerate(columns) for row, value in entries.items()},
    )


def check_scalar_commutant(dimension, p22):
    basis = symmetric_pair_basis(dimension, normalized=False)
    width = basis.cols
    pair_basis = tensor(basis, basis)
    gram = pair_basis.T * pair_basis
    inverse_gram = sp.SparseMatrix(
        gram.rows, gram.cols, {(i, i): 1 / gram[i, i] for i in range(gram.rows)}
    )
    restricted = inverse_gram * pair_basis.T * p22 * pair_basis
    entries = defaultdict(int)
    for row, col, value in restricted.row_list():
        a, query_row = divmod(row, width)
        b, query_col = divmod(col, width)
        for c in range(width):
            # Coefficient of H[c, a] in (H ⊗ I) P.
            left_row = c * width + query_row
            entries[left_row * restricted.cols + col, c * width + a] += value
            # Coefficient of H[b, c] in -P (H ⊗ I).
            right_col = c * width + query_col
            entries[row * restricted.cols + right_col, b * width + c] -= value
    constraints = sp.SparseMatrix(width**4, width**2, entries)
    assert DomainMatrix.from_Matrix(constraints).rank() == width**2 - 1


def check_subspace_window(dimension, p22):
    """Verify the projector compression and window gain used before averaging."""
    d = dimension
    for width in range(2, d + 1):
        indices = {
            index for index, label in enumerate(tensor_labels(d, 4)) if max(label) < width
        }
        assert all((row in indices) == (col in indices) for row, col, _ in p22.row_list())
        ordered_indices = sorted(indices)
        local_p22 = p22.extract(ordered_indices, ordered_indices)
        expected_rank = width**2 * (width**2 - 1) // 12
        assert local_p22**2 == local_p22
        assert local_p22.trace() == expected_rank
        ratio = sp.Rational(comb(d + 1, 2), comb(width + 1, 2)) * local_p22.trace() / p22.trace()
        assert ratio == sp.Rational(width * (width - 1), d * (d - 1))


def replace_with_identity(matrix, dimension, slots):
    """Trace out the named slots and insert unnormalized identities there."""
    d = dimension
    slot_count = len(slots)
    register_count = 0
    while d**register_count < matrix.rows:
        register_count += 1
    assert d**register_count == matrix.rows == matrix.cols
    labels = tensor_labels(d, register_count)
    locations = {label: position for position, label in enumerate(labels)}
    entries = defaultdict(int)
    for row, column, value in matrix.row_list():
        left, right = labels[row], labels[column]
        if any(left[slot] != right[slot] for slot in slots):
            continue
        new_left, new_right = list(left), list(right)
        for replacement in tensor_labels(d, slot_count):
            for slot, digit in zip(slots, replacement):
                new_left[slot] = new_right[slot] = digit
            entries[locations[tuple(new_left)], locations[tuple(new_right)]] += value
    return sp.SparseMatrix(matrix.rows, matrix.cols, entries)


def check_general_noise(dimension, difference, query, p22):
    d = dimension
    d2 = comb(d + 1, 2)
    single_a = replace_with_identity(difference, d, (0,))
    single_b = replace_with_identity(difference, d, (1,))
    double = replace_with_identity(difference, d, (0, 1))
    assert replace_with_identity(difference, d, (2,)).is_zero_matrix
    assert replace_with_identity(difference, d, (3,)).is_zero_matrix

    scalar = sp.Rational(1, 4 * d * d2)
    symmetrizer_weight = sp.Rational(3 * (d - 2), 2 * d**2 * (d + 1) * (d + 2))
    double_scalar = sp.Rational(1, d2) - sp.Rational(1, d**2)
    bcd = symmetrizer(d, (1, 2, 3))
    acd = symmetrizer(d, (0, 2, 3))
    assert single_a * query == scalar * query + symmetrizer_weight * bcd
    assert single_b * query == scalar * query + symmetrizer_weight * acd
    assert double * query == double_scalar * query
    assert (bcd * p22).is_zero_matrix and (acd * p22).is_zero_matrix

    early = sp.symbols("r", real=True)
    eigenvalue = (
        -early**2 / (4 * d2**2)
        + 2 * scalar * early * (1 - early) / d
        + double_scalar * (1 - early)**2 / d**2
    )
    expected = -early**2 / (d**2 * (d + 1)**2) + (
        (1 - early) * (d - 1 + early) / (d**4 * (d + 1))
    )
    assert sp.expand(eigenvalue - expected) == 0
    threshold_polynomial = (d**2 + d + 1) * early**2 + (d + 1) * (d - 2) * early - (d**2 - 1)
    assert sp.expand(-d**4 * (d + 1)**2 * eigenvalue - threshold_polynomial) == 0
    root = next(solution for solution in sp.solve(threshold_polynomial, early) if solution > 0)
    assert 0 < root < 1
    return root


def check_swap_compression(full_dimension):
    """Check the support and partial trace used in the branchwise upper bound."""
    for width in range(1, full_dimension + 1):
        d = full_dimension
        retained = [a * d + b for a, b in product(range(width), range(d))]
        swap = slot_permutation(d, (1, 0)).extract(retained, retained)
        supported = {(a * d + b, b * d + a): 1 for a, b in product(range(width), repeat=2)}
        assert swap == sp.SparseMatrix(width * d, width * d, supported)
        ideal_swap = slot_permutation(width, (1, 0))
        projection = (sp.SparseMatrix.eye(width**2) + ideal_swap) / 2
        assert projection**2 == projection
        if width == 1:
            continue
        assert replace_with_identity(projection, width, (1,)) == (
            sp.Rational(width + 1, 2) * sp.SparseMatrix.eye(width**2)
        )


def check_clean(dimension):
    d = dimension
    eye = sp.SparseMatrix.eye(d**4)
    reference = symmetrizer(d, (0, 1))
    query = symmetrizer(d, (2, 3))
    swap_pairs = slot_permutation(d, (2, 3, 0, 1))
    both_symmetric = reference * query
    reference_antisymmetric = (eye - reference) * query
    d2, d3 = comb(d + 1, 2), comb(d + 2, 3)
    same, different = moments(d)
    difference = same - different
    assert same.trace() == different.trace() == 1
    assert difference * query == query * difference
    assert difference * reference == reference * difference
    assert (same * (eye - query)).is_zero_matrix

    p4 = symmetrizer(d, (0, 1, 2, 3))
    p31 = both_symmetric * (eye - swap_pairs) / 2
    p22 = both_symmetric - p4 - p31
    for projection in (p4, p31, p22):
        assert projection**2 == projection
        assert projection == projection.T
    for left, right in combinations((p4, p31, p22), 2):
        assert (left * right).is_zero_matrix
    assert p22.trace() == d**2 * (d**2 - 1) // 12
    eigenvalue_4 = sp.Rational(1, d * d3) - sp.Rational(1, d2**2)
    assert eigenvalue_4 > 0
    assert difference * both_symmetric == (
        eigenvalue_4 * p4 + p31 / (3 * d * d3) - p22 / (4 * d2**2)
    )
    positive_eigenvalue = sp.Rational(2, 3 * d * d3) - sp.Rational(1, 2 * d2**2)
    antisymmetric_difference = difference * reference_antisymmetric
    assert positive_eigenvalue > 0
    assert antisymmetric_difference**2 == positive_eigenvalue * antisymmetric_difference

    product_expectation_slack, overlap_slack = sp.symbols(
        "marginal_slack overlap_slack", nonnegative=True
    )
    overlap = 1 - overlap_slack
    marginal_overlap = overlap / d + product_expectation_slack
    expectation = (1 + 2 * marginal_overlap) / (3 * d * d3) - (
        1 + overlap + 2 * marginal_overlap
    ) / (4 * d2**2)
    coefficients = sp.Poly(expectation, product_expectation_slack, overlap_slack).coeffs()
    assert all(coefficient >= 0 for coefficient in coefficients)

    swap_success = (1 - (difference * (eye - query)).trace()) / 2
    global_success = swap_success + p22.trace() / (8 * d2**2)
    assert swap_success == sp.Rational(3, 4) - sp.Rational(1, 4 * d)
    assert global_success - swap_success == sp.Rational(d - 1, 24 * (d + 1))
    check_scalar_commutant(d, p22)
    check_subspace_window(d, p22)
    check_swap_compression(d2)
    threshold = check_general_noise(d, difference, query, p22)
    print(
        f"d={d}: SWAP={swap_success}, unrestricted={global_success}, "
        f"(2,2) rank={p22.trace()}, commutant dimension=1, coordinate windows verified"
    )
    print(f"d={d}: unrestricted noisy threshold r={threshold}")


def check_depolarizing_expansion(difference, early_square, late_square):
    """Scale the Pauli strings directly, independent of the sector formulas."""
    pauli = (sp.eye(2), sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1))
    noisy = sp.zeros(16)
    for indices in product(range(4), repeat=4):
        string = tensor(*(pauli[j] for j in indices))
        coefficient = (difference * string).trace() / 16
        if coefficient == 0:
            continue
        early_weight = sum(j != 0 for j in indices[:2])
        late_weight = sum(j != 0 for j in indices[2:])
        assert early_weight in (0, 2)
        assert late_weight == 2
        noisy += coefficient * early_square ** (early_weight // 2) * late_square * string

    swap = sp.Matrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])
    query_symmetric = (sp.eye(4) + swap) / 2
    noise_without_early_signal = tensor(sp.eye(4) / 4, query_symmetric / 3 - sp.eye(4) / 4)
    expected = late_square * (early_square * difference + (1 - early_square) * noise_without_early_signal)
    assert (noisy - expected).applyfunc(sp.expand) == sp.zeros(16)
    return noisy


def check_qubit():
    first, second, symmetric_pair = symmetric_pair_basis(2, normalized=True).columnspace()
    cartesian = sp.Matrix.hstack(
        (first - second) / sp.sqrt(2),
        sp.I * (first + second) / sp.sqrt(2),
        symmetric_pair,
    )
    basis = tensor(cartesian, cartesian)
    assert cartesian.H * cartesian == sp.eye(3)
    same, different = moments(2)
    difference = same - different
    early_square, late_square = sp.symbols("r_squared q_squared", real=True)
    noisy = check_depolarizing_expansion(difference, early_square, late_square)
    restricted = (basis.H * noisy * basis).applyfunc(sp.simplify)
    maximally_entangled = sp.Matrix([int(i == j) for i, j in product(range(3), repeat=2)]) / sp.sqrt(3)
    p22 = maximally_entangled * maximally_entangled.H
    swap_pairs = sp.SparseMatrix(9, 9, {(3 * j + i, 3 * i + j): 1 for i, j in product(range(3), repeat=2)})
    expected = late_square * (
        (1 - early_square) * sp.eye(9) / 48
        + early_square * (2 * sp.eye(9) - swap_pairs - 3 * p22) / 72
    )
    assert (restricted - expected).applyfunc(sp.expand) == sp.zeros(9)
    qutrit_eigenvalue = late_square * (3 - 7 * early_square) / 144
    assert (restricted * maximally_entangled - qutrit_eigenvalue * maximally_entangled).applyfunc(
        sp.simplify
    ) == sp.zeros(9, 1)
    qutrit_spectrum = {sp.factor(value): count for value, count in restricted.eigenvals().items()}
    expected_spectrum = (
        (qutrit_eigenvalue, 1),
        (late_square * (3 - early_square) / 144, 5),
        (late_square * (early_square + 1) / 48, 3),
    )
    assert qutrit_spectrum == {sp.factor(value): count for value, count in expected_spectrum}

    kraus_norm = sp.zeros(3)
    qubit_trace = 0
    for window in combinations(range(3), 2):
        keep = sp.eye(3)[:, list(window)]
        kraus = keep.T / sp.sqrt(2)
        kraus_norm += kraus.H * kraus
        lift = tensor(kraus.H, sp.eye(3))
        compressed = (lift.H * restricted * lift).applyfunc(sp.simplify)
        vector = sum(
            (tensor(sp.eye(2)[:, index], keep[:, index]) for index in range(2)),
            sp.zeros(6, 1),
        ) / sp.sqrt(2)
        qubit_eigenvalue = late_square * (3 - 5 * early_square) / 288
        assert (compressed * vector - qubit_eigenvalue * vector).applyfunc(sp.simplify) == sp.zeros(6, 1)
        eigenspectrum = {sp.factor(value): count for value, count in compressed.eigenvals().items()}
        expected_spectrum = (
            (qubit_eigenvalue, 1),
            (late_square * (3 - early_square) / 288, 2),
            (late_square * (3 + early_square) / 288, 2),
            (late_square * (early_square + 1) / 96, 1),
        )
        assert eigenspectrum == {sp.factor(value): count for value, count in expected_spectrum}
        qubit_trace += (compressed * vector * vector.H).trace()
    assert kraus_norm == sp.eye(3)

    swap_success = (1 - (noisy * (sp.eye(16) - symmetrizer(2, (2, 3)))).trace()) / 2
    assert sp.simplify(swap_success - (late_square + 4) / 8) == 0
    assert sp.simplify(-qubit_trace / 2 - late_square * (5 * early_square - 3) / 192) == 0
    assert sp.simplify(-qutrit_eigenvalue / 2 - late_square * (7 * early_square - 3) / 288) == 0
    assert sp.solve(qubit_eigenvalue.subs(late_square, 1), early_square) == [sp.Rational(3, 5)]
    assert sp.solve(qutrit_eigenvalue.subs(late_square, 1), early_square) == [sp.Rational(3, 7)]

    clean_point = {early_square: 1, late_square: 1}
    clean_swap = swap_success.subs(clean_point)
    clean_qubit = (swap_success - qubit_trace / 2).subs(clean_point)
    clean_qutrit = (swap_success - qutrit_eigenvalue / 2).subs(clean_point)
    assert (clean_swap, clean_qubit, clean_qutrit) == (
        sp.Rational(5, 8), sp.Rational(61, 96), sp.Rational(23, 36)
    )
    print(
        f"Qubit noise: all three branches verified, clean successes "
        f"{clean_swap}, {clean_qubit}, {clean_qutrit}; squared-shrinkage thresholds 3/5 and 3/7"
    )


if __name__ == "__main__":
    for dimension in (2, 3, 4):
        check_clean(dimension)
    check_qubit()
