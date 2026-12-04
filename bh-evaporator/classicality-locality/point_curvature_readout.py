"""Ideal compact-time tidal readout using the known restricted |D|^5 Green function.

The point-receiver and prescribed radiation-wavefront approximations are
explicit limitations. This is not a finite-apparatus quantum channel.
"""

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import hyp2f1


def curvature_green(u, v, before, after):
    """Boggio kernel for restricted |D|^5 on (-before, after).

    after=infinity means the fixed-start limit of bounded intervals.
    """
    u, v = np.broadcast_arrays(np.asarray(u, dtype=float), np.asarray(v, dtype=float))
    if (not np.isfinite(before) or before <= 0 or np.isnan(after) or after <= 0
            or np.any(~np.isfinite(u)) or np.any(~np.isfinite(v))
            or np.any(u <= -before) or np.any(v <= -before)
            or np.any(u >= after) or np.any(v >= after)):
        raise ValueError("finite points must lie strictly inside a positive access interval")
    inverse_after = 1/after
    a = (4*(u+before)*(v+before)*(1-u*inverse_after)*(1-v*inverse_after)
         / (1+before*inverse_after)**2)
    difference = abs(u-v)
    safe_difference = np.where(difference == 0, 1., difference)
    ratio = a/safe_difference**2
    raw = (np.sqrt(a*(a+difference**2))*(2*a-3*difference**2)
           + 3*difference**4*np.arcsinh(np.sqrt(a)/safe_difference))/(72*np.pi)
    small = ratio < .1
    safe_ratio = np.where(small, ratio, .01)
    series = (safe_difference**4/(18*np.pi)*safe_ratio**2.5/2.5
              * hyp2f1(.5, 2.5, 3.5, -safe_ratio))
    return np.where(difference == 0, a*a/(36*np.pi), np.where(small, series, raw))


def impulse_derivative_norm(before, after):
    """sup g'(0)^2/<g,|D|^5 g> for compact g in the access interval."""
    if not np.isfinite(before) or before <= 0 or np.isnan(after) or after <= 0:
        raise ValueError("require a finite positive past and a positive future duration")
    if after < before:
        before, after = after, before
    ratio = before/after
    return float(2*before**2/(9*np.pi*(1+ratio)**2)
                 * (1+8*(1-ratio)**2/(1+ratio)**2))


def triangular_derivative_norm(before, after, width=1., order=64):
    """Quadratic dual norm of the derivative of a unit-area triangular pulse."""
    if not np.isfinite(width) or width <= 0 or min(before, after) < width or order < 2:
        raise ValueError("pulse must fit the interval; width positive and order >= 2")
    nodes, weights = leggauss(order)
    positive = (nodes+1)*width/2
    points = np.concatenate((-positive, positive))
    signed_weights = np.concatenate((weights, -weights))/(2*width)
    kernel = curvature_green(points[:, None], points[None, :], before, after)
    return float(signed_weights @ kernel @ signed_weights)


if __name__ == "__main__":
    print("Point-curvature temporal dual norm, unit-area triangular memory pulse")
    print("past L=4; pulse width=1; this is not the radiation-zone validity limit")
    print("future T     finite pulse       impulsive limit")
    for after in (4., 16., 64., 1024., np.inf):
        print(f"{after:8g} {triangular_derivative_norm(4., after):16.8f} "
              f"{impulse_derivative_norm(4., after):20.8f}")
