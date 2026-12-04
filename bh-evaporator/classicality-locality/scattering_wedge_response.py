"""Check the opposite-wedge commutator using untruncated occupation states.

This finite-mode check verifies the twisted oscillator identity, not continuum
locality. The continuum commutator is a function of total four-momentum.
"""

import json
from pathlib import Path

import numpy as np

from gravitational_scattering_records import angular_configuration, charge_packets, packet_out_state


def wedge(p, q, kappa):
    """p Q q = kappa * (p_space q_energy - p_energy q_space)."""
    return kappa * (p[1] * q[0] - p[0] * q[1])


def apply_field(state, momenta, coefficients, kappa, orientation):
    """Act on a sparse occupation vector without a Fock-number cutoff."""
    if orientation not in (-1, 1):
        raise ValueError("orientation must be +1 or -1")
    result = {}
    for occupation, amplitude in state.items():
        total = np.asarray(occupation) @ momenta
        for i, (p, coefficient) in enumerate(zip(momenta, coefficients)):
            twist = np.exp(.5j * orientation * wedge(p, total, kappa))
            raised = list(occupation)
            raised[i] += 1
            key = tuple(raised)
            result[key] = result.get(key, 0j) + amplitude * coefficient * twist.conjugate() * np.sqrt(raised[i])
            if occupation[i]:
                lowered = list(occupation)
                lowered[i] -= 1
                key = tuple(lowered)
                result[key] = result.get(key, 0j) + amplitude * coefficient.conjugate() * twist * np.sqrt(occupation[i])
    return result


def direct_commutator(state, momenta, f, g, kappa):
    fg = apply_field(apply_field(state, momenta, g, kappa, -1), momenta, f, kappa, 1)
    gf = apply_field(apply_field(state, momenta, f, kappa, 1), momenta, g, kappa, -1)
    return {key: fg.get(key, 0j) - gf.get(key, 0j) for key in fg.keys() | gf.keys()}


def response_at_charge(total, momenta, f, g, kappa):
    phases = np.array([np.exp(1j * wedge(p, total, kappa)) for p in momenta])
    return np.sum(f.conjugate() * g * phases - f * g.conjugate() * phases.conjugate())


def predicted_commutator(state, momenta, f, g, kappa):
    return {occupation: amplitude * response_at_charge(np.asarray(occupation) @ momenta, momenta, f, g, kappa)
            for occupation, amplitude in state.items()}


def vector_distance(left, right):
    return float(np.sqrt(sum(abs(left.get(k, 0j) - right.get(k, 0j)) ** 2 for k in left.keys() | right.keys())))


def shifted_separation(separation, total, kappa):
    """Arguments of the ordinary commutator for the (+Q,-Q) pair."""
    return np.asarray(separation) + kappa * np.asarray(total)[::-1]


def full_record_response():
    """Evaluate the charge-only response on both full packet conditionals."""
    from scattering_parity_records import parity_example

    setup = parity_example(nodes=1, charge_nodes=1, check_dense=False)
    families = [charge_packets(.001, 1, 5., 1., 0., .0001, .0001, 2)]
    for row in setup["observers"]:
        families.append(charge_packets(.001, 1, 3.01, row["mass_per_particle"], row["boost"],
                                       .0001, .0001, 2, angular_split=True, angle_centers=(0, np.pi)))
    flattened = [(tuple(c for (configs, _), _w in family for c in configs),
                  np.concatenate([a * np.sqrt(w) for (_, a), w in family])) for family in families]
    state = packet_out_state(flattened)
    total = np.zeros(state.shape + (2,))
    for axis, (configs, _) in enumerate(flattened):
        shape = [1] * state.ndim + [2]
        shape[axis] = len(configs)
        total += np.array([c.momenta().sum(axis=0) for c in configs]).reshape(shape)
    # Several broad smeared-mode coefficients; this checks the algebraic
    # charge identity, not compact support or a numerical causal cone.
    probes = np.array([[np.sqrt(1.09), -.3], [np.sqrt(1.49), .7]])
    f, g = np.array([.7 + .2j, 1.]), np.array([-.3j, .5 + .4j])
    response = np.zeros(state.shape, dtype=complex)
    for p, fi, gi in zip(probes, f, g):
        phase = np.exp(.5j * (p[1] * total[..., 0] - p[0] * total[..., 1]))
        response += fi.conjugate() * gi * phase - fi * gi.conjugate() * phase.conjugate()
    means = []
    for branch in (0, 1):
        indices = [2 * q + branch for q in range(4)]
        probabilities = abs(state[indices]) ** 2
        means.append(np.sum(probabilities * response[indices]) / probabilities.sum())
    return {"quadrature_amplitudes": int(state.size),
            "source_conditional_response_imaginary_parts": [float(z.imag) for z in means],
            "response_difference": float(abs(means[0] - means[1])),
            "all_gravitational_pairs_included": True}


def example():
    rng = np.random.default_rng(13041)
    masses = np.array([1., 1.3, .8, 2.])
    spatial = np.array([-.7, .4, 1.1, -1.2])
    momenta = np.column_stack((np.hypot(masses, spatial), spatial))
    f = rng.normal(size=4) + 1j * rng.normal(size=4)
    g = rng.normal(size=4) + 1j * rng.normal(size=4)
    occupations = [(0, 0, 0, 0), (1, 0, 0, 0), (0, 2, 0, 0), (1, 1, 1, 0), (0, 0, 1, 2)]
    amplitudes = rng.normal(size=5) + 1j * rng.normal(size=5)
    amplitudes /= np.linalg.norm(amplitudes)
    state = dict(zip(occupations, amplitudes))
    kappa = .5
    direct = direct_commutator(state, momenta, f, g, kappa)
    predicted = predicted_commutator(state, momenta, f, g, kappa)
    charges = [angular_configuration(angle, 5., 1., .2).momenta().sum(axis=0)
               for angle in (.17, 1.03, 2.61)]
    responses = [response_at_charge(q, momenta, f, g, kappa) for q in charges]
    return {
        "classification": "known wedge commutator identity; equal-charge response diagnostic",
        "finite_mode_not_continuum_locality_test": True,
        "twisted_oscillator_identity_error": vector_distance(direct, predicted),
        "equal_charge_spread": float(np.max(np.ptp(charges, axis=0))),
        "equal_charge_response_spread": float(max(abs(r - responses[0]) for r in responses)),
        "kappa": kappa,
        "equal_charge_shift": shifted_separation([0., 0.], charges[0], kappa).tolist(),
        "full_four_fragment_check": full_record_response(),
    }


if __name__ == "__main__":
    result = example()
    Path(__file__).with_name("scattering_wedge_response_results.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
