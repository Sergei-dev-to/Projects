"""Leading-large-N radial thermodynamics from physical harmonic mode density.

All variables are scaled. This is a local sphere branch, not a complete
microcanonical density of states of the interacting matrix theory.
"""

from functools import lru_cache
import json
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

from fuzzy_sphere_force_kernel import mode_data


@lru_cache(maxsize=1024)
def bath(y):
    """Energy/kappa, entropy/N^2, and heat capacity for y=T/kappa."""
    if y < 0:
        raise ValueError('Require nonnegative temperature/radius ratio.')
    if y == 0:
        return 2/3, 0., 0.
    def integrands(u):
        if u == 0:
            return np.zeros(3)
        z = u/y
        r = np.exp(-z)
        n = r/(-np.expm1(-z))
        return (4*u*u*n,
                4*u*(z*n-np.log(-np.expm1(-z))),
                4*u**3*n*(n+1)/(y*y))
    values = [quad(lambda u: integrands(u)[i], 0, 1, epsabs=2e-11)[0]
              for i in range(3)]
    return values[0]+2/3, values[1], values[2]


def ratio_for_energy(e):
    if e < 2/3-1e-12:
        raise ValueError('Bath energy coefficient is below its vacuum value.')
    if e <= 2/3:
        return 0.
    return brentq(lambda y: bath(y)[0]-e, 0., max(1., e), xtol=1e-13)


def potential(kappa, alpha):
    return kappa**4/8-alpha*kappa**3/6


def state(kappa, alpha, y):
    e, entropy, heat = bath(y)
    return dict(energy=potential(kappa, alpha)+kappa*e,
                entropy=entropy, temperature=kappa*y, bath_heat=heat)


def entropy_at_energy(energy, kappa, alpha):
    y = ratio_for_energy((energy-potential(kappa, alpha))/kappa)
    return bath(y)[1]


def branch(alpha, kappa):
    if not 0 < kappa < alpha:
        raise ValueError('Require 0 < kappa < alpha.')
    e = kappa*kappa*(alpha-kappa)/2
    y = ratio_for_energy(e)
    result = state(kappa, alpha, y)
    curvature = 1.5*kappa*kappa-alpha*kappa
    heat = result['bath_heat']
    canonical = curvature-y*heat/kappa
    d_energy = -kappa*curvature
    d_temperature = y-kappa*curvature/heat if heat else -np.inf
    result.update(kappa=kappa, alpha=alpha, y=y,
                  force_residual=kappa*kappa*(kappa-alpha)/2+bath(y)[0],
                  isolated_curvature=curvature, canonical_curvature=canonical,
                  branch_heat=d_energy/d_temperature
                  if abs(d_temperature) > 1e-10*max(1., y) else None,
                  entropy_radial_curvature=-curvature/result['temperature']
                  if y else None)
    return result


def boundaries(alpha):
    if alpha <= 9**(1/3):
        raise ValueError('Require alpha above the zero-temperature fold.')
    k_iso = 2*alpha/3
    k_ground = brentq(lambda k: k*k*(alpha-k)/2-2/3, k_iso, alpha)
    k_can = brentq(lambda k: branch(alpha, k)['canonical_curvature'],
                  k_iso, k_ground-1e-10*(k_ground-k_iso))
    return dict(alpha=alpha, ground_kappa=k_ground,
                canonical=branch(alpha, k_can), isolated=branch(alpha, k_iso))


def fluctuation_diagnostic(n, alpha, kappa, temperature):
    """Necessary small-width check; not a proof of interacting validity."""
    rows = mode_data(n, kappa*n**(-1/3), alpha*n**(-1/3))
    omega = np.sqrt(rows[:, 3])
    if temperature:
        z = omega/(temperature*n**(2/3))
        occ = np.exp(-z)/(-np.expm1(-z))
    else:
        occ = np.zeros_like(omega)
    trace_variance = rows[:, 2] @ ((occ+.5)/(n*omega))
    background_trace = kappa*kappa*n**(-2/3)*n*(n*n-1)/4
    curvature = 1.5*kappa*kappa-alpha*kappa
    distance = kappa-2*alpha/3
    width = (np.sqrt(temperature/(n*n*curvature))
             if curvature > 0 and temperature > 0 else None)
    return dict(nonradial_relative_trace=float(trace_variance/background_trace),
                thermal_radial_width=width,
                width_to_fold_distance=width/distance if width and distance > 0 else None)


if __name__ == '__main__':
    print(json.dumps([boundaries(a) for a in (2.2, 3., 10.)], indent=2))
