"""Mass-detuning control for the fixed-species spectral receiver family."""

import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

from gravitational_scattering_records import charge_packets
from scattering_resonant_records import (
    boost_constants, resonance, spectral_support_certificate, paired_packet,
    coherence_kernel,
)


def trial_mass_scale(receivers, spacing):
    denominator = np.pi - boost_constants()["cusp"] * receivers * spacing / 2
    if receivers < 1 or spacing < 0 or denominator <= 0:
        raise ValueError("Positive count and a sufficiently small nonnegative span are required")
    return float(np.sqrt(np.pi / denominator))


def ideal_distances(receivers, spacing, mass_scale=1.):
    if not isinstance(receivers, (int, np.integer)) or receivers < 1:
        raise ValueError("receivers must be a positive integer")
    if not np.isfinite(spacing) or spacing < 0 or not np.isfinite(mass_scale) or mass_scale <= 0:
        raise ValueError("Finite nonnegative spacing and positive mass scale are required")
    centers = spacing * (np.arange(receivers) - (receivers - 1) / 2)
    delta = centers[:, None] - centers[None, :]
    constants = boost_constants()
    if np.max(abs(delta)) >= constants["relative_boost_limit"]:
        raise ValueError("An additional rapidity ordering change is outside this formula")
    half_phase = np.pi * np.cosh(delta) - constants["cusp"] * abs(np.sinh(delta))
    neighbor = abs(np.cos(mass_scale ** 2 * half_phase))
    np.fill_diagonal(neighbor, 1.)
    source_half = (np.pi * np.cosh(centers) - constants["cusp"] * abs(np.sinh(centers))) / 2
    return abs(np.sin(mass_scale * source_half)) * np.prod(neighbor, axis=1)


def ideal_scan(receivers=247, spacing=3e-6):
    trial = trial_mass_scale(receivers, spacing)
    optimized = minimize_scalar(lambda m: -float(ideal_distances(receivers, spacing, m).min()),
                                bounds=(1., trial * 1.001), method="bounded",
                                options={"xatol": 1e-13})
    rows = []
    for name, scale in (("baseline", 1.), ("equalized_trial", trial),
                        ("bounded_numerical_search", float(optimized.x))):
        distances = ideal_distances(receivers, spacing, scale)
        rows.append({"choice": name, "mass_scale": scale,
                     "minimum": float(distances.min()), "maximum": float(distances.max()),
                     "argmin": int(distances.argmin())})
    return {"receivers": receivers, "spacing": spacing,
            "search_success": bool(optimized.success),
            "search_scope": "bounded scalar search, not a global optimum certificate",
            "readouts": rows}


def packet_target(width, receivers, target_index, mass_scale, charge_nodes=3):
    certificate = spectral_support_certificate(width, receivers)
    if not certificate["disjoint"] or not certificate["pair_ordering_valid"]:
        raise ValueError("Continuous spectral support gate failed")
    if not 0 <= target_index < receivers or mass_scale <= 0:
        raise ValueError("Valid target index and positive receiver mass required")
    parameters = resonance()
    centers = certificate["spacing"] * (np.arange(receivers) - (receivers - 1) / 2)
    def packet(mass, boost):
        return paired_packet(charge_packets(width ** 2, 2, 3.01, mass, boost,
                                            width ** 2, width, charge_nodes,
                                            angular_split=True, angle_centers=(0, np.pi)))
    source = packet(parameters["source_mass"], 0.)
    mass = parameters["receiver_mass"] * mass_scale
    target = packet(mass, centers[target_index])
    others = np.delete(centers, target_index)
    product = np.ones(len(target.weights), complex)
    for center in others:
        kernel = coherence_kernel(source, target, neighbor=packet(mass, center))
        product *= kernel["neighbor_response"]
    if receivers == 1:
        kernel = coherence_kernel(source, target)
    contrast = (kernel["source_response"][0] - kernel["source_response"][1]) / 2 * product
    a = boost_constants()["drift"]
    beta = np.pi / 2 + mass_scale * a / 2 * np.sinh(centers[target_index])
    beta += mass_scale ** 2 * a * np.sinh(centers[target_index] - others).sum()
    beta += (receivers - 1) * np.pi
    return {"width": width, "receivers": receivers, "target": target_index,
            "charge_nodes": charge_nodes, "mass_scale": mass_scale,
            "source_mass_unchanged": parameters["source_mass"],
            "constant_calibration_distance": float(abs(np.real(
                np.exp(-1j * beta) * np.dot(target.weights, contrast)))),
            "matched_distance": float(np.dot(target.weights, abs(contrast))),
            "ideal_distance": float(ideal_distances(receivers, certificate["spacing"], mass_scale)[target_index])}


def example():
    scale = trial_mass_scale(247, 3e-6)
    return {"classification": "intrinsic spectral record improvement; no spatial reader or novelty clearance",
            "ideal": [ideal_scan(n, 3 * w) for n, w in ((11, 1e-4), (53, 1e-5), (247, 1e-6))],
            "normalizable": [packet_target(1e-6, 247, j, scale) for j in (0, 61, 123)],
            "refinement": packet_target(1e-6, 247, 0, scale, charge_nodes=5)}


if __name__ == "__main__":
    result = example()
    Path(__file__).with_name("scattering_mode_detuning_results.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="ascii")
    print(json.dumps(result, indent=2))
