"""Finite-plane audit of the split-zero Laughlin variational parameter.

This is not a thermodynamic nematic calculation. Gaussian integrations and
relative-angular-momentum weights are exact, using SymPy polynomials.
Lengths are in magnetic lengths; the Gaussian is exp(-sum |z|^2 / 4).
"""

from functools import lru_cache
import json
import math

import numpy as np
from scipy.optimize import brentq
import sympy as sp


def gaussian_norm(poly, coordinates):
    """Squared norm, omitting the common (2*pi)**N factor."""
    total = 0
    for powers, coefficient in sp.Poly(sp.expand(poly), *coordinates).terms():
        weight = 2 ** sum(powers) * math.prod(math.factorial(p) for p in powers)
        total += sp.conjugate(coefficient) * coefficient * weight
    return sp.simplify(total)


@lru_cache(maxsize=None)
def split_zero_sectors(n):
    """Norm and pair relative-m weights for each coefficient of lambda=alpha^2."""
    if not isinstance(n, int) or isinstance(n, bool) or not 2 <= n <= 4:
        raise ValueError("This finite audit supports 2 <= n <= 4 only")
    z = sp.symbols(f"z0:{n}")
    lam = sp.Symbol("lam")
    wave = sp.prod((z[i] - z[j]) ** 2 - lam
                   for i in range(n) for j in range(i + 1, n))
    pair_count = n * (n - 1) // 2
    expansion = sp.Poly(sp.expand(wave), lam)
    relative, center = sp.symbols("relative center")
    coordinates = (relative, center) + z[2:]
    result = []
    for k in range(pair_count + 1):
        sector = expansion.nth(k)
        norm = gaussian_norm(sector, z)
        # Unitary change of the first two complex particle coordinates.
        transformed = sp.expand(sector.subs({
            z[0]: (center + relative) / sp.sqrt(2),
            z[1]: (center - relative) / sp.sqrt(2),
        }, simultaneous=True))
        weights = {}
        for powers, coefficient in sp.Poly(transformed, *coordinates).terms():
            m = powers[0]
            weight = 2 ** sum(powers) * math.prod(math.factorial(p) for p in powers)
            weights[m] = weights.get(m, 0) + coefficient * sp.conjugate(coefficient) * weight
        weights = {m: sp.simplify(w) for m, w in weights.items() if w != 0}
        result.append((norm, tuple(sorted(weights.items()))))
    return tuple(result)


def coulomb_energy(n, x, delta_v0=0):
    """Exact disk variational energy at x=|alpha|^4, without background/trap.

    All pairs have the same relative-m distribution by Bose symmetry.
    Planar Coulomb pseudopotentials are Gamma(m+1/2)/(2 m!).
    """
    denominator = 0
    numerator = 0
    pairs = n * (n - 1) // 2
    for k, (norm, weights) in enumerate(split_zero_sectors(n)):
        denominator += norm * x**k
        weighted_energy = sum(w * (sp.gamma(m + sp.Rational(1, 2))
                                  / (2 * sp.factorial(m))
                                  + (delta_v0 if m == 0 else 0))
                              for m, w in weights)
        numerator += pairs * weighted_energy * x**k
    return sp.cancel(numerator / denominator)


def report():
    x, delta = sp.symbols("x delta", real=True)
    result = {}
    for n in (2, 3, 4):
        energy = coulomb_energy(n, x, delta)
        slope = sp.simplify(sp.diff(energy, x).subs(x, 0))
        roots = sp.solve(slope, delta)
        result[str(n)] = {
            "sector_norms": [str(norm) for norm, _ in split_zero_sectors(n)],
            "coefficient_alpha4": str(slope),
            "delta_at_zero_alpha4": [str(root) for root in roots],
            "coefficient_alpha8_at_zero_alpha4": [str(sp.simplify(
                sp.diff(energy, x, 2).subs({x: 0, delta: root}) / 2)) for root in roots],
        }
    return result


def three_particle_onset():
    """Local variational minimum near an exactly known finite-N bifurcation."""
    x, delta = sp.symbols("x delta", real=True)
    energy = coulomb_energy(3, x, delta)
    derivative = sp.lambdify((x, delta), sp.diff(energy, x), "numpy")
    critical = float(-329 * sp.sqrt(sp.pi) / 1024)
    offsets = np.logspace(-5, -8, 4)
    minima = np.array([brentq(lambda value: derivative(value, critical - offset),
                             0, 1, xtol=1e-14) for offset in offsets])
    alpha = minima**0.25
    return {
        "delta_critical": critical,
        "offsets": offsets.tolist(),
        "alpha": alpha.tolist(),
        "alpha_exponent": float(np.polyfit(np.log(offsets), np.log(alpha), 1)[0]),
        "lambda_exponent": float(np.polyfit(np.log(offsets), np.log(alpha**2), 1)[0]),
    }


if __name__ == "__main__":
    print(json.dumps({"sectors": report(), "finite_n_onset": three_particle_onset()}, indent=2))
