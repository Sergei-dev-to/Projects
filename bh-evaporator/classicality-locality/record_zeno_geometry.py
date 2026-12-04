"""Record distinguishability and Zeno transition rates: a known-mechanism test.

The master equation is derived from fresh unitary ancilla collisions. Readout
eigenvalues are supplied; their distance is not assumed to be physical space.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import expm


def readout_vectors(n: int, geometry: str) -> np.ndarray:
    if geometry == "line":
        return (np.arange(n) - (n - 1) / 2)[:, None]
    if geometry == "equidistant":
        return np.eye(n) / np.sqrt(2)
    raise ValueError(f"Unknown readout: {geometry}")


def dense_hamiltonian(n: int, kind: str) -> np.ndarray:
    if kind == "uniform":
        hamiltonian = np.ones((n, n)) - np.eye(n)
    elif kind == "signed":
        rng = np.random.default_rng(6100 + n)
        hamiltonian = np.triu(rng.uniform(-1, 1, (n, n)), 1)
        hamiltonian += hamiltonian.T
    else:
        raise ValueError(f"Unknown coupling: {kind}")
    return hamiltonian / np.abs(hamiltonian).sum(axis=1).max()


def dephasing_rates(readouts: np.ndarray, gamma: float) -> np.ndarray:
    if gamma <= 0:
        raise ValueError("gamma must be positive")
    return gamma * np.sum((readouts[:, None, :] - readouts[None, :, :])**2, axis=2)


def liouvillian(hamiltonian: np.ndarray, rates: np.ndarray) -> np.ndarray:
    n = len(hamiltonian)
    return (-1j * (np.kron(np.eye(n), hamiltonian) - np.kron(hamiltonian.T, np.eye(n)))
            - np.diag(rates.ravel(order="F")))


def effective_generator(hamiltonian: np.ndarray, rates: np.ndarray) -> np.ndarray:
    n = len(hamiltonian)
    mask = ~np.eye(n, dtype=bool)
    if np.any(rates[mask] <= 0):
        raise ValueError("Nondegenerate readout required; do not eliminate protected coherences")
    energies = np.diag(hamiltonian).real
    detuning = energies[:, None] - energies[None, :]
    generator = np.zeros((n, n))
    generator[mask] = (2 * np.abs(hamiltonian[mask])**2 * rates[mask]
                       / (rates[mask]**2 + detuning[mask]**2))
    np.fill_diagonal(generator, -generator.sum(axis=0))
    return generator


def collision_overlap(readouts: np.ndarray, gamma: float, dt: float) -> np.ndarray:
    differences = readouts[:, None, :] - readouts[None, :, :]
    return np.prod(np.cos(np.sqrt(2 * gamma * dt) * differences), axis=2)


def collision_records(readouts: np.ndarray, gamma: float, dt: float) -> np.ndarray:
    vectors = []
    for values in readouts:
        vector = np.ones(1)
        for value in values:
            angle = np.sqrt(2 * gamma * dt) * value
            vector = np.kron(vector, [np.cos(angle), np.sin(angle)])
        vectors.append(vector)
    return np.array(vectors)


def record_time(rate: float, fragments: int = 2, error: float = 0.05) -> float:
    """Binary fixed-pointer discrimination, equal total monitoring budget."""
    if rate <= 0 or fragments < 1 or not 0 < error < 0.5:
        raise ValueError("Invalid record benchmark parameters")
    return fragments * np.log(1 / (4 * error * (1 - error))) / (2 * rate)


def scan() -> dict:
    cases = []
    for n in (4, 5, 6):
        for kind in ("uniform", "signed"):
            hamiltonian = dense_hamiltonian(n, kind)
            for geometry in ("line", "equidistant"):
                readouts = readout_vectors(n, geometry)
                for gamma in (2.0, 4.0, 8.0, 16.0, 32.0):
                    rates = dephasing_rates(readouts, gamma)
                    classical = effective_generator(hamiltonian, rates)
                    quantum = liouvillian(hamiltonian, rates)
                    rho0 = np.zeros((n, n), dtype=complex)
                    rho0[0, 0] = 1
                    samples = []
                    for scaled_time in (0.25, 1.0, 4.0):
                        time = gamma * scaled_time
                        rho = (expm(time * quantum) @ rho0.ravel(order="F")).reshape((n, n), order="F")
                        population = np.diag(rho).real
                        prediction = expm(time * classical)[:, 0]
                        if abs(np.trace(rho) - 1) > 1e-8 or np.linalg.eigvalsh(rho).min() < -1e-8:
                            raise AssertionError("Invalid density matrix")
                        samples.append({
                            "physical_time": time, "scaled_time_t_over_gamma": scaled_time,
                            "population_tv": float(np.abs(population - prediction).sum() / 2),
                            "coherence_frobenius": float(np.linalg.norm(rho - np.diag(population))),
                            "quantum_population": population.tolist(), "classical_population": prediction.tolist(),
                        })
                    offdiagonal = ~np.eye(n, dtype=bool)
                    nearest = np.abs(np.arange(n)[:, None] - np.arange(n)[None, :]) == 1
                    off_rates = classical.copy()
                    np.fill_diagonal(off_rates, 0)
                    fraction = float(off_rates[~nearest].sum() / off_rates.sum())
                    worst_read_time = record_time(float(rates[offdiagonal].min()))
                    cases.append({
                        "states": n, "hamiltonian": kind, "readout": geometry, "gamma": gamma,
                        "max_incident_hamiltonian_strength": float(np.abs(hamiltonian).sum(axis=1).max()),
                        "max_population_tv": max(s["population_tv"] for s in samples),
                        "max_coherence_frobenius": max(s["coherence_frobenius"] for s in samples),
                        "outside_adjacent_label_rate_fraction": fraction,
                        "two_fragment_binary_read_time_at_5pct_error": worst_read_time,
                        "read_time_times_max_effective_exit_rate": worst_read_time * float(-np.diag(classical).min()),
                        "effective_generator": classical.tolist(), "samples": samples,
                    })
    tails = []
    for radius in (4, 16, 64, 256):
        distances = np.arange(1, radius + 1, dtype=float)
        weights = 1 / distances**2
        tails.append({
            "radius": radius, "states": 2 * radius + 1,
            "conditional_non_nearest_fraction": float(1 - weights[0] / weights.sum()),
            "conditional_second_moment": float((weights * distances**2).sum() / weights.sum()),
        })
    return {
        "description": "Known Zeno record/rate connection; scalar readout distance is not spatial locality.",
        "numpy_version": np.__version__, "cases": cases, "readout_line_tail_audit": tails,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = scan()
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: {len(result['cases'])} exact-generator comparisons, 3 times each")
    print("Uniform dense H, 5 states, scalar readout:")
    print("gamma   max population TV   off-adjacent fraction   read-time/shortest-dwell")
    for row in result["cases"]:
        if row["states"] == 5 and row["hamiltonian"] == "uniform" and row["readout"] == "line":
            print(f"{row['gamma']:5.0f}   {row['max_population_tv']:17.8g}"
                  f"   {row['outside_adjacent_label_rate_fraction']:21.8f}"
                  f"   {row['read_time_times_max_effective_exit_rate']:24.8g}")
    print("Conditional jump tails (not fixed physical-time scaling):")
    for row in result["readout_line_tail_audit"]:
        print(json.dumps(row))


if __name__ == "__main__":
    main()
