"""Ostensible versus Born radial measures for isotropic spin monitoring.

tau = gamma*t for monitored, unnormalized J_a. The j=0 density coincides
with the ostensible H^3 radial law; it is not a spin-zero purity diagnostic.
"""

import numpy as np
from scipy.optimize import brentq
from scipy.stats import ncx2


def radial_density(radius, tau, spin=0):
    if tau <= 0 or spin < 0 or np.any(np.asarray(radius) < 0):
        raise ValueError("Positive time and nonnegative radius/spin required")
    d = 2*spin+1
    radius = np.asarray(radius)
    return (radius/(d*tau*np.sqrt(2*np.pi*tau))
            *np.exp(-(radius-d*tau)**2/(2*tau))*(-np.expm1(-2*d*radius)))


def radial_cdf(radius, tau, spin=0):
    if tau <= 0 or spin < 0 or radius < 0:
        raise ValueError("Positive time and nonnegative radius/spin required")
    d = 2*spin+1
    return ncx2.cdf(radius**2/tau, df=3, nc=d*d*tau)


def purity_time(spin, impurity=.01, failure=.05):
    """Time when P(lambda_2/lambda_1 > impurity)=failure (spin>0)."""
    if spin <= 0 or not 0 < impurity < 1 or not 0 < failure < 1:
        raise ValueError("Positive spin and probabilities strictly between zero and one required")
    threshold = -.5*np.log(impurity)
    upper = max(1, threshold/(2*spin+1))
    while radial_cdf(threshold, upper, spin) > failure:
        upper *= 2
    return brentq(lambda tau: radial_cdf(threshold, tau, spin)-failure,
                  1e-14, upper, xtol=1e-14)


def radial_drift(radius, spin=0):
    d = 2*spin+1
    return d/np.tanh(d*np.asarray(radius))
