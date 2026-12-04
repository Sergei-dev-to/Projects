"""Replica-diagonal large-N q=4 saddle and thermal triangle diagnostic.

This solves the standard SYK Schwinger-Dyson equations. The triangle is
the factorized correlator kernel for a specified subleading coupling
invariant, not the full finite-N thermal information or an upper bound.
"""

import numpy as np
import argparse
import json
from pathlib import Path


def fermion_forward(values, beta):
    count = len(values)
    n = np.fft.fftfreq(count)*count
    j = np.arange(count)
    return beta*np.fft.ifft(values*np.exp(1j*np.pi*(j+0.5)/count))*np.exp(1j*np.pi*n/count)


def fermion_inverse(values, beta):
    count = len(values)
    n = np.fft.fftfreq(count)*count
    j = np.arange(count)
    return np.fft.fft(values*np.exp(-1j*np.pi*n/count))/beta*np.exp(-1j*np.pi*(j+0.5)/count)


def triangle_kernel(periodic_values, beta):
    """Integral f(t) f(u) f(t-u) for real even periodic f on midpoints."""
    count = len(periodic_values)
    n = np.fft.fftfreq(count)*count
    modes = beta*np.fft.ifft(periodic_values)*np.exp(1j*np.pi*n/count)
    return float(np.sum(modes**3).real/beta)


def conformal_triangle(beta, cutoff, coupling=1.0):
    """Conformal triangle with every circular time separation >= cutoff.

    The cutoff is a fixed time, not a fixed fraction of the thermal circle.
    This is an analytic IR control, not a substitute for the full saddle.
    """
    angle = np.pi*cutoff/beta
    if not 0 < angle < np.pi/3 or coupling <= 0:
        raise ValueError("Require 0 < cutoff < beta/3 and positive coupling")
    coefficient = 2/(np.sqrt(np.pi)*coupling)
    integral = 12/np.tan(angle)*np.log(2*np.cos(angle))-4*np.pi+12*angle
    return float(coefficient**3*np.pi/beta*integral)


def solve(beta, count=4096, coupling=1.0, mixing=0.1, tolerance=1e-12, max_steps=20000):
    if beta <= 0 or count < 16 or count % 2 or coupling <= 0 or not 0 < mixing <= 1:
        raise ValueError("Positive beta/coupling, even count >= 16, and 0 < mixing <= 1 required")
    n = np.fft.fftfreq(count)*count
    omega = (2*n+1)*np.pi/beta
    free = 1/(-1j*omega)
    g = np.full(count, 0.5)
    for step in range(max_steps):
        sigma = fermion_forward(coupling**2*g**3, beta)
        updated = 0.5+fermion_inverse(1/(-1j*omega-sigma)-free, beta).real
        updated = (updated+updated[::-1])/2
        residual = np.max(abs(updated-g))
        if residual < tolerance:
            break
        g = (1-mixing)*g+mixing*updated
    else:
        raise RuntimeError(f"Saddle did not converge: residual {residual}")
    g = updated
    normalized = 2*g
    return dict(beta=beta, count=count, iterations=step+1, residual=float(residual),
                energy_density=float(-coupling**2*beta*np.mean(g**4)/4),
                k2=float(beta*np.mean(normalized**4)),
                k3=triangle_kernel(normalized**2, beta), g=g)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("syk_kernel_results.json"))
    args = parser.parse_args()
    rows = []
    for beta in (8, 16, 32, 64, 128, 256, 512):
        for density in (64, 128, 256):
            result = solve(beta, max(2048, beta*density))
            result.pop("g")
            rows.append(result)
            print(f"beta={beta} grid={result['count']} E/N={result['energy_density']:.10f} K3={result['k3']:.10f}", flush=True)
    args.output.write_text(json.dumps({"status": "replica-diagonal saddle kernel only", "rows": rows}, indent=2), encoding="ascii")
