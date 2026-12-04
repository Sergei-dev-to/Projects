"""Gauge covariance gate for the NC-plane Berry-to-ADM prescription."""

from functools import lru_cache

import numpy as np
import sympy as sp


def coherent_state(x, y, kappa=0.0, cutoff=48):
    """Normalized truncated coherent vector, with a representational phase."""
    alpha = complex(x, y)
    state = np.empty(cutoff, dtype=complex)
    state[0] = 1
    for n in range(1, cutoff):
        state[n] = state[n - 1] * alpha / np.sqrt(n)
    state /= np.linalg.norm(state)
    return np.exp(0.5j * kappa * (x*x + y*y)) * state


def berry_shift(x, y, kappa):
    return sp.Matrix([kappa*x - y, x + kappa*y])


def adm_metric(x, y, kappa):
    """Signature +--; ds^2 = dt^2 - |du - A dt|^2."""
    ax, ay = berry_shift(x, y, kappa)
    return sp.Matrix([[1 - ax**2 - ay**2, ax, ay],
                      [ax, -1, 0], [ay, 0, -1]])


def ricci_tensor(metric, coordinates):
    """Levi-Civita Ricci: R^r_smn = d_m Gamma^r_ns - d_n Gamma^r_ms + ..."""
    n = len(coordinates)
    inv = sp.simplify(metric.inv())
    gamma = [[[sp.simplify(sum(
        inv[a, d] * (sp.diff(metric[d, c], coordinates[b])
                     + sp.diff(metric[d, b], coordinates[c])
                     - sp.diff(metric[b, c], coordinates[d])) / 2
        for d in range(n))) for c in range(n)] for b in range(n)]
        for a in range(n)]
    return sp.Matrix(n, n, lambda b, c: sp.simplify(sum(
        sp.diff(gamma[a][b][c], coordinates[a])
        - sp.diff(gamma[a][a][c], coordinates[b])
        + sum(gamma[a][a][d] * gamma[d][b][c]
              - gamma[a][b][d] * gamma[d][a][c] for d in range(n))
        for a in range(n))))


@lru_cache(maxsize=1)
def plane_curvature():
    t, x, y, kappa = sp.symbols('t x y kappa', real=True)
    metric = adm_metric(x, y, kappa)
    ricci = ricci_tensor(metric, (t, x, y))
    scalar = sp.simplify(sp.trace(metric.inv() * ricci))
    return kappa, metric, ricci, scalar


if __name__ == '__main__':
    kappa, metric, ricci, scalar = plane_curvature()
    print('Levi-Civita scalar:', scalar)
    print('Ricci + 2 kappa^2 g:', sp.simplify(ricci + 2*kappa**2*metric))
