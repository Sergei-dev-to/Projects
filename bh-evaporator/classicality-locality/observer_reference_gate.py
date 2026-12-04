"""Coherent versus classically copied reference access for a fixed unitary.

Decoupling diagnostics, not a derived spacetime or a recovery implementation.
Input ordering is A,B; output ordering C,D. Norms are full trace norms.
"""
import numpy as np

from record_geometry_gate import pure_reduced


def reference_diagnostics(unitary, a, b, d):
    if any(not isinstance(n, (int, np.integer)) or n < 1 for n in (a, b, d)):
        raise ValueError("positive integer dimensions required")
    n = a * b
    if n % d:
        raise ValueError("output dimension must divide input dimension")
    unitary = np.asarray(unitary, dtype=complex)
    if unitary.shape != (n, n) or not np.allclose(
            unitary.conj().T @ unitary, np.eye(n), atol=1e-10, rtol=1e-10):
        raise ValueError("unitary matrix required")
    c = n // d
    branches = []
    for x in range(a):
        state = unitary[:, x*b:(x+1)*b].reshape(c, d, b) / np.sqrt(b)
        branches.append(pure_reduced(state, (c, d, b), (1, 2)))
    branches = np.asarray(branches)
    average = branches.mean(axis=0)
    target = np.eye(d*b) / (d*b)
    deviations = branches - target
    trace_norm = lambda value: float(np.abs(np.linalg.eigvalsh(value)).sum())
    square_norm = lambda value: float(np.vdot(value, value).real)
    return {
        "branches": branches,
        "average": average,
        "coherent_error": trace_norm(average-target),
        "classical_error": float(np.mean([trace_norm(v) for v in deviations])),
        "coherent_square_bound": d*b*square_norm(average-target),
        "classical_square_bound": d*b*float(np.mean([square_norm(v) for v in deviations])),
        "branch_variance": d*b*float(np.mean([square_norm(v-average) for v in branches])),
    }
