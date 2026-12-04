"""Parity controls for a mixed record channel; not an inflation simulation."""

import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.special import roots_hermitenorm

from boundary_phase_records import distance, reduced_state


def oscillator(dimension):
    lowering = np.diag(np.sqrt(np.arange(1, dimension)), 1)
    return (lowering + lowering.T) / np.sqrt(2), np.diag(np.arange(dimension))


def quantum_source_example(self_coupling=0., dimensions=(3, 5, 5)):
    q_s, n_s = oscillator(dimensions[0])
    q_a, n_a = oscillator(dimensions[1])
    q_b, n_b = oscillator(dimensions[2])
    ids = [np.eye(d) for d in dimensions]
    def tensor(a, b, c):
        return np.kron(np.kron(a, b), c)
    free = tensor(n_s, ids[1], ids[2]) + .8 * tensor(ids[0], n_a, ids[2]) + 1.2 * tensor(ids[0], ids[1], n_b)
    mixed = tensor(q_s, q_a, q_b)
    environment = tensor(ids[0], q_a @ q_a, q_b)
    state = np.zeros(np.prod(dimensions), dtype=complex)
    state[0] = 1
    for duration, strength in ((.8, .7), (.6, -.4)):
        state = expm(-1j * duration * (free + strength * mixed + self_coupling * environment)) @ state
    state = state.reshape(dimensions)
    values, basis = np.linalg.eigh(q_s)
    in_q_basis = np.tensordot(basis.conj().T, state, axes=(1, 0))
    branches = []
    probabilities = []
    for sign in (1, -1):
        branch = in_q_basis * (sign * values > 1e-10)[:, None, None]
        probabilities.append(float(np.linalg.norm(branch)**2))
        branches.append(branch / np.linalg.norm(branch))
    return {
        "self_coupling": self_coupling,
        "dimensions": list(dimensions),
        "branch_probabilities": probabilities,
        "scalar_only_distance": distance(*branches, (1,)),
        "tensor_only_distance": distance(*branches, (2,)),
        "joint_distance": distance(*branches, (1, 2)),
        "source_purity": float(np.trace(reduced_state(state, (0,)) @ reduced_state(state, (0,))).real),
    }


def phase_packet_example(coupling=.4, self_coupling=0., nodes=60):
    """Normalized unit-variance Gaussian packets with phase B*(s*g*A+h*A^2)."""
    if nodes < 2:
        raise ValueError("at least two quadrature nodes are required")
    x, weights = roots_hermitenorm(nodes)
    weights /= np.sqrt(2 * np.pi)
    a, b = x[:, None], x[None, :]
    initial = np.sqrt(weights[:, None] * weights[None, :])
    branches = [initial * np.exp(-1j * b * (sign * coupling * a + self_coupling * a**2)) for sign in (1, -1)]
    overlap = np.vdot(branches[0], branches[1])
    return {
        "coupling": coupling,
        "self_coupling": self_coupling,
        "nodes": nodes,
        "scalar_only_distance": distance(*branches, (0,)),
        "tensor_only_distance": distance(*branches, (1,)),
        "joint_distance": float(np.sqrt(max(0., 1 - abs(overlap)**2))),
        "analytic_joint_distance": 2 * abs(coupling) / np.sqrt(1 + 4 * coupling**2),
        "source_coherence": float(abs(overlap)),
        "analytic_source_coherence": 1 / np.sqrt(1 + 4 * coupling**2),
    }


def quadrature_readout(coupling=.4, self_coupling=.2, angle=np.pi / 4, nodes=100):
    b, weights = roots_hermitenorm(nodes)
    weights /= np.sqrt(2 * np.pi)
    sine, cosine = np.sin(angle), np.cos(angle)
    variance = (cosine - 2 * self_coupling * b * sine)**2 + sine**2 / 4
    mean = -coupling * b * sine
    def density(value, sign):
        return np.sum(weights * np.exp(-(value - sign * mean)**2 / (2 * variance)) / np.sqrt(2 * np.pi * variance))
    total_variation, error = quad(lambda x: abs(density(x, 1) - density(x, -1)) / 2,
                                 -np.inf, np.inf, epsabs=1e-10, limit=200)
    third_moment = np.sum(weights * (mean**3 + 3 * mean * variance))
    return {
        "angle": float(angle),
        "nodes": nodes,
        "total_variation": total_variation,
        "integration_error_estimate": error,
        "plus_branch_third_moment": float(third_moment),
        "analytic_plus_third_moment": float(12 * coupling * self_coupling * sine**2 * cosine),
    }


def example():
    return {
        "scope": "Mixed-channel symmetry and explicit symmetry-breaking controls",
        "quantum_source": [quantum_source_example(g) for g in (0., .3)],
        "packets": [phase_packet_example(.4, h, nodes) for h in (0., .1, .2) for nodes in (60, 100)],
        "weak_coupling": [phase_packet_example(g, g, 60) for g in (.1, .05, .025, .0125)],
        "weak_scalar_coefficient": float(4 * np.sqrt(3 + np.sqrt(3))),
        "quadrature_readout": [quadrature_readout(nodes=n) for n in (60, 100, 140)],
    }


if __name__ == "__main__":
    result = example()
    Path(__file__).with_name("mixed_field_record_results.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="ascii"
    )
    print(json.dumps(result, indent=2))
