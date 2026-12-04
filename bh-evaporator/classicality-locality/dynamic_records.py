"""Unitary repeated-record control: public dynamics versus microscopic phases.

The tensor factors, writer basis, pulse schedule, and hopping graph are inputs.
Uses exact NumPy linear algebra and SciPy matrix exponentiation, not sampled
collapse trajectories. Fresh ancillas have an explicit unitary dilation.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm

from record_graph_null import energies, graph_couplings


def basis_bits(n: int) -> np.ndarray:
    return (np.arange(2**n)[:, None] >> np.arange(n - 1, -1, -1)) & 1


def hopping_hamiltonian(coupling: np.ndarray) -> np.ndarray:
    """Sum J_ij (X_i X_j + Y_i Y_j)/2 in computational basis."""
    n = len(coupling)
    bits = basis_bits(n)
    hamiltonian = np.zeros((2**n, 2**n), dtype=complex)
    indices = np.arange(2**n)
    for i in range(n):
        for j in range(i + 1, n):
            active = indices[bits[:, i] != bits[:, j]]
            flipped = active ^ (1 << (n - i - 1)) ^ (1 << (n - j - 1))
            hamiltonian[flipped, active] += coupling[i, j]
    return hamiltonian


def dense_phase_couplings(n: int, seed: int = 20260906) -> np.ndarray:
    rng = np.random.default_rng(seed)
    coupling = np.triu(rng.uniform(-1, 1, size=(n, n)), 1)
    coupling += coupling.T
    return coupling / np.abs(coupling).sum(axis=1).max()


def system_unitary(coupling: np.ndarray, dt: float, phase_strength: float = 0.0) -> np.ndarray:
    hop = expm(-1j * dt * hopping_hamiltonian(coupling))
    phase = np.exp(-1j * phase_strength * energies(dense_phase_couplings(len(coupling))))
    return phase[:, None] * hop


def record_overlap(n: int, copies: int, theta: float) -> np.ndarray:
    if copies < 1 or not 0 <= theta <= np.pi / 2:
        raise ValueError("Require copies >= 1 and 0 <= theta <= pi/2")
    bits = basis_bits(n)
    hamming = np.count_nonzero(bits[:, None, :] != bits[None, :, :], axis=2)
    return np.cos(theta) ** (copies * hamming)


def channel_step(rho: np.ndarray, unitary: np.ndarray, overlap: np.ndarray) -> np.ndarray:
    return (unitary @ rho @ unitary.conj().T) * overlap


def record_vectors(n: int, copies: int, theta: float) -> np.ndarray:
    """Rows are fresh ancilla states conditional on system bitstrings."""
    record_overlap(n, copies, theta)  # Validate parameters.
    if n * copies > 12:
        raise ValueError("Explicit record vectors limited to 12 fresh ancilla qubits")
    zero = np.array([1.0, 0.0])
    marked = np.array([np.cos(theta), np.sin(theta)])
    vectors = []
    for bits in basis_bits(n):
        vector = np.ones(1)
        for _ in range(copies):
            for bit in bits:
                vector = np.kron(vector, marked if bit else zero)
        vectors.append(vector)
    return np.array(vectors)


def append_record_round(amplitudes: np.ndarray, unitary: np.ndarray, records: np.ndarray) -> np.ndarray:
    """Purification matrix: rows system, columns all old then new records."""
    if amplitudes.size * records.shape[1] > 2**24:
        raise ValueError("Explicit purification would exceed the small-model memory budget")
    evolved = unitary @ amplitudes
    return (evolved[:, :, None] * records[:, None, :]).reshape(len(evolved), -1)


def public_response(transition: np.ndarray, n: int) -> np.ndarray:
    """Occupation response to setting input bit j=1 vs 0; others uniform."""
    bits = basis_bits(n)
    return bits.T @ transition @ (2 * bits - 1) / (2 ** (n - 1))


def configuration_generator(hamiltonian: np.ndarray) -> np.ndarray:
    rates = np.abs(hamiltonian) ** 2
    np.fill_diagonal(rates, 0)
    np.fill_diagonal(rates, -rates.sum(axis=0))
    return rates


def trajectory(unitary: np.ndarray, n: int, copies: int, theta: float, rounds: int = 12) -> dict:
    overlap = record_overlap(n, copies, theta)
    initial = 1 << (n - 1)
    rho = np.zeros_like(unitary)
    rho[initial, initial] = 1
    markov = np.diag(rho).real.copy()
    transition = np.abs(unitary) ** 2
    defects, coherences, distributions = [], [], []
    one_particle = 1 << np.arange(n - 1, -1, -1)
    for _ in range(rounds):
        rho = channel_step(rho, unitary, overlap)
        markov = transition @ markov
        population = np.diag(rho).real
        defects.append(float(np.abs(population - markov).sum() / 2))
        coherences.append(float(np.linalg.norm(rho - np.diag(population), "fro")))
        distributions.append(population[one_particle].tolist())
    if abs(np.trace(rho) - 1) > 1e-10 or np.linalg.eigvalsh(rho).min() < -1e-10:
        raise AssertionError("Invalid evolved density matrix")
    return {
        "max_tv_from_markov": max(defects), "final_tv_from_markov": defects[-1],
        "max_post_record_coherence_frobenius": max(coherences),
        "final_position_probabilities": distributions[-1],
        "position_history": distributions,
    }


def scan() -> dict:
    locality = []
    for n in (4, 5, 6):
        for graph in ("path", "complete"):
            coupling = graph_couplings(n, graph)
            hamiltonian = hopping_hamiltonian(coupling)
            generator = configuration_generator(hamiltonian)
            expected_response = coupling**2
            np.fill_diagonal(expected_response, -expected_response.sum(axis=1))
            for dt in (0.4, 0.2, 0.1, 0.05):
                unitary = system_unitary(coupling, dt)
                dressed = system_unitary(coupling, dt, phase_strength=0.9)
                transition = np.abs(unitary)**2
                simultaneous = expm(-1j * dt * (
                    hamiltonian + 0.9 * np.diag(energies(dense_phase_couplings(n)))
                ))
                response = public_response(transition, n)
                inferred = (response - np.eye(n)) / dt**2
                nonedge = (coupling == 0) & ~np.eye(n, dtype=bool)
                offdiagonal = ~np.eye(n, dtype=bool)
                outside = float(np.abs(response[nonedge]).sum())
                total = float(np.abs(response[offdiagonal]).sum())
                locality.append({
                    "qubits": n, "graph": graph, "hopping_dt": dt,
                    "hopping_edges": int(np.count_nonzero(coupling) // 2),
                    "dense_phase_edges": n * (n - 1) // 2,
                    "phase_blind_transition_error": float(np.max(np.abs(transition - np.abs(dressed)**2))),
                    "simultaneous_phase_transition_difference": float(np.max(np.abs(transition - np.abs(simultaneous)**2))),
                    "generator_error_max": float(np.max(np.abs((transition - np.eye(2**n)) / dt**2 - generator))),
                    "response_generator_error_max": float(np.max(np.abs(inferred - expected_response))),
                    "off_graph_response_fraction": outside / total if total else 0,
                    "public_response": response.tolist(),
                })
    dynamics = []
    n, dt = 5, 0.4
    path = graph_couplings(n, "path")
    complete = graph_couplings(n, "complete")
    models = {
        "path": system_unitary(path, dt),
        "path_dense_phase": system_unitary(path, dt, 0.9),
        "complete": system_unitary(complete, dt),
    }
    for copies in (1, 2, 4):
        for theta in (0.0, np.pi / 8, np.pi / 4, 3 * np.pi / 8, np.pi / 2):
            current = {}
            for name, unitary in models.items():
                result = trajectory(unitary, n, copies, theta)
                current[name] = result
                dynamics.append({
                    "model": name, "qubits": n, "hopping_dt": dt, "rounds": 12,
                    "copies": copies, "theta_over_pi": theta / np.pi,
                    "fresh_ancilla_qubits_per_round": n * copies,
                    "single_bit_record_trace_distance": float(np.sin(theta)),
                    "pair_position_record_trace_distance": float(np.sqrt(1 - np.cos(theta)**4)),
                    "one_particle_coherence_multiplier": float(np.cos(theta)**(2 * copies)),
                    **result,
                })
            a = np.array(current["path"]["position_history"])
            b = np.array(current["path_dense_phase"]["position_history"])
            difference = float(np.max(np.abs(a - b).sum(axis=1) / 2))
            for row in dynamics[-3:]:
                row["path_phase_sensitivity_max_tv"] = difference
    dense_hopping = []
    path_mask = (path == 0) & ~np.eye(n, dtype=bool)
    for epsilon in (0.0, 0.05, 0.1, 0.2, 0.5, 1.0):
        coupling = (1 - epsilon) * path + epsilon * complete
        response_generator = public_response(configuration_generator(hopping_hamiltonian(coupling)), n)
        offdiagonal = ~np.eye(n, dtype=bool)
        outside = float(response_generator[path_mask].sum())
        total = float(response_generator[offdiagonal].sum())
        dense_hopping.append({
            "epsilon": epsilon, "qubits": n,
            "off_path_generator_fraction": outside / total,
            "max_incident_hopping_strength": float(np.abs(coupling).sum(axis=1).max()),
            "perfect_single_bit_record_trace_distance": 1.0,
        })
    if max(row["phase_blind_transition_error"] for row in locality) > 1e-10:
        raise AssertionError("Perfect record phase-blindness failed")
    perfect = [row for row in dynamics if row["theta_over_pi"] == 0.5]
    if max(row["max_tv_from_markov"] for row in perfect) > 1e-10:
        raise AssertionError("Perfect recording did not give a Markov process")
    return {
        "description": "Dynamical unitary-record benchmark, not locality or gravity emergence.",
        "numpy_version": np.__version__, "locality_cases": locality, "dynamic_cases": dynamics,
        "dense_hopping_controls": dense_hopping,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = scan()
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: {len(result['locality_cases'])} locality cases, {len(result['dynamic_cases'])} record trajectories")
    print("Five qubits, two copies/site/round, 12 rounds:")
    print("theta/pi  record D  classical-model TV  phase sensitivity TV")
    for row in result["dynamic_cases"]:
        if row["model"] == "path_dense_phase" and row["copies"] == 2:
            print(f"{row['theta_over_pi']:8.3f}  {row['single_bit_record_trace_distance']:8.5f}"
                  f"  {row['max_tv_from_markov']:18.8f}  {row['path_phase_sensitivity_max_tv']:20.8f}")
    print("Path: convergence of public response to the local generator, n=5:")
    for row in result["locality_cases"]:
        if row["qubits"] == 5 and row["graph"] == "path":
            print(f"dt={row['hopping_dt']:.2f} off-graph fraction={row['off_graph_response_fraction']:.8g}"
                  f" generator error={row['response_generator_error_max']:.8g}")
    print("Perfect records do not remove dense population transfer:")
    for row in result["dense_hopping_controls"]:
        print(f"epsilon={row['epsilon']:.2f} off-path rate fraction={row['off_path_generator_fraction']:.8g}")


if __name__ == "__main__":
    main()
