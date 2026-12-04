"""Intrinsic angular-action readout of the existing JT packet records.

The four outcomes are J modulo 4, not a two-state optimal measurement.
This specifies a relational asymptotic observable, not a detector apparatus.
"""

import json
from pathlib import Path

import numpy as np

from gravitational_scattering_records import (
    angular_configuration, charge_packets, charge_preserving_record_states,
    phase, record_example, trace_distance,
)


def shell_tangent(angle, ratio=5.0, mass=1.0, boost=0.0):
    """Analytic internal momentum tangent, including implicit shell radius."""
    config = angular_configuration(angle, ratio, mass)
    p = config.momenta()[:, 1] / mass
    directions = np.cos(angle + 2 * np.pi * np.arange(3) / 3)
    derivative = -np.sin(angle + 2 * np.pi * np.arange(3) / 3)
    radius = float(np.dot(p, directions) / np.dot(directions, directions))
    velocities = p / np.sqrt(1 + p * p)
    radius_derivative = -radius * np.dot(velocities, derivative) / np.dot(velocities, directions)
    tangent = mass * (radius_derivative * directions + radius * derivative)
    return (np.cosh(boost) + np.sinh(boost) * velocities) * tangent


def quarter_turn_probabilities(state):
    """Exact spectral probabilities for J mod 4 on two equal-shape windows.

    Window centers are pi/2 and pi, with half-width < pi/4. Matching
    quadrature nodes have identical offsets and integration weights.
    Translation by pi has disjoint support; the pi/2 overlap is the sum
    of cross-window density-matrix diagonal entries.
    """
    state = np.asarray(state)
    if state.ndim != 2 or state.shape[0] != state.shape[1] or state.shape[0] % 2:
        raise ValueError("Expected a square two-window density matrix")
    n = state.shape[0] // 2
    overlap = np.trace(state[n:, :n])
    phases = np.exp(-1j * np.pi * np.arange(4) / 2)
    return (np.trace(state).real + 2 * np.real(phases * overlap)) / 4


def direct_quarter_turn_overlaps(source_packets, observer_packets, ell_squared=1.0):
    """Independent full-sinh phase integral, without a density-matrix grid."""
    result = np.zeros(2, dtype=complex)
    sources = []
    for branch in (0, 1):
        configurations, weights = [], []
        for (configs, amplitudes), weight in source_packets:
            n = len(configs) // 2
            configurations.extend(configs[branch * n:(branch + 1) * n])
            weights.extend(2 * weight * abs(amplitudes[branch * n:(branch + 1) * n]) ** 2)
        sources.append((np.array([c.masses for c in configurations]),
                        np.array([c.rapidities for c in configurations]), np.array(weights)))
    for (configs, amplitudes), weight in observer_packets:
        n = len(configs) // 2
        masses = np.array([c.masses for c in configs])
        rapidities = np.array([c.rapidities for c in configs])
        self_phases = np.array([phase(c, ell_squared) for c in configs])
        self_difference = self_phases[n:] - self_phases[:n]
        pair_weights = amplitudes[n:] * amplitudes[:n].conj()
        for branch, (ms, ys, ws) in enumerate(sources):
            cross = ell_squared / 2 * np.sum(
                ms[:, None, :, None] * masses[None, :, None, :]
                * abs(np.sinh(ys[:, None, :, None] - rapidities[None, :, None, :])), axis=(2, 3))
            differences = cross[:, n:] - cross[:, :n] + self_difference[None, :]
            result[branch] += weight * np.sum(ws[:, None] * pair_weights[None, :] * np.exp(1j * differences))
    return result


def self_phase_scales(ratio, mass, angle_width, ratio_width, ell_squared=1.0):
    """Exact center gap/slope and cusp coefficient; linearized visibility."""
    r = ratio
    if r <= 3 or min(mass, angle_width, ratio_width, ell_squared) < 0:
        raise ValueError("Need r>3 and nonnegative parameters")
    a = (r + 1) ** 1.5 * np.sqrt(r - 3)
    b = np.sqrt((r - 3) * (r + 3) * (r - 1) * (r + 1))
    scale = ell_squared * mass * mass / 4
    gap = scale * (b - a)
    slope = scale / 2 * (b * sum(1 / (r + shift) for shift in (-3, 3, -1, 1))
                         - a * (1 / (r - 3) + 3 / (r + 1)))
    q = b / (4 * r)
    cusp = ell_squared * mass * mass * np.sqrt(3) * q / np.sqrt(1 + q * q)
    energy_scale = slope * ratio_width
    angle_scale = cusp * angle_width / 2
    visibility = (np.exp(1j * angle_scale) * np.sinc(angle_scale / np.pi)
                  * np.sinc(energy_scale / np.pi))
    return {"center_gap": float(gap), "ratio_slope": float(slope),
            "angle_cusp": float(cusp), "energy_phase_half_width": float(energy_scale),
            "angular_phase_half_width": float(angle_scale),
            "linearized_visibility_magnitude": float(abs(visibility))}


def shape_example(angle_width=.001, angle_nodes=9, charge_nodes=9,
                  source_charge_nodes=3, check_dense=False):
    ideal = record_example()
    source = charge_packets(angle_width, angle_nodes, 5, 1, 0, .0001, .0001, source_charge_nodes)
    boosts = (0, np.arcsinh(2 * np.sqrt(6) / 5), np.arcsinh(np.sqrt(3)))
    rows = []
    for mass, boost in zip(ideal["observer_particle_masses"], boosts):
        observer = charge_packets(angle_width, angle_nodes, 3.01, mass, boost,
                                  .0001, .0001, charge_nodes, angular_split=True)
        overlaps = direct_quarter_turn_overlaps(source, observer)
        phases = np.exp(-1j * np.pi * np.arange(4) / 2)
        probabilities = (1 + 2 * np.real(overlaps[:, None] * phases[None, :])) / 4
        distance = float(abs(probabilities[0] - probabilities[1]).sum() / 2)
        row = {
            "particle_mass": mass,
            "conditional_probabilities": probabilities.tolist(),
            "distance": distance,
            "equal_prior_error": (1 - distance) / 2,
            "cross_window_overlaps": [[float(z.real), float(z.imag)] for z in overlaps],
            "self_phase_scales": self_phase_scales(3.01, mass, angle_width, .0001),
        }
        if check_dense:
            states = charge_preserving_record_states(source, observer, include_self=True)
            dense = np.array([quarter_turn_probabilities(state) for state in states])
            row["direct_dense_probability_difference"] = float(abs(dense - probabilities).max())
            row["abstract_distance_with_self"] = trace_distance(*states)
        rows.append(row)
    return {
        "classification": "intrinsic asymptotic J mod 4 observable; no apparatus or emergent spacetime",
        "angle_width": angle_width,
        "angle_nodes": angle_nodes,
        "charge_nodes": charge_nodes,
        "source_charge_nodes": source_charge_nodes,
        "observer_angle_split_at_center": True,
        "self_phase_retained": True,
        "observers": rows,
    }


if __name__ == "__main__":
    result = {"baseline": shape_example(check_dense=True),
              "refined": shape_example(angle_nodes=17, charge_nodes=13, source_charge_nodes=5),
              "fine": shape_example(angle_nodes=33, charge_nodes=17, source_charge_nodes=7)}
    path = Path(__file__).with_name("scattering_shape_results.json")
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
