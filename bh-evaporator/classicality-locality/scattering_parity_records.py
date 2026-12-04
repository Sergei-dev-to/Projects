"""Parity-protected intrinsic records in the existing massive flat-JT model.

The observable is internal COM parity, exp(i*pi*J), in each charge fiber.
No self-phase compensation and no physical detector implementation assumed.
"""

import json
from pathlib import Path

import numpy as np

from gravitational_scattering_records import (
    angular_configuration, balanced_triple, charge_packets, controlled_phase,
    phase_matrix, record_distances, charge_preserving_record_states,
)
from scattering_shape_records import direct_quarter_turn_overlaps


def parity_fragment(ratio=3.01, mass=1.0, boost=0.0):
    return tuple(angular_configuration(angle, ratio, mass, boost) for angle in (0, np.pi))


def parity_probabilities(state):
    n = len(state) // 2
    expectation = 2 * np.trace(state[n:, :n]).real
    return np.array([1 + expectation, 1 - expectation]) / 2


def parity_example(width=.001, nodes=9, charge_nodes=3, check_dense=True):
    source_ideal = balanced_triple()
    boosts = np.array([0, np.arcsinh(2 * np.sqrt(6) / 5), np.arcsinh(np.sqrt(3))]) + .04
    masses = [np.pi / abs(controlled_phase(source_ideal, parity_fragment(boost=b))) for b in boosts]
    fragments = [source_ideal] + [parity_fragment(mass=m, boost=b) for m, b in zip(masses, boosts)]
    source = charge_packets(width, nodes, 5, 1, 0, .0001, .0001, charge_nodes)
    rows = []
    for mass, boost in zip(masses, boosts):
        observer = charge_packets(width, nodes, 3.01, mass, boost, .0001, .0001,
                                  charge_nodes, angular_split=True, angle_centers=(0, np.pi))
        overlaps = direct_quarter_turn_overlaps(source, observer)
        expectations = 2 * overlaps.real
        probabilities = np.column_stack(((1 + expectations) / 2, (1 - expectations) / 2))
        distance = float(abs(probabilities[0] - probabilities[1]).sum() / 2)
        row = {"mass_per_particle": mass, "boost": float(boost),
               "probabilities": probabilities.tolist(), "distance": distance,
               "equal_prior_error": (1 - distance) / 2}
        if check_dense:
            states = charge_preserving_record_states(source, observer, include_self=True)
            row["direct_dense_probability_difference"] = float(abs(
                probabilities - np.array([parity_probabilities(state) for state in states])).max())
        rows.append(row)
    # This continuous hull bound includes all charge and internal-angle support.
    half_span = np.arccosh(3.01 + .0001 - 2)
    hulls = [(float(b - .0001 - half_span), float(b + .0001 + half_span)) for b in boosts]
    theta = phase_matrix(fragments)
    return {"classification": "intrinsic parity records; asymptotic access, not a localized apparatus",
            "width": width, "nodes": nodes, "charge_nodes": charge_nodes,
            "self_phase_compensated": False, "controlled_phase_matrix": theta.tolist(),
            "ideal_abstract_distances": record_distances(theta).tolist(),
            "continuous_observer_hulls": hulls, "observers": rows}


if __name__ == "__main__":
    result = {"baseline": parity_example(),
              "refined": parity_example(nodes=17, charge_nodes=5)}
    Path(__file__).with_name("scattering_parity_results.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
