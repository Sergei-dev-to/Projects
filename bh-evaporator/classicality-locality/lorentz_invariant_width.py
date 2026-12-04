"""Invariant-width audit of the positive one-vector integral, not IKKT dynamics.

The Euclidean Gaussian cutoff is exactly that of 2404.14045v3 Eq. (2).
For three spatial components, integrate its orbit volume before taking
the cutoff to zero. No Monte Carlo trajectory is interpreted as time.
"""

import json

import numpy as np
from scipy.integrate import quad
from scipy.special import k0, k1


def scaled_orbit_weight(q, epsilon):
    """epsilon times the orbit weight, with the common angular factor removed."""
    if epsilon <= 0:
        raise ValueError('epsilon must be positive')
    z = epsilon*abs(q)
    if z == 0:
        return 1.
    return float(z*k1(z)+epsilon*q*k0(z))


def scaled_orbit_quadrature(q, epsilon):
    """Independent radial u=q_abs+w^2/epsilon quadrature; no Bessel functions."""
    if epsilon <= 0:
        raise ValueError('epsilon must be positive')
    a = epsilon*abs(q)

    def integrand(w):
        if w == 0 and a == 0:
            return 0.
        return 2*(w*w+a+epsilon*q)/np.sqrt(w*w+2*a)*np.exp(-w*w-a)

    return quad(integrand, 0, np.inf, epsabs=1e-11, epsrel=1e-11)[0]


def invariant_moments(gamma, epsilon):
    """Moments of q+1; center integration at the action minimum for stability."""
    if gamma <= 0 or epsilon <= 0:
        raise ValueError('gamma and epsilon must be positive')
    scale = np.sqrt(gamma)

    def integral(power):
        def integrand(y):
            shift = y/scale
            return shift**power*np.exp(-y*y/2)*scaled_orbit_weight(shift-1, epsilon)

        # Split at q=0, where the orbit weight has an integrable cusp.
        return sum(quad(integrand, lo, hi, epsabs=2e-10, epsrel=2e-10)[0]
                   for lo, hi in ((-np.inf, scale), (scale, np.inf)))

    normalization = integral(0)
    mean_shift, second, fourth = [integral(p)/normalization for p in (1, 2, 4)]
    return {'gamma': gamma, 'epsilon': epsilon, 'mean_q': mean_shift-1,
            'variance_q': second-mean_shift**2, 'mean_action': gamma*second/2,
            'fourth_about_minus_one': fourth,
            'auxiliary_second': gamma-gamma**2*second,
            'scaled_partition_without_pi': normalization/scale}


if __name__ == '__main__':
    print(json.dumps([invariant_moments(gamma, epsilon)
                      for gamma in (2., 10.)
                      for epsilon in (.1, .01, .001, .0001)], indent=2))
