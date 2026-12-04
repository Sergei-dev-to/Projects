"""Force/entropy identities and a fitted-force horizon-location audit."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.special import logsumexp

from matrix_fast_transfer import sector


def spectrum_and_slopes(r, coupling=1.0, cutoff=8, energy_shift_slope=0.0):
    if r <= 0 or coupling <= 0:
        raise ValueError("Positive separation and coupling required")
    data = sector(cutoff)
    free = np.diag(data["number"] + 2)
    hamiltonian = coupling * r * free + data["potential"] / (2 * r**2)
    derivative = coupling * free - data["potential"] / r**3
    energy, vectors = np.linalg.eigh(hamiltonian)
    slopes = np.einsum("ij,ij->j", vectors.conj(), derivative @ vectors).real
    return energy + energy_shift_slope * r, slopes + energy_shift_slope


def thermal_observables(r, temperature, coupling=1.0, cutoff=8, energy_shift_slope=0.0):
    if temperature <= 0:
        raise ValueError("Positive temperature required")
    energy, slopes = spectrum_and_slopes(r, coupling, cutoff, energy_shift_slope)
    log_probability = -energy / temperature - logsumexp(-energy / temperature)
    probability = np.exp(log_probability)
    mean_energy, mean_slope = probability @ energy, probability @ slopes
    covariance = probability @ ((energy - mean_energy) * (slopes - mean_slope))
    entropy_force = -covariance / temperature
    return {
        "internal_energy": float(mean_energy),
        "free_energy": float(-temperature * logsumexp(-energy / temperature)),
        "entropy": float(-probability @ log_probability),
        "mechanical_force": float(-mean_slope),
        "temperature_times_entropy_gradient": float(entropy_force),
        "internal_energy_gradient": float(mean_slope + entropy_force),
    }


def fitted_force_locations(c2, c3, temperature):
    if min(c2, c3, temperature) <= 0:
        raise ValueError("Positive coefficients and temperature required")
    zero = c3 * temperature / c2
    minimum = 1.5 * zero
    return {"zero_after_constant_subtraction": zero,
            "minimum": minimum,
            "minimum_to_zero_ratio": minimum / zero,
            "minimum_slope_vs_temperature": minimum / temperature}


def scan():
    rows = []
    for temperature in (0.1, 0.5, 1.0, 2.0):
        value = thermal_observables(4, temperature)
        fine = thermal_observables(4, temperature, cutoff=10)
        rows.append({"r": 4, "temperature": temperature, **value,
                     "cutoff_difference": {key: abs(value[key] - fine[key]) for key in value}})
    return {"scope": "Frozen transverse fast sector, not a reproduction of the six-mode numerical paper",
            "thermal_check": rows,
            "published_fit_coefficient_algebra": fitted_force_locations(10.56, 14.2, 1)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = json.dumps(scan(), indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)
