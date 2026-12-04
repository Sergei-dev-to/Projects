"""Compact temporal readouts of a normalized radiative memory pulse.

Boundary field benchmark only; no bulk apparatus or emergent metric model.
"""

import numpy as np
from scipy.linalg import toeplitz
from scipy.special import ndtr
from numpy.polynomial.legendre import leggauss


def tent_fourier(omega, scale):
    """Fourier transform of max(1 - abs(u)/scale, 0)."""
    return scale * np.sinc(np.asarray(omega) * scale / (2 * np.pi)) ** 2


def scale_covariance(log_ratio):
    """Vacuum covariance with spectral normalization integral omega/pi."""
    x = abs(float(log_ratio))
    if x == 0:
        return 4 * np.log(2) / np.pi
    r = np.exp(-x)
    if r < 1e-3:
        return r * (3 + 2*x - r*r/6 - r**4/30) / np.pi
    numerator = ((1+r)**2 * np.log1p(r)
                 + (1-r)**2 * np.log1p(-r) + 2*x*r*r)
    return numerator / (np.pi*r)


def covariance(count, base=2.0):
    if count < 1 or not np.isfinite(base) or base <= 1:
        raise ValueError("count must be positive and base must exceed one")
    return toeplitz([scale_covariance(k*np.log(base)) for k in range(count)])


def pulse_means(count, base=2.0, amplitude=1.0, width=1.0, first_scale=1.0):
    """Mean differences for a unit-area triangular pulse of half-width width."""
    if width <= 0 or first_scale < width:
        raise ValueError("require 0 < width <= first_scale")
    if count < 1 or not np.isfinite(base) or base <= 1:
        raise ValueError("count must be positive and base must exceed one")
    inverse_scales = np.exp(-np.arange(count)*np.log(base)) / first_scale
    return amplitude * (1-width*inverse_scales/3)


def averaged_distance_squared(means, cov):
    return float(np.sum(means)**2 / np.sum(cov))


def optimized_distance_squared(means, cov):
    return float(means @ np.linalg.solve(cov, means))


def gaussian_error(distance_squared):
    return float(ndtr(-np.sqrt(distance_squared)/2))


def covariance_row_sum(base=2.0, terms=256):
    if not np.isfinite(base) or base <= 1 or terms < 1:
        raise ValueError("base must exceed one and terms must be positive")
    return (scale_covariance(0)
            + 2*sum(scale_covariance(k*np.log(base)) for k in range(1, terms)))


def interval_green(x, y, half_duration=1.0):
    """Known inverse of restricted |D|, with zero exterior data."""
    if half_duration <= 0 or abs(x) >= half_duration or abs(y) >= half_duration:
        raise ValueError("points must lie strictly inside a positive interval")
    if x == y:
        return np.inf
    a, b = x/half_duration, y/half_duration
    return (np.log(1-a*b + np.sqrt((1-a*a)*(1-b*b)))
            - np.log(abs(a-b))) / np.pi


def triangular_interval_optimum(duration_ratio, amplitude=1.0, order=80):
    """Best squared SNR over real linear smearings supported in [-T,T].

    The pulse has half-width tau and T/tau=duration_ratio >= 1.
    Its logarithmic self-energy is integrated analytically.
    """
    if not np.isfinite(duration_ratio) or duration_ratio < 1 or order < 2:
        raise ValueError("require finite T/tau >= 1 and quadrature order >= 2")
    nodes, weights = leggauss(order)
    positive = (nodes+1)/2
    x = np.concatenate((-positive, positive))
    weights = np.tile(weights/2, 2) * (1-abs(x))
    a = x/duration_ratio
    root = np.sqrt(1-a*a)
    smooth = np.log(1-np.outer(a, a) + np.outer(root, root))
    log_self_energy = -25/12 + 4*np.log(2)/3
    return float(amplitude**2/np.pi * (
        np.log(duration_ratio)-log_self_energy + weights @ smooth @ weights))


def triangular_asymmetric_optimum(before, after, amplitude=1.0, order=80):
    """Linear optimum on (-before, after), in pulse half-width units.

    after may be infinity: an observer with a fixed pre-event baseline.
    """
    if not np.isfinite(before) or before < 1 or after < 1 or np.isnan(after):
        raise ValueError("require finite before >= 1 and after >= 1")
    if order < 2:
        raise ValueError("quadrature order must be at least two")
    if after < before:
        before, after = after, before
    nodes, weights = leggauss(order)
    positive = (nodes+1)/2
    x = np.concatenate((-positive, positive))
    weights = np.tile(weights/2, 2) * (1-abs(x))
    inverse_after = 1/after
    a, b = x[:, None], x[None, :]
    root = np.sqrt((x+before)*(1-x*inverse_after))
    numerator = (2*before + (1-before*inverse_after)*(a+b)
                 - 2*a*b*inverse_after + 2*np.outer(root, root))
    smooth = np.log(numerator/(1+before*inverse_after))
    log_self_energy = -25/12 + 4*np.log(2)/3
    return float(amplitude**2/np.pi * (
        -log_self_energy + weights @ smooth @ weights))


def coherent_completion_error_bound(linear_optimum):
    """Lower bound on all-measurement error, not an exact Helstrom result."""
    return float((1-np.sqrt(-np.expm1(-linear_optimum/4)))/2)


def triangular_curvature_optimum(before, after, amplitude=1.0, order=80):
    """News readout restricted to f=-g' with g compact in the same interval.

    This is the ideal derivative-field algebra, not a bulk detector model.
    The zero-area constraint removes one real direction at finite duration.
    """
    news = triangular_asymmetric_optimum(before, after, amplitude, order)
    if np.isinf(after):
        return news
    if after < before:
        before, after = after, before
    nodes, weights = leggauss(order)
    positive = (nodes+1)/2
    x = np.concatenate((-positive, positive))
    weights = np.tile(weights/2, 2)*(1-abs(x))
    normalized_root = (2*np.sqrt((x+before)/after*(1-x/after))
                       / (1+before/after))
    loss = amplitude**2*2/np.pi*(weights @ normalized_root)**2
    return float(news-loss)


if __name__ == "__main__":
    print("Normalized amplitude=1, pulse half-width=first scale=1, base=2")
    print("filters  log(T/width)  single_d2  average_d2  family_d2  interval_d2  average_error")
    for count in (1, 4, 8, 16, 32, 64, 128):
        cov = covariance(count)
        means = pulse_means(count)
        average = averaged_distance_squared(means, cov)
        optimal = optimized_distance_squared(means, cov)
        interval = triangular_interval_optimum(2.**(count-1))
        print(f"{count:7d} {(count-1)*np.log(2):13.6f} "
              f"{means[-1]**2/cov[-1,-1]:10.6f} {average:11.6f} "
              f"{optimal:10.6f} {interval:12.6f} {gaussian_error(average):14.8f}")
    print(f"dyadic coefficient = {1/(np.log(2)*covariance_row_sum()):.12f}")
    print(f"dense-scale coefficient = {1/np.pi:.12f}")
    print("Fixed pre-event baseline=4 pulse widths, amplitude=1")
    print("after    linear_d2   quantum_error_lower   linear_error")
    for after in (4., 16., 64., 1024., np.inf):
        value = triangular_asymmetric_optimum(4., after)
        print(f"{after:7g} {value:11.7f} "
              f"{coherent_completion_error_bound(value):19.7f} {gaussian_error(value):14.7f}")
