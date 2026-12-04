"""Exact small-SYK coherent records in the paired physical/auxiliary basis.

This tests parity-record access, not a bulk geometry or a large-N theorem.
The physical Majoranas are even-index JW Majoranas on N pair qubits.
Choosing eta_j=-gamma_(2j+1) makes 2i chi_j eta_j=Z_j.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply

from syk_thermal_records import hamiltonian, majorana_product


def paired_hamiltonian(number, seed=0):
    if number < 4 or number > 12 or number % 2:
        raise ValueError("Require even physical Majorana count 4 through 12")
    physical, terms = hamiltonian(number, seed)
    dimension = 2**number
    columns = np.arange(dimension)
    all_rows, all_columns, all_values = [], [], []
    for indices, coefficient in terms:
        rows, amplitudes = majorana_product(2*number, tuple(2*j for j in indices))
        all_rows.append(rows)
        all_columns.append(columns)
        all_values.append(coefficient*amplitudes)
    paired = coo_matrix((np.concatenate(all_values),
                         (np.concatenate(all_rows), np.concatenate(all_columns))),
                        shape=(dimension, dimension)).tocsr()
    return paired, physical


def tfd_state(paired, beta, time):
    if beta < 0 or not np.isfinite(beta) or not np.isfinite(time):
        raise ValueError("Require finite nonnegative beta and finite time")
    initial = np.zeros(paired.shape[0], complex)
    initial[0] = 1
    unnormalized = expm_multiply((-beta/2-1j*time)*paired, initial, traceA=0)
    norm_squared = float(np.vdot(unnormalized, unnormalized).real)
    return unnormalized/np.sqrt(norm_squared), norm_squared


def parity_record_joint(state, target, fragment):
    """Born joint law: target parity (even=0) and raw fragment bit string."""
    state = np.asarray(state)
    number = len(state).bit_length()-1
    target, fragment = tuple(target), tuple(fragment)
    if (2**number != len(state) or len(set(target+fragment)) != len(target+fragment)
            or any(j < 0 or j >= number for j in target+fragment)
            or not np.isclose(np.vdot(state, state).real, 1)):
        raise ValueError("Require normalized qubit state and disjoint valid sites")
    basis = np.arange(len(state))
    parity, record = np.zeros(len(state), int), np.zeros(len(state), int)
    for j in target:
        parity ^= (basis >> (number-1-j)) & 1
    for j in fragment:
        record = 2*record+((basis >> (number-1-j)) & 1)
    joint = np.bincount(parity*2**len(fragment)+record,
                        weights=abs(state)**2, minlength=2**(len(fragment)+1))
    return joint.reshape(2, -1)


def record_metrics(joint):
    joint = np.asarray(joint, float)
    if joint.shape[0] != 2 or np.any(joint < 0) or not np.isclose(joint.sum(), 1):
        raise ValueError("Require normalized nonnegative binary-target joint law")
    prior, record = joint.sum(axis=1), joint.sum(axis=0)
    independent = prior[:, None]*record[None, :]
    nonzero = joint > 0
    mutual_information = np.sum(joint[nonzero]*np.log2(joint[nonzero]/independent[nonzero]))
    prior_error = float(prior.min())
    error = float(np.minimum(joint[0], joint[1]).sum())
    return dict(prior_error=prior_error, error=error, gain=prior_error-error,
                mutual_information_bits=float(mutual_information),
                parity_mean=float(prior[0]-prior[1]))


def finite_product_joint(number, polarization, target, fragment):
    """Leading finite-subsystem saddle, not an exact full-system SYK state."""
    if abs(polarization) > 1:
        raise ValueError("Polarization must be in [-1,1]")
    probabilities = np.ones(2**number)
    basis = np.arange(2**number)
    for j in range(number):
        sign = 1-2*((basis >> j) & 1)
        probabilities *= (1+polarization*sign)/2
    return parity_record_joint(np.sqrt(probabilities), target, fragment)


def scan():
    rows, average = [], []
    for number in (8, 10, 12):
        accumulated = {}
        for seed in range(4):
            paired, _ = paired_hamiltonian(number, seed)
            for time in (0, 2, 5):
                state, _ = tfd_state(paired, 2, time)
                for name, fragment in (("first_two", (2, 3)), ("second_two", (4, 5)),
                                       ("all_records", tuple(range(2, number)))):
                    joint = parity_record_joint(state, (0, 1), fragment)
                    key = time, name
                    accumulated[key] = accumulated.get(key, np.zeros_like(joint))+joint/4
                    result = dict(number=number, seed=seed, beta=2, time=time,
                                  fragment=name, **record_metrics(joint))
                    rows.append(result)
                    print(json.dumps(result), flush=True)
        for (time, name), joint in accumulated.items():
            average.append(dict(number=number, beta=2, time=time, fragment=name,
                                **record_metrics(joint)))
    return dict(status="finite-N parity diagnostic; four samples, not a thermodynamic extrapolation",
                known_disorder=rows, pooled_unknown_disorder=average)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("syk_projected_parity_results.json"))
    args = parser.parse_args()
    args.output.write_text(json.dumps(scan(), indent=2), encoding="ascii")
