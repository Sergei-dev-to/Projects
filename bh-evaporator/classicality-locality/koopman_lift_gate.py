"""Positive-Hilbert audit of a doubled angular principal symbol."""

import numpy as np
from scipy.linalg import expm


X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
J = np.array([[0, 1], [-1, 0]], dtype=complex)


def doubled_symbol(p, q, omega=1., mass=1.):
    return omega*p*Z+omega*q*J+mass*X


def ordinary_symbol(p, q, omega=1., mass=1.):
    return omega*(p-q)+mass


def positive_metric(p, q, omega=1., mass=1.):
    """One conserved positive metric, only in the strict real-spectrum sector."""
    a, b, c = omega*p, mass, omega*q
    radius2 = a*a+b*b
    if radius2-c*c <= 0:
        raise ValueError("Require strictly positive squared eigenvalue")
    return np.eye(2)+c/radius2*(a*X-b*Z)


def norm_squared(time, p=0, q=2, omega=1., mass=1.):
    state = expm(-1j*time*doubled_symbol(p, q, omega, mass))[:, 0]
    return float(np.vdot(state, state).real)


def commuting_inertia(separation):
    y = np.asarray(separation, dtype=float)
    return np.dot(y, y)*np.eye(3)-np.outer(y, y)


def frozen_linear_generator(separation):
    inertia = commuting_inertia(separation)
    return np.block([[np.zeros((3, 3)), np.eye(3)],
                     [-inertia, np.zeros((3, 3))]])


if __name__ == "__main__":
    h = doubled_symbol(0, 2)
    print("symbol:", h)
    print("eigenvalues:", np.linalg.eigvals(h))
    for time in (0., .1, .5, 1.):
        print("time, squared norm:", time, norm_squared(time))
    print("inertia eigenvalues:", np.linalg.eigvalsh(commuting_inertia([0, 0, 1])))
