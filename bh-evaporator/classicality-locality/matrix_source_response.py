"""Short-time moment response of the matched SU(2) source pair.

These are invariant moment dynamics, not a spacetime metric or retarded
susceptibility. Cutoff stability must be checked for each expansion order.
"""

import json
from math import comb, factorial

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

from matrix_joint_singlet import build, preparation


def taylor_coefficients(hamiltonian, observable, states, order=4):
    powers = [states]
    for _ in range(order):
        powers.append(hamiltonian @ powers[-1])
    result = []
    for n in range(order + 1):
        coefficient = sum((-1)**k * comb(n, k)
                          * np.sum(powers[n - k].conj()
                                   * (observable @ powers[k]), axis=0)
                          for k in range(n + 1)) * 1j**n / factorial(n)
        result.append(coefficient)
    return np.array(result)


def observables(model):
    states = np.array(model["states"])
    return dict(source_r2=model["radius2"],
                source_p2=sparse.diags(2 * states[:, :3].sum(axis=1) + 3, dtype=float)
                - model["radius2"],
                receiver_r2=sparse.diags(2 * states[:, 3:].sum(axis=1) + 3, dtype=float)
                - model["receiver_p2"],
                receiver_p2=model["receiver_p2"], cross2=model["cross2"])


def coefficient_differences(model):
    initial = preparation(model, "matched")
    result = {}
    for name, operator in observables(model).items():
        coefficients = taylor_coefficients(model["hamiltonian"], operator, initial)
        result[name] = (coefficients[:, 1] - coefficients[:, 0]).real.tolist()
    return result


def finite_time_differences(model, time):
    evolved = expm_multiply(-1j * time * model["hamiltonian"],
                           preparation(model, "matched"))
    result = {}
    for name, operator in observables(model).items():
        values = np.sum(evolved.conj() * (operator @ evolved), axis=0).real
        result[name] = float(values[1] - values[0])
    return dict(time=time, differences=result)


if __name__ == "__main__":
    model = build(12, 0.3)
    print(json.dumps(dict(coefficients=coefficient_differences(model),
                          finite_time=[finite_time_differences(model, t)
                                       for t in (0.025, 0.05, 0.1)]), indent=2))
