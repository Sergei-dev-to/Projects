"""Exact center versus complementary record recovery: a two-qubit control."""

import numpy as np
from scipy.linalg import null_space

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1., -1.]).astype(complex)
PAULIS = (I, X, Y, Z)


def encoding(overlap):
    """V|0>=|00>, V|1>=|1>(c|0>+sqrt(1-c^2)|1>)."""
    if not np.isfinite(overlap) or not 0 <= overlap <= 1:
        raise ValueError("overlap must lie in [0,1]")
    v = np.zeros((4, 2), dtype=complex)
    v[0, 0] = 1
    v[2:, 1] = [overlap, np.sqrt(1-overlap**2)]
    return v


def encoding_unitary(overlap):
    v = encoding(overlap)
    c, s = v[2, 1], v[3, 1]
    u = np.zeros((4, 4), dtype=complex)
    u[:2, :2] = I
    u[2:, 2:] = [[c, -s], [s, c]]
    return u


def recoverable_algebra(v, fragment):
    """Hermitian basis for the maximal exact erasure-correctable algebra.

    Compute the commutant of all compressed operators on the complement.
    No complementary-recovery assumption is made.
    """
    if np.shape(v) != (4, 2) or fragment not in ('A', 'B'):
        raise ValueError("require a two-qubit encoding and fragment A or B")
    if not np.allclose(v.conj().T @ v, I):
        raise ValueError("encoding must be an isometry")
    constraints = []
    for p in PAULIS:
        physical = np.kron(I, p) if fragment == 'A' else np.kron(p, I)
        compressed = v.conj().T @ physical @ v
        columns = np.column_stack([(q @ compressed-compressed @ q).ravel()
                                   for q in PAULIS])
        constraints.extend([columns.real, columns.imag])
    coefficients = null_space(np.vstack(constraints), rcond=1e-10)
    return [sum(coefficient*p for coefficient, p in zip(column, PAULIS))
            for column in coefficients.T]


def best_complement_observable(overlap):
    """Hermitian contraction minimizing ||(I tensor B)V - VZ||: error c."""
    encoding(overlap)
    s = np.sqrt(1-overlap**2)
    return s*s*Z-overlap*s*X


def complement_error(overlap):
    v = encoding(overlap)
    b = best_complement_observable(overlap)
    return np.linalg.norm(np.kron(I, b) @ v-v @ Z, 2)


def binary_record_error(overlap, copies=1):
    """Equal-prior Helstrom error for the two conditional pure records."""
    encoding(overlap)
    if not isinstance(copies, int) or copies < 1:
        raise ValueError("copies must be a positive integer")
    return (1-np.sqrt(1-overlap**(2*copies)))/2


if __name__ == '__main__':
    print('c       dim M_A   dim M_B   complement operator error   binary record error')
    for c in (0., .1, .5, 1/np.sqrt(2), .99, 1.):
        v = encoding(c)
        print(f'{c:.6f} {len(recoverable_algebra(v, "A")):9d} '
              f'{len(recoverable_algebra(v, "B")):9d} '
              f'{complement_error(c):27.8f} {binary_record_error(c):21.8f}')
