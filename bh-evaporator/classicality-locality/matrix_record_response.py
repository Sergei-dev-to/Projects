"""Conditional matrix-link vacuum information and radial response.

This is a Gaussian, fixed-eigenframe sector, not full gauged matrix dynamics.
Units: hbar = 1, oscillator Hamiltonian (p^2 + omega^2 y^2)/2.
Each complex link comprises two real oscillators. See MATRIX_RECORD_RESPONSE.md.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.special import gammainc, gammaincc


def link_coefficients(r, mass=1.0, coupling=1.0):
    r = np.asarray(r, dtype=float)
    if mass < 0 or coupling <= 0:
        raise ValueError("Require mass >= 0 and coupling > 0")
    omega = np.hypot(mass, coupling * r)
    if np.any(omega == 0):
        raise ValueError("The gapless oscillator has no normalized vacuum")
    derivative = coupling**2 * r / omega
    metric = derivative**2 / (4 * omega**2)
    return {
        "omega": omega,
        "metric": metric,
        "inertia": metric / omega,
        "stiffness": coupling**2 * mass**2 / omega**3,
    }


def vacuum_log_fidelity(omega0, omega1):
    """Log squared overlap per complex oscillator, stable near equality."""
    a, b = np.broadcast_arrays(np.asarray(omega0, float), np.asarray(omega1, float))
    if np.any(a <= 0) or np.any(b <= 0):
        raise ValueError("Frequencies must be positive")
    contrast = (a - b) / (a + b)
    with np.errstate(divide="ignore"):
        return np.log1p(-contrast**2)


def helstrom_error(log_fidelity):
    if np.any(np.asarray(log_fidelity) > 0):
        raise ValueError("Log fidelity cannot be positive")
    return 0.5 * (1 - np.sqrt(-np.expm1(log_fidelity)))


def radial_readout_error(omega0, omega1, copies=1):
    """Error from sum of squared radii of identically prepared complex modes.

    In this normalization omega * radius_squared is Exp(1). This readout is
    invariant under the residual link U(1), not independent of the X frame.
    """
    if copies < 1 or int(copies) != copies or min(omega0, omega1) <= 0:
        raise ValueError("Positive frequencies and a positive integer copy count required")
    low, high = sorted((omega0, omega1))
    if low == high:
        return 0.5
    threshold = copies * np.log1p((high - low) / low) / (high - low)
    return 0.5 * (gammainc(copies, low * threshold)
                  + gammaincc(copies, high * threshold))


def laplacian(x, coefficient, mass=1.0, coupling=1.0):
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or len(x) < 2 or len(np.unique(x)) != len(x):
        raise ValueError("Supply at least two distinct eigenvalues")
    i, j = np.triu_indices(len(x), 1)
    weights = link_coefficients(x[i] - x[j], mass, coupling)[coefficient]
    result = np.zeros((len(x), len(x)))
    result[i, j] = result[j, i] = -weights
    np.fill_diagonal(result, -result.sum(axis=1))
    return result


def configuration_log_fidelity(x0, x1, mass=1.0, coupling=1.0):
    x0, x1 = np.asarray(x0, float), np.asarray(x1, float)
    if x0.shape != x1.shape or x0.ndim != 1:
        raise ValueError("Configurations must have matching one-dimensional shape")
    i, j = np.triu_indices(len(x0), 1)
    w0 = link_coefficients(x0[i] - x0[j], mass, coupling)["omega"]
    w1 = link_coefficients(x1[i] - x1[j], mass, coupling)["omega"]
    return float(vacuum_log_fidelity(w0, w1).sum())


def retarded_kernel(r, frequency, mass=1.0, coupling=1.0):
    """Radial force kernel; complex frequency with positive imaginary part is retarded."""
    omega = link_coefficients(r, mass, coupling)["omega"]
    derivative = coupling**2 * np.asarray(r) / omega
    return coupling**2 / omega - 4 * omega * derivative**2 / (4 * omega**2 - np.asarray(frequency)**2)


def fock_spectral_check(r, mass=1.0, coupling=1.0, cutoff=8):
    """Independent oscillator matrix-element calculation, one real mode doubled."""
    if cutoff < 4:
        raise ValueError("At least four Fock states are needed")
    omega = float(link_coefficients(r, mass, coupling)["omega"])
    annihilation = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
    position = (annihilation + annihilation.T) / np.sqrt(2 * omega)
    perturbation = coupling**2 * r * (position @ position)
    gaps = omega * np.arange(1, cutoff)
    strengths = 2 * np.abs(perturbation[1:, 0])**2
    return {
        "metric": float(np.sum(strengths / gaps**2)),
        "inertia": float(2 * np.sum(strengths / gaps**3)),
        "stiffness": float(2 * coupling**2 * (position @ position)[0, 0]
                           - 2 * np.sum(strengths / gaps)),
    }


def bulk_symbol(k, coefficient, mass=1.0, coupling=1.0, spacing=1.0, cutoff=100000):
    """Truncated infinite-line kernel at x_j = j * spacing, dimensionless k.

    This is not a solved equilibrium or a claimed dispersion relation.
    """
    if spacing <= 0 or cutoff < 1:
        raise ValueError("Positive spacing and cutoff required")
    n = np.arange(1, cutoff + 1, dtype=float)
    weights = link_coefficients(spacing * n, mass, coupling)[coefficient]
    return float(4 * np.dot(np.sin(0.5 * k * n)**2, weights))


def scan():
    rows = []
    for k in (0.1, 0.03, 0.01, 0.003):
        row = {"k": k}
        for mass in (0.0, 1.0):
            for kind in ("metric", "inertia", "stiffness"):
                value = bulk_symbol(k, kind, mass=mass)
                fine = bulk_symbol(k, kind, mass=mass, cutoff=200000)
                row[f"m{mass:g}_{kind}"] = fine
                row[f"m{mass:g}_{kind}_cutoff_difference"] = abs(value - fine)
        row["massless_metric_exact"] = np.pi * abs(k) / 4 - k**2 / 8
        row["massless_inertia_asymptotic"] = k**2 / 4 * (-np.log(abs(k)) + 1.5)
        rows.append(row)
    return {
        "scope": "Gaussian radial sector; no gauge-complete public-record or causal-emergence claim",
        "bulk_symbols": rows,
        "single_link": [{"r": r, **{key: float(value) for key, value in link_coefficients(r).items()}}
                        for r in (1, 3, 10, 30)],
        "readout": [{"copies": count,
                     "quantum_error": float(helstrom_error(count * vacuum_log_fidelity(1, 2))),
                     "radial_error": float(radial_readout_error(1, 2, count))}
                    for count in (1, 4, 16, 64)],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = json.dumps(scan(), indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)
