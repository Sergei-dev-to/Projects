"""Audit tracial history operators versus positive process operators.

Ordinary fixed-order quantum mechanics only; no emergence claim.
"""

import json
from pathlib import Path

import numpy as np


def swap(d):
    return np.eye(d*d).reshape(d, d, d, d).transpose(1, 0, 2, 3).reshape(d*d, d*d)


def class_operator(history, d=2):
    """C(A tensor B)=B A, extended linearly to history operators."""
    tensor = history.reshape(d, d, d, d)
    return np.einsum('abbc->ac', tensor.transpose(1, 0, 3, 2))


def ils_two_time(rho):
    d, h = len(rho), len(rho)**2
    units = np.eye(h*h).reshape(h*h, h, h)
    classes = [class_operator(unit, d) for unit in units]
    reverse = [class_operator(unit.T, d).T for unit in units]
    result = np.zeros((h, h, h, h), complex)
    for a in range(h):
        for b in range(h):
            for c in range(h):
                for e in range(h):
                    result[b, e, a, c] = np.trace(classes[a*h+b]@rho@reverse[c*h+e])
    return result.reshape(h*h, h*h)


def choi(kraus):
    return sum(np.outer(k.T.ravel(), k.T.ravel().conjugate()) for k in kraus)


def fixed_order_process(rho):
    d = len(rho)
    identity_vector = np.eye(d).ravel()
    link = np.outer(identity_vector, identity_vector)
    return np.kron(np.kron(rho, link), np.eye(d))


def example():
    rho = np.eye(2)/2
    one_time = swap(2)/2
    two_time = ils_two_time(rho)
    process = fixed_order_process(rho)
    return {"scope": "Representation audit, not a new histories/process theorem",
            "one_time_ILS_eigenvalues": np.linalg.eigvalsh(one_time).tolist(),
            "two_time_ILS_trace": float(np.trace(two_time).real),
            "two_time_ILS_nonhermiticity_frobenius": float(np.linalg.norm(two_time-two_time.conj().T)),
            "proper_process_min_eigenvalue": float(np.linalg.eigvalsh(process).min()),
            "proper_process_trace": float(np.trace(process).real)}


if __name__ == '__main__':
    result = example()
    Path(__file__).with_name('history_process_gate_results.json').write_text(
        json.dumps(result, indent=2)+'\n', encoding='ascii')
    print(json.dumps(result, indent=2))
