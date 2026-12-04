"""Known operator-weight/purity identity applied to thermal discrimination.

Weights refer to Majorana degree, not Pauli qubit support. No disorder
average is needed for the uniform flavor-subset mean identity.
"""

from functools import lru_cache
from math import comb
import argparse
import json
from pathlib import Path

import numpy as np


def pauli_coefficients(operator):
    qubits = len(operator).bit_length() - 1
    if operator.shape != (2**qubits, 2**qubits):
        raise ValueError("Square power-of-two dimension required")
    interleaved = [axis for site in range(qubits) for axis in (site, qubits+site)]
    tensor = operator.reshape([2]*(2*qubits)).transpose(interleaved).reshape([4]*qubits)
    transform = np.array([[1, 0, 0, 1], [0, 1, 1, 0],
                          [0, 1j, -1j, 0], [1, 0, 0, -1]], complex)
    for site in range(qubits):
        tensor = np.moveaxis(np.tensordot(transform, tensor, axes=(1, site)), 0, site)
    return tensor.ravel()


@lru_cache(maxsize=6)
def majorana_pauli_indices(number):
    if number % 2 or not 2 <= number <= 20:
        raise ValueError("Even Majorana count from 2 through 20 required")
    qubits = number // 2
    count = 2**number
    x = np.zeros(count, dtype=np.int64)
    z = np.zeros(count, dtype=np.int64)
    degrees = np.zeros(count, dtype=int)
    for mask in range(1, count):
        bit = mask & -mask
        index = bit.bit_length()-1
        rest = mask ^ bit
        shift = qubits - 1 - index//2
        x[mask] = x[rest] ^ (1 << shift)
        prefix = ((1 << qubits)-1) ^ ((1 << (shift+1))-1)
        z[mask] = z[rest] ^ prefix ^ ((1 << shift) if index % 2 else 0)
        degrees[mask] = degrees[rest]+1
    indices = np.zeros(count, dtype=np.int64)
    for shift in range(qubits-1, -1, -1):
        xb, zb = (x >> shift) & 1, (z >> shift) & 1
        indices = 4*indices + xb + 3*zb - 2*xb*zb
    return indices, degrees


def majorana_weights(operator):
    number = 2*(len(operator).bit_length()-1)
    indices, degrees = majorana_pauli_indices(number)
    coefficients = pauli_coefficients(operator)[indices]
    return np.bincount(degrees, weights=abs(coefficients)**2, minlength=number+1)


def mean_fragment_square(weights, size):
    number = len(weights)-1
    if size < 0 or size > number or size % 2:
        raise ValueError("Even fragment size between zero and N required")
    return float(sum(weights[k] * comb(size, k)/comb(number, k)
                     for k in range(size+1)))


def mean_error_lower_bound(weights, size):
    """Lower bound on mean equal-prior error, not a worst-fragment bound."""
    square = mean_fragment_square(weights, size)
    return max(0.0, 0.5 - np.sqrt(square)/4)


def readable_fraction_upper_bound(weights, size, error):
    """Markov bound on fraction of size-n subsets attaining error <= error."""
    if not 0 <= error < 0.5:
        raise ValueError("Error threshold must be in [0, 1/2)")
    return min(1.0, mean_fragment_square(weights, size)/(4*(1-2*error)**2))


def scan():
    from syk_thermal_records import hamiltonian, helstrom_error, thermal_state

    rows = []
    for number in (12, 16):
        for seed in range(3):
            h, _ = hamiltonian(number, seed)
            values, vectors = np.linalg.eigh(h)
            variance_zero = np.trace(h @ h).real / len(h)
            for first_beta, second_beta in ((1, 4), (4, 16), (16, 64)):
                first, _, _ = thermal_state(values, vectors, first_beta)
                second, _, _ = thermal_state(values, vectors, second_beta)
                difference = first-second
                weights = majorana_weights(difference)
                energy_difference = np.trace(difference @ h).real
                energy_projection = energy_difference**2 / variance_zero
                rows.append(dict(number=number, seed=seed, betas=[first_beta, second_beta],
                                 weights=weights.tolist(), energy_projection=energy_projection,
                                 global_error=helstrom_error(first, second),
                                 fragments=[dict(size=n, mean_square=mean_fragment_square(weights, n),
                                                 mean_error_lower_bound=mean_error_lower_bound(weights, n),
                                                 fraction_error_below_10pct_upper_bound=readable_fraction_upper_bound(weights, n, 0.1))
                                            for n in range(2, number+1, 2)]))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("thermal_weight_results.json"))
    args = parser.parse_args()
    rows = scan()
    args.output.write_text(json.dumps({"status": "exact finite-size weight diagnostic", "rows": rows}, indent=2), encoding="ascii")
    print(f"Wrote {len(rows)} weight spectra to {args.output}")
