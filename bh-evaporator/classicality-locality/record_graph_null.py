"""Exact copied-record/interaction-graph separation control (not emergence)."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def copied_state(groups: int, copies: int) -> np.ndarray:
    if groups < 1 or copies < 3:
        raise ValueError("Require groups >= 1 and copies >= 3")
    state = np.zeros(2 ** (groups * copies), dtype=complex)
    for label in range(2**groups):
        bits = "".join(bit * copies for bit in f"{label:0{groups}b}")
        state[int(bits, 2)] = 2 ** (-groups / 2)
    return state


def graph_couplings(n: int, kind: str) -> np.ndarray:
    matrix = np.zeros((n, n))
    if kind == "empty":
        edges = []
    elif kind == "path":
        edges = [(i, i + 1) for i in range(n - 1)]
    elif kind == "star":
        edges = [(0, j) for j in range(1, n)]
    elif kind == "complete":
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    else:
        raise ValueError(f"Unknown graph: {kind}")
    for i, j in edges:
        matrix[i, j] = matrix[j, i] = 1
    return matrix / max(1.0, matrix.sum(axis=1).max())


def energies(couplings: np.ndarray) -> np.ndarray:
    n = len(couplings)
    indices = np.arange(2**n)
    z = 1 - 2 * ((indices[:, None] >> np.arange(n - 1, -1, -1)) & 1)
    return np.einsum("bi,ij,bj->b", z, couplings, z) / 2


def reduced(state: np.ndarray, keep: list[int], n: int) -> np.ndarray:
    rest = [i for i in range(n) if i not in keep]
    matrix = state.reshape([2] * n).transpose(keep + rest).reshape(2 ** len(keep), -1)
    return matrix @ matrix.conj().T


def entropy(rho: np.ndarray) -> float:
    values = np.linalg.eigvalsh(rho)
    positive = values[values > 1e-14]
    return float(-np.sum(positive * np.log2(positive)))


def record_metrics(state: np.ndarray, groups: int, copies: int) -> dict:
    n = groups * copies
    indices = np.arange(2**n)
    distances, holevos = [], []
    for group in range(groups):
        source = group * copies
        branches, probabilities = [], []
        for value in (0, 1):
            mask = ((indices >> (n - source - 1)) & 1) == value
            branch = state * mask
            probability = float(np.vdot(branch, branch).real)
            probabilities.append(probability)
            branches.append(branch / np.sqrt(probability))
        for target in range(source + 1, source + copies):
            conditional = [reduced(branch, [target], n) for branch in branches]
            distances.append(float(np.abs(np.linalg.eigvalsh(conditional[0] - conditional[1])).sum() / 2))
            average = sum(p * rho for p, rho in zip(probabilities, conditional))
            holevos.append(entropy(average) - sum(p * entropy(rho) for p, rho in zip(probabilities, conditional)))
    pair_info = np.zeros((n, n))
    single_entropies = [entropy(reduced(state, [i], n)) for i in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            pair_info[i, j] = pair_info[j, i] = (
                single_entropies[i] + single_entropies[j] - entropy(reduced(state, [i, j], n))
            )
    return {"trace_distances": distances, "holevo_bits": holevos, "pair_mi_bits": pair_info.tolist()}


def response_matrix(energy: np.ndarray, n: int, time: float) -> np.ndarray:
    """Squared commutator via exact X bit-flip action, without dense matrices."""
    indices = np.arange(2**n)
    response = np.zeros((n, n))
    for i in range(n):
        flip_i = indices ^ (1 << (n - i - 1))
        phase = np.exp(1j * time * (energy[flip_i] - energy))
        for j in range(n):
            if i != j:
                flip_j = indices ^ (1 << (n - j - 1))
                response[i, j] = float(np.mean(np.abs(phase[flip_j] - phase) ** 2) / 4)
    return response


def scan() -> dict:
    cases = []
    for groups, copies in ((1, 6), (2, 3), (2, 4)):
        n = groups * copies
        initial = copied_state(groups, copies)
        expected_mi = np.array([[float(i != j and i // copies == j // copies)
                                 for j in range(n)] for i in range(n)])
        for graph in ("empty", "path", "star", "complete"):
            coupling = graph_couplings(n, graph)
            energy = energies(coupling)
            for time in (0.0, 1e-4, 0.37, 2.1, 9.7):
                state = initial * np.exp(-1j * time * energy)
                metrics = record_metrics(state, groups, copies)
                response = response_matrix(energy, n, time)
                formula = np.sin(2 * coupling * time) ** 2
                norm_error = abs(float(np.vdot(state, state).real) - 1)
                record_error = float(np.max(np.abs(np.array(metrics["trace_distances"]) - 1)))
                holevo_error = float(np.max(np.abs(np.array(metrics["holevo_bits"]) - 1)))
                mi_error = float(np.max(np.abs(np.array(metrics["pair_mi_bits"]) - expected_mi)))
                response_error = float(np.max(np.abs(response - formula)))
                if max(norm_error, record_error, holevo_error, mi_error, response_error) > 1e-10:
                    raise AssertionError((groups, copies, graph, time, metrics))
                cases.append({
                    "groups": groups, "copies": copies, "qubits": n, "graph": graph,
                    "edges": int(np.count_nonzero(coupling) // 2), "time": time,
                    "max_incident_strength": float(np.abs(coupling).sum(axis=1).max()),
                    "singleton_redundancy_per_source": copies - 1,
                    "norm_error": norm_error, "record_error": record_error,
                    "holevo_error": holevo_error, "pair_mi_error": mi_error,
                    "response_formula_error": response_error,
                    **metrics, "response": response.tolist(),
                })
    error_names = ("norm_error", "record_error", "holevo_error", "pair_mi_error", "response_formula_error")
    return {
        "description": "Prepared copied-bit records under diagonal storage Hamiltonians; not autonomous emergence.",
        "numpy_version": np.__version__, "case_count": len(cases),
        "max_errors": {key: max(case[key] for case in cases) for key in error_names},
        "cases": cases,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = scan()
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: {result['case_count']} graph/time/state cases")
    print(json.dumps(result["max_errors"], indent=2))
    print("8-qubit example: graph     edges   record bits   records/source")
    for case in result["cases"]:
        if case["qubits"] == 8 and case["time"] == 2.1:
            print(f"                 {case['graph']:8s} {case['edges']:5d}"
                  f"   {min(case['holevo_bits']):11.8f}   {case['singleton_redundancy_per_source']}")


if __name__ == "__main__":
    main()
