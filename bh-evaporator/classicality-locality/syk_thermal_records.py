"""Finite-N canonical SYK fragment thermometry; not a gravity simulation.

Majoranas satisfy {chi_i, chi_j}=delta_ij. Independent quartic couplings
have variance 6 J^2/N^3. Both fermion parity sectors enter the Gibbs state.
Fragments comprise the first even number of Majoranas in a JW ordering.
"""

import argparse
from itertools import combinations
import json
from pathlib import Path

import numpy as np


def majorana_product(number, indices):
    qubits = number // 2
    columns = np.arange(2**qubits)
    rows = columns.copy()
    amplitudes = np.ones(len(columns), dtype=complex)
    for index in reversed(indices):
        site = index // 2
        shift = qubits - 1 - site
        parity = np.array([(int(x) >> (shift + 1)).bit_count() % 2 for x in rows])
        amplitudes *= (1 - 2 * parity) / np.sqrt(2)
        if index % 2:
            amplitudes *= 1j * (1 - 2 * ((rows >> shift) & 1))
        rows ^= 1 << shift
    return rows, amplitudes


def hamiltonian(number, seed=0, coupling=1.0):
    if number < 4 or number % 2 or number > 20:
        raise ValueError("Even Majorana count from 4 through 20 required")
    rng = np.random.default_rng(seed)
    dimension = 2**(number // 2)
    result = np.zeros((dimension, dimension), dtype=complex)
    terms = []
    columns = np.arange(dimension)
    for indices in combinations(range(number), 4):
        coefficient = rng.normal(scale=np.sqrt(6 / number**3) * coupling)
        rows, amplitudes = majorana_product(number, indices)
        result[rows, columns] += coefficient * amplitudes
        terms.append((indices, coefficient))
    return result, terms


def fragment(operator, majoranas):
    dimension = 2**(majoranas // 2)
    rest = len(operator) // dimension
    if majoranas % 2 or dimension > len(operator):
        raise ValueError("Fragment must have an even valid Majorana count")
    return np.trace(operator.reshape(dimension, rest, dimension, rest), axis1=1, axis2=3)


def thermal_state(values, vectors, beta):
    weights = np.exp(-beta * (values - values.min()))
    weights /= weights.sum()
    mean = float(weights @ values)
    rho = (vectors * weights) @ vectors.conj().T
    derivative = (vectors * (-weights * (values - mean))) @ vectors.conj().T
    return rho, derivative, float(weights @ (values - mean)**2)


def quantum_fisher(rho, derivative):
    values, vectors = np.linalg.eigh(rho)
    transformed = vectors.conj().T @ derivative @ vectors
    denominator = values[:, None] + values[None, :]
    valid = denominator > 1e-14
    return float(np.sum(2 * abs(transformed[valid])**2 / denominator[valid]))


def energy_fisher(rho, derivative, local_hamiltonian):
    values, vectors = np.linalg.eigh(local_hamiltonian)
    probabilities = np.diag(vectors.conj().T @ rho @ vectors).real
    slopes = np.diag(vectors.conj().T @ derivative @ vectors).real
    # Degenerate energies constitute one outcome, not a refined measurement.
    groups = []
    for i, value in enumerate(values):
        if not groups or abs(value - values[groups[-1][0]]) > 1e-10:
            groups.append([i])
        else:
            groups[-1].append(i)
    return float(sum(slopes[g].sum()**2 / probabilities[g].sum()
                     for g in groups if probabilities[g].sum() > 1e-14))


def helstrom_error(first, second):
    return float(0.5 - np.abs(np.linalg.eigvalsh(first - second)).sum() / 4)


def scan(numbers=(12, 16), seeds=range(3), betas=(0, 1, 4, 16, 64)):
    rows = []
    for number in numbers:
        for seed in seeds:
            h, terms = hamiltonian(number, seed)
            values, vectors = np.linalg.eigh(h)
            for beta in betas:
                rho, derivative, global_qfi = thermal_state(values, vectors, beta)
                alternative, _, _ = thermal_state(values, vectors, 1.2 * beta)
                for n in range(2, number + 1, 2):
                    local = fragment(rho, n)
                    slope = fragment(derivative, n)
                    local_h = fragment(h, n) / 2**((number-n)//2)
                    qfi = quantum_fisher(local, slope)
                    cfi = energy_fisher(local, slope, local_h)
                    rows.append(dict(number=number, seed=seed, beta=beta, fragment=n,
                                     qfi=qfi, energy_fi=cfi, global_qfi=global_qfi,
                                     relative_temperature_qfi=beta**2*qfi,
                                     high_temperature_qfi=sum(c*c/16 for inds, c in terms
                                                               if max(inds) < n),
                                     error_20pct_beta=helstrom_error(local, fragment(alternative, n))))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("syk_thermal_results.json"))
    args = parser.parse_args()
    rows = scan()
    args.output.write_text(json.dumps({"status": "finite-size diagnostic only", "rows": rows}, indent=2), encoding="ascii")
    print(f"Wrote {len(rows)} diagnostic rows to {args.output}")
