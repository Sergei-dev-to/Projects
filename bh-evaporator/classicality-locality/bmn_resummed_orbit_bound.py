"""Uniform comparison bound for the chosen continued leading orbital shape.

The shape comes from a published graviton-limit potential. Quantizing this
symbol with the stated continuation defines a conditional normal form; it
does not establish full matrix matching or resum source-size corrections.
"""

from functools import lru_cache

import numpy as np
from scipy.special import hyp2f1

from bmn_leading_orbit_shape import leading_shape


def resummed_action_derivatives(k, l, c7):
    """H, gradient(K,L), Hessian(K,L), inside K>0 and0<=L/K<1."""
    if k <= 0 or l < 0 or l >= k:
        raise ValueError('K>0 and0<=L<K required')
    x = l/k
    f, first, second = [leading_shape(x, d) for d in (0, 1, 2)]
    chi = -36*c7/(6*k)**3.5
    value = chi*l*l*f
    gradient = np.array([chi*l*l/k*(-3.5*f-x*first), chi*l*(2*f+x*first)])
    hkk = chi*l*l/(k*k)*(63*f/4+9*x*first+x*x*second)
    hkl = -chi*l/k*(7*f+6.5*x*first+x*x*second)
    hll = chi*(2*f+4*x*first+x*x*second)
    return float(value), gradient, np.array([[hkk, hkl], [hkl, hll]])


def continued_resummed_action(k, l, c7, floor, cap):
    """Spectral function: floor K, cap L/max(K,floor), keep L^2 unbounded."""
    if floor <= 0 or not 0 < cap < 1 or np.any(np.asarray(k) < 0) or np.any(np.asarray(l) < 0):
        raise ValueError('nonnegative occupations, positive floor, cap in(0,1) required')
    carrier = np.maximum(k, floor)
    x = np.minimum(np.asarray(l)/carrier, cap)
    return -36*c7/(6*carrier)**3.5*np.asarray(l)**2*hyp2f1(3.5, 5.5, 3., x)


@lru_cache(maxsize=9)
def _stirling_row(order):
    if order == 0:
        return (1,)
    previous = _stirling_row(order-1)
    return tuple((previous[k-1] if k else 0)+(k*previous[k] if k < len(previous) else 0)
                 for k in range(order+1))


def poisson_raw_moment(mean, order):
    if mean < 0 or not 0 <= order <= 8:
        raise ValueError('nonnegative mean and moment order0..8 required')
    return float(sum(coefficient*mean**power for power, coefficient in enumerate(_stirling_row(order))))


def bad_sector_log_bound(lower_carrier_mean, upper_counter_mean, floor, cap):
    """Uniform union bound for K<floor or L>cap*K, independent Poisson K,L.

    Stochastic monotonicity allows the minimum carrier/maximum counter
    means to be used throughout the interval. No conservation of an
    individual edge's charge is assumed.
    """
    a, b = lower_carrier_mean, upper_counter_mean
    if a < 0 or b < 0 or floor <= 0 or not 0 < cap < 1:
        raise ValueError('valid Poisson means, floor and cap required')
    log_floor = 0.
    if a > floor:
        ratio = floor/a
        log_floor = -a*(1-ratio+ratio*np.log(ratio))
    log_ratio = 0.
    if b == 0:
        log_ratio = -np.inf
    elif cap*a > b:
        t = np.log(cap*a/b)/(1+cap)
        log_ratio = b*np.expm1(t)+a*np.expm1(-cap*t)
    return float(min(0., np.logaddexp(log_floor, log_ratio))), float(log_floor), float(log_ratio)


def _positive_exp_upper(log_value):
    """Conservative positive floor avoids treating floating underflow as zero."""
    if log_value == -np.inf:
        return 0.
    return float(np.exp(max(-700., log_value)))


def resummed_remainder_rate(a, b, shift_a, shift_b, c7, floor_margin=.05, cap=.02):
    """Coherent-state norm bound for continued H minus its affine tangent.

    Taylor/Hessian on the convex good sector; raw Poisson moments through
    eight and Cauchy-Schwarz bound the polynomially weighted bad sector.
    """
    if (a <= 0 or b < 0 or b/a >= cap or shift_a < 0 or shift_b < 0
            or not 0 < floor_margin < 1 or not 0 < cap < 1):
        raise ValueError('valid interior reference means, shifts, floor margin and cap required')
    floor = (1-floor_margin)*a
    f, first, second = [leading_shape(cap, d) for d in (0, 1, 2)]
    coefficient = 36*abs(c7)/(6*floor)**3.5
    hkk = coefficient*cap*cap*(63*f/4+9*cap*first+cap*cap*second)
    hkl = coefficient*cap*(7*f+6.5*cap*first+cap*cap*second)
    hll = coefficient*(2*f+4*cap*first+cap*cap*second)
    upper = np.array([a+shift_a, b+shift_b])
    shifts = np.array([shift_a, shift_b])
    central2 = upper+shifts*shifts
    central4 = 3*upper*upper+upper+4*shifts*upper+6*shifts*shifts*upper+shifts**4
    good = (.5*hkk*np.sqrt(central4[0])+hkl*np.sqrt(central2[0]*central2[1])
            +.5*hll*np.sqrt(central4[1]))
    log_bad, log_floor, log_ratio = bad_sector_log_bound(max(0., a-shift_a), b+shift_b, floor, cap)
    value, gradient, _ = resummed_action_derivatives(a, b, c7)
    constant = value-gradient @ np.array([a, b])
    polynomial = (coefficient*f*poisson_raw_moment(upper[1], 8)**.25
                  +abs(gradient[0])*poisson_raw_moment(upper[0], 4)**.25
                  +abs(gradient[1])*poisson_raw_moment(upper[1], 4)**.25)
    bad = 0.
    if polynomial:
        bad += _positive_exp_upper(np.log(polynomial)+log_bad/4)
    if constant:
        bad += _positive_exp_upper(np.log(abs(constant))+log_bad/2)
    return dict(rate=float(good+bad), good_rate=float(good), bad_rate=float(bad),
                log_bad=log_bad, log_floor=log_floor, log_ratio=log_ratio,
                hessian_bounds=np.array([[hkk, hkl], [hkl, hll]]))
