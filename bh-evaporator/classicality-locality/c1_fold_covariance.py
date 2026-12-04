"""Exact finite-sea calibration of the Das-Mathur coherent-pulse correlator."""

from functools import lru_cache
import json

import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.special import gammaln, jv


def bessel_g(p, time, hbar, amplitude=0.5, harmonic=1):
    """L=2*pi. Return published connected G and a rigorous series-tail bound."""
    if p < 1 or int(p) != p or harmonic < 1 or int(harmonic) != harmonic:
        raise ValueError("Positive integer mode and harmonic required")
    if hbar <= 0 or not np.isfinite([time, hbar, amplitude]).all():
        raise ValueError("Finite parameters and positive hbar required")
    x = abs(4 * amplitude / hbar * np.sin(hbar * p * harmonic * time / 2))
    if x == 0:
        return 0.0, 0.0
    first = p // harmonic + 1
    stop = max(first + 20, int(np.ceil(2 * x)) + 40)
    s = np.arange(first, stop + 1)
    result = np.sum((harmonic * s - p) * jv(s, x)**2)
    # Absolute Bessel series: |J_s(x)| <= (x/2)^s/s! exp(x^2/(4(s+1))).
    k = stop + 1
    weight = harmonic * k - p
    log_bound = np.log(weight) + 2 * k * np.log(x / 2) - 2 * gammaln(k + 1) + x*x / (2 * (k + 1))
    ratio = ((x / (2 * (k + 1)))**2 * (weight + harmonic) / weight)
    bound = np.exp(log_bound) / (1 - ratio)
    return float(result), float(bound)


@lru_cache(maxsize=12)
def prepared_orbitals(cutoff, hbar, amplitude=0.5, harmonic=1):
    """A unitary density displacement, with a filled lower boundary, not a ring."""
    if cutoff < harmonic + 1 or hbar <= 0:
        raise ValueError("Larger cutoff and positive hbar required")
    size = 2 * cutoff + 1
    raising = np.diag(np.ones(size - harmonic), -harmonic)
    generator = amplitude / hbar * (raising - raising.T)
    orbitals = expm(generator)[:, :cutoff + 1]
    orbitals.flags.writeable = False
    return orbitals


def correlation(cutoff, hbar, time, amplitude=0.5, harmonic=1):
    modes = np.arange(-cutoff, cutoff + 1)
    orbitals = prepared_orbitals(cutoff, hbar, amplitude, harmonic)
    evolved = np.exp(-0.5j * hbar * modes**2 * time)[:, None] * orbitals
    return evolved @ evolved.conj().T


def current(size, p):
    if int(p) != p or abs(p) >= size:
        raise ValueError("Integer shift smaller than matrix size required")
    return np.diag(np.ones(size - abs(p)), int(p)).astype(complex)


def connected(correlation_matrix, a, b):
    c = correlation_matrix
    return np.trace(c @ a @ (np.eye(len(c)) - c) @ b)


def mode_g(c, p):
    lower = current(len(c), p)
    return float(connected(c, lower.conj().T, lower).real)


def quadrature_covariance(c, modes, hbar=1.0):
    operators = []
    for p in modes:
        lower = current(len(c), p)
        operators.extend([hbar * (lower + lower.conj().T) / np.sqrt(2),
                          hbar * (lower - lower.conj().T) / (1j * np.sqrt(2))])
    complement = np.eye(len(c)) - c
    left = [c @ a @ complement for a in operators]
    cov = np.array([[np.einsum("ij,ji->", a, b).real for b in operators] for a in left])
    return (cov + cov.T) / 2


def covariance_trace_bound(modes, time, hbar, amplitude=0.5, harmonic=1):
    """Infinite-sea bound, valid on either side of folding at fixed time."""
    return hbar**2 * (1 + 2 * abs(amplitude) * harmonic**2 * abs(time)) * sum(modes)


def spatially_averaged_noise(time, hbar, resolution, max_mode, amplitude=0.5, harmonic=1):
    """Truncated Gaussian-filtered beta=2*pi*hbar*alpha variance on L=2*pi.

    Spatial averaging removes cross-mode terms exactly. It does not assert
    that a detector at a particular point has diagonal mode covariance.
    """
    if resolution < 0 or max_mode < 1 or int(max_mode) != max_mode:
        raise ValueError("Nonnegative resolution and positive integer cutoff required")
    modes = np.arange(1, max_mode + 1)
    weights2 = np.exp(-(resolution * modes)**2)
    values = np.array([bessel_g(int(p), time, hbar, amplitude, harmonic) for p in modes])
    excess = 2 * hbar**2 * np.dot(weights2, values[:, 0])
    vacuum = hbar**2 * np.dot(weights2, modes)
    tail = 2 * hbar**2 * np.dot(weights2, values[:, 1])
    return {"excess": float(excess), "vacuum": float(vacuum),
            "total": float(excess + vacuum), "bessel_tail_bound": float(tail)}


def fine_resolution_excess_limit(time, kappa=1.0, amplitude=0.5, harmonic=1):
    """Continuum Bessel-distribution limit for resolution=kappa*hbar."""
    if kappa <= 0 or amplitude <= 0 or harmonic < 1:
        raise ValueError("Positive kappa/amplitude and harmonic required")
    maximum = 4 * amplitude * harmonic
    def integrand(q):
        a = maximum * abs(np.sin(harmonic*q*time/2))
        if a <= q:
            return 0.0
        return (2 / np.pi * np.exp(-(kappa*q)**2)
                * (np.sqrt(a*a-q*q) - q*np.arccos(q/a)))
    result, error = quad(integrand, 0, maximum, epsabs=2e-11, epsrel=2e-10,
                         points=np.linspace(0, maximum, max(20, int(abs(time)*maximum*harmonic*4))),
                         limit=500)
    return float(result), float(error)


if __name__ == "__main__":
    rows = []
    for hbar in (0.2, 0.1, 0.05):
        cutoff = int(np.ceil(4 / hbar)) + 25
        for time in (0.5, 1.5, 3.0):
            c = correlation(cutoff, hbar, time)
            cov = quadrature_covariance(c, [1, 2, 3], hbar)
            rows.append({"hbar": hbar, "time": time, "cutoff": cutoff,
                         "G3_slater": mode_g(c, 3),
                         "G3_bessel": bessel_g(3, time, hbar)[0],
                         "covariance_trace": float(np.trace(cov)),
                         "max_covariance_eigenvalue": float(np.linalg.eigvalsh(cov)[-1])})
    print(json.dumps(rows, indent=2))
