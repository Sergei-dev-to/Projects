"""Operational readout controls, not an exact combined relativistic detector.

The rank-one collision is the known nonrelativistic three-body contact
S-matrix on an energy shell. See SCATTERING_READOUT_AUDIT.md for its scope.
"""

import json
from pathlib import Path

import numpy as np

from gravitational_scattering_records import (
    charge_packets, charge_preserving_record_states, record_example, trace_distance,
)


def controlled_memory_output(carrier, memory, phases):
    """Trace a carrier after a momentum-diagonal joint unitary."""
    phases = np.asarray(phases)
    if phases.shape != (len(carrier), len(memory)):
        raise ValueError("One phase is required per joint basis configuration")
    result = np.zeros_like(memory, dtype=complex)
    for probability, phase_row in zip(np.diag(carrier).real, phases):
        rotation = np.exp(1j * phase_row)
        result += probability * rotation[:, None] * memory * rotation.conj()[None, :]
    return result


def rank_one_unitary(mode, eigenphase):
    mode = np.asarray(mode, dtype=complex)
    if not np.isclose(np.vdot(mode, mode), 1):
        raise ValueError("The scattering mode must be normalized")
    return np.eye(len(mode)) + np.expm1(1j * eigenphase) * np.outer(mode, mode.conj())


def scattered_probabilities(state, mode, eigenphase):
    """Diagonal of S rho S^dagger, evaluated without dense matrix products."""
    mode = np.asarray(mode, dtype=complex)
    u = np.expm1(1j * eigenphase)
    rho_mode = state @ mode
    weight = np.vdot(mode, rho_mode).real
    return (np.diag(state).real + 2 * np.real(u * mode * rho_mode.conj())
            + abs(u) ** 2 * abs(mode) ** 2 * weight)


def population_distance(states, mode, eigenphase):
    probabilities = [scattered_probabilities(state, mode, eigenphase) for state in states]
    return float(np.abs(probabilities[0] - probabilities[1]).sum() / 2)


def contact_support_mode(half_width, nodes):
    """Uniform angular contact mode on two windows plus their complement.

    The complement is represented by one exact uniform mode, since the
    incident state vanishes there and rank-one scattering populates only it.
    """
    if not 0 < half_width < np.pi / 4 or nodes < 1:
        raise ValueError("Require disjoint positive-width packets and positive node count")
    _, weights = np.polynomial.legendre.leggauss(nodes)
    inside = np.sqrt(np.tile(half_width * weights / (2 * np.pi), 2))
    return np.append(inside, np.sqrt(1 - np.vdot(inside, inside).real))


def contact_readout_bound(support_weight, eigenphase=np.pi):
    """Bound for equal-diagonal states supported on a common incident region."""
    if not 0 <= support_weight <= 1:
        raise ValueError("Support weight must be a probability")
    magnitude = abs(np.expm1(1j * eigenphase))
    return min(1.0, (2 * magnitude + magnitude ** 2) * support_weight)


def active_mode_readout_bound(concentration, operator_tail=0.0):
    """Population-distance bound for a unitary acting on an active subspace.

    concentration=||P_incident Q_active||^2. operator_tail bounds the norm
    difference between the physical unitary and its active-mode approximation.
    """
    if not 0 <= concentration <= 1 or operator_tail < 0:
        raise ValueError("Concentration must be a probability and tail nonnegative")
    return min(1.0, 8 * concentration + 2 * operator_tail)


def angular_concentration_matrix(half_width, max_mode, centers=(np.pi / 2, np.pi)):
    """Exact Q P_windows Q for Fourier modes -max_mode,...,+max_mode."""
    if half_width <= 0 or max_mode < 0 or int(max_mode) != max_mode:
        raise ValueError("Width must be positive and max_mode a nonnegative integer")
    centers = np.asarray(centers, dtype=float)
    if any(min(abs(a - b) % (2 * np.pi), 2 * np.pi - abs(a - b) % (2 * np.pi))
           <= 2 * half_width for i, a in enumerate(centers) for b in centers[:i]):
        raise ValueError("Angular support windows must not overlap")
    differences = np.arange(-max_mode, max_mode + 1)[:, None] - np.arange(-max_mode, max_mode + 1)[None, :]
    kernel = half_width / np.pi * np.sinc(differences * half_width / np.pi)
    return kernel * sum(np.exp(1j * differences * center) for center in centers)


