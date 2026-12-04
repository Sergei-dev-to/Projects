"""BMN source/orbit preflight; reproduces known results, not public records."""

from functools import lru_cache
from itertools import permutations

import numpy as np
import sympy as sp


def su2_generators(n):
    if not isinstance(n, int) or n < 1:
        raise ValueError('n must be a positive integer')
    j = (n - 1) / 2
    m = np.arange(j, -j - 1, -1)
    raising = np.zeros((n, n), complex)
    for col in range(1, n):
        raising[col - 1, col] = np.sqrt((j - m[col]) * (j + m[col] + 1))
    return ((raising + raising.T) / 2,
            (raising - raising.T) / (2j), np.diag(m))


def matrix_potential(x, mu=1., radius=1.):
    """SO(3) bosonic BMN potential, M_11=1; sum over ordered commutators."""
    if mu <= 0 or radius <= 0:
        raise ValueError('mu and light-cone radius must be positive')
    quartic = 0j
    for a in x:
        for b in x:
            commutator = a @ b - b @ a
            quartic -= radius * np.trace(commutator @ commutator) / 4
    mass = mu**2 * sum(np.trace(a @ a) for a in x) / (18 * radius)
    cubic = 0j
    for p in permutations(range(3)):
        inversions = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
        cubic += (-1)**inversions * np.trace(x[p[0]] @ x[p[1]] @ x[p[2]])
    return float(np.real(quartic + mass + 1j * mu * cubic / 3))


def radial_potential(q, n, mu=1., radius=1.):
    casimir_trace = n * (n**2 - 1) / 4
    return casimir_trace * radius * q**2 * (q - mu / (3 * radius))**2 / 2


def delta_l(r, speed_squared, mu=1.):
    """Leading Lorentzian SO(6) interaction, coefficient Np Ns/(M^9 R^3)=1."""
    return (15 * speed_squared**2 / (16 * r**7)
            - 7 * mu**2 * speed_squared / (96 * r**5)
            + mu**4 / (768 * r**3))


def ellipse_average(eccentric_amplitude, samples=16384):
    """Average delta L for r0=mu=1; amplitude is epsilon/r0, not eccentricity."""
    if abs(eccentric_amplitude) >= 1:
        raise ValueError('ellipse must stay away from the coincident-block point')
    e = eccentric_amplitude
    phase = 2 * np.pi * np.arange(samples) / samples
    r2 = 1 + e**2 + 2 * e * np.cos(phase)
    v2 = (1 + e**2 - 2 * e * np.cos(phase)) / 36
    return float(np.mean(delta_l(np.sqrt(r2), v2)))


def partition_response(partition, probe_rank=1):
    """Known near-circle cycle coefficients in rescaled BMN units.

    Delta L averaged = epsilon^4 (leading/r^7 + finite_size/r^9).
    One-loop block-pair additivity only; not a quantum receiver channel.
    """
    if (not partition or any(not isinstance(n, int) or n < 1 for n in partition)
            or not isinstance(probe_rank, int) or probe_rank < 1):
        raise ValueError('matrix block ranks must be positive integers')
    total = sum(partition)
    cubic = sum(n**3 for n in partition)
    leading = sp.Rational(35, 384) * total * probe_rank
    finite_size = -sp.Rational(385, 55296) * probe_rank * (
        2 * cubic + (2 * probe_rank**2 - 1) * total)
    return dict(total=total, cubic=cubic, leading=leading, finite_size=finite_size,
                source_radius_squared=sp.Rational(cubic - total, 36 * total))


@lru_cache(maxsize=1)
def ellipse_series():
    """Exact orbit average through epsilon^4, without numerical subtraction."""
    e, c = sp.symbols('e c', real=True)
    r2 = 1 + e**2 + 2 * e * c
    v2 = (1 + e**2 - 2 * e * c) / 36
    kernel = (sp.Rational(15, 16) * v2**2 / r2**sp.Rational(7, 2)
              - sp.Rational(7, 96) * v2 / r2**sp.Rational(5, 2)
              + sp.Rational(1, 768) / r2**sp.Rational(3, 2))
    series = sp.series(kernel, e, 0, 5).removeO().expand()
    result = []
    for order in range(5):
        polynomial = sp.Poly(series.coeff(e, order), c)
        mean = 0
        for (power,), coefficient in polynomial.terms():
            if power % 2 == 0:
                mean += coefficient * sp.binomial(power, power // 2) / 2**power
        result.append(sp.simplify(mean))
    return tuple(result)


if __name__ == '__main__':
    print('Known radial saddle growth: gamma/mu =', 1 / np.sqrt(18))
    print('Circular leading Lorentzian delta L:', delta_l(1., 1 / 36))
    print('Exact ellipse-average coefficients, orders 0..4:', ellipse_series())
    for amplitude in (.1, .03, .01):
        print('epsilon/r =', amplitude, 'mean/epsilon^4 =',
              ellipse_average(amplitude) / amplitude**4)
    for partition in ((12,), (6, 6)):
        print('source partition', partition, partition_response(partition))