def ideal_pair_readout(half_width, eigenphase=np.pi, relative_phase=0.0):
    """Exact three-mode result for two opposite-phase uniform packets."""
    f = half_width / np.pi
    if not 0 < f < .25:
        raise ValueError("Packets must fit in the specified disjoint angular windows")
    mode = np.sqrt([f, f, 1 - 2 * f])
    plus = np.array([1, np.exp(1j * relative_phase), 0]) / np.sqrt(2)
    minus = np.array([1, -np.exp(1j * relative_phase), 0]) / np.sqrt(2)
    states = [np.outer(vector, vector.conj()) for vector in (plus, minus)]
    return population_distance(states, mode, eigenphase)


def ideal_pair_formula(half_width, eigenphase, relative_phase):
    f = half_width / np.pi
    a = abs(np.expm1(1j * eigenphase)) ** 2 * f * (1 - 2 * f) * np.cos(relative_phase)
    b = 2 * f * np.sin(eigenphase) * np.sin(relative_phase)
    return float(abs(a) + max(abs(a), abs(b)))


def contact_benchmark(states, half_width, phase_samples=129):
    """Optimistic contact readout with source-independent phase preparation.

    Calibrate a diagonal phase profile using the known first hypothesis,
    not the realized outcome. The benchmark scans the remaining branch
    phase and contact eigenphase. It is not a claimed global optimum.
    """
    dimension = len(states[0])
    if dimension % 2:
        raise ValueError("Expected two equal-size angular quadrature windows")
    mode = contact_support_mode(half_width, dimension // 2)
    _, eigenvectors = np.linalg.eigh(states[0])
    reference = eigenvectors[:, -1]
    calibration = np.exp(-1j * np.angle(reference))
    calibrated = [calibration[:, None] * rho * calibration.conj()[None, :] for rho in states]
    best = {"population_distance": -1.0}
    for beta in np.linspace(0, 2 * np.pi, 33):
        rotation = np.ones(dimension, dtype=complex)
        rotation[dimension // 2:] = np.exp(1j * beta)
        rotated = [np.pad(rotation[:, None] * rho * rotation.conj()[None, :], ((0, 1), (0, 1)))
                   for rho in calibrated]
        for scattering_phase in np.linspace(0, 2 * np.pi, phase_samples):
            distance = population_distance(rotated, mode, scattering_phase)
            if distance > best["population_distance"]:
                best = {"population_distance": distance,
                        "preparation_relative_phase": float(beta),
                        "contact_eigenphase": float(scattering_phase)}
    best.update({"unrestricted_internal_distance": trace_distance(*states),
                 "support_weight": float(2 * half_width / np.pi),
                 "all_phase_contact_upper_bound": contact_readout_bound(2 * half_width / np.pi),
                 "equal_prior_population_error": (1 - best["population_distance"]) / 2})
    return best


def run_examples():
    ideal = record_example()
    source = charge_packets(.001, 17, 5, 1, 0, .0001, .0001, 3)
    results = []
    for mass, boost in zip(ideal["observer_particle_masses"], (0, .8670147264905651, 1.3169578969248166)):
        observer = charge_packets(.001, 17, 3.01, mass, boost, .0001, .0001, 3)
        states = charge_preserving_record_states(source, observer)
        results.append(contact_benchmark(states, .001))
    mode_controls = []
    for cutoff in (0, 10, 50, 100, 175, 250):
        gram = angular_concentration_matrix(.001, cutoff)
        concentration = float(np.linalg.eigvalsh(gram)[-1])
        mode_controls.append({"max_angular_mode": cutoff, "active_modes": 2 * cutoff + 1,
                              "concentration": concentration,
                              "record_upper_bound": active_mode_readout_bound(concentration)})
    return {
        "classification": "NR contact-readout benchmark and channel bound, not a full dressed apparatus",
        "normalizable_packet_readouts": results,
        "active_angular_mode_controls": mode_controls,
        "ideal_width_controls": [
            {"half_width": width, "contact_distance": ideal_pair_readout(width),
             "closed_formula": float(8 * width / np.pi * (1 - 2 * width / np.pi)),
             "all_state_bound": contact_readout_bound(2 * width / np.pi)}
            for width in (.0001, .001, .01, .1)
        ],
    }


if __name__ == "__main__":
    result = run_examples()
    Path(__file__).with_name("scattering_readout_results.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="ascii")
    print(json.dumps(result, indent=2))
