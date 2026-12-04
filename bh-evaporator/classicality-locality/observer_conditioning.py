"""Finite-dimensional audit of coarse versus coherent conditioning.

The frame sums reproduce the literal contractions in 2602.13387v3,
Eqs. (4.6) and (5.5). This is not a gravitational dynamics simulation.
"""

import json

import numpy as np


def conditioning_effect(frame, coherent=False):
    """Columns are orthonormal unresolved microstates for one outcome."""
    frame = np.asarray(frame, dtype=complex)
    if frame.ndim != 2 or not frame.shape[1]:
        raise ValueError("Expected a nonempty matrix of orthonormal columns")
    if not np.allclose(frame.conj().T @ frame, np.eye(frame.shape[1]),
                       atol=1e-12, rtol=1e-12):
        raise ValueError("Microstate columns must be orthonormal")
    if coherent:
        vector = frame.sum(axis=1)
        return np.outer(vector, vector.conj())
    return frame @ frame.conj().T


def relative_weights(rho, effects):
    """Normalize positive weights; do not assume the effects form a POVM."""
    rho = np.asarray(rho, dtype=complex)
    weights = np.array([np.trace(rho @ effect) for effect in effects])
    if np.max(np.abs(weights.imag)) > 1e-10 or np.min(weights.real) < -1e-10:
        raise ValueError("Weights must be real and nonnegative")
    weights = np.maximum(weights.real, 0)
    if weights.sum() <= 0:
        raise ValueError("Conditioning has zero total weight")
    return weights / weights.sum()


def outcome_embedding(frames):
    """Literal coefficient-to-vector embedding used by coherent sums."""
    for frame in frames:
        conditioning_effect(frame)
    return np.column_stack([np.sum(frame, axis=1) for frame in frames])


def gaussian_weight_moments(effect, environment_dimension):
    """Exact unnormalized moments for D independent real N(0,I) vectors.

    W = sum_mu z_mu.T E z_mu. No averaging of normalized ratios is done.
    These standard Gaussian identities diagnose contraction rank only.
    """
    effect = np.asarray(effect)
    if effect.ndim != 2 or effect.shape[0] != effect.shape[1]:
        raise ValueError("Expected a square real symmetric positive matrix")
    if np.max(np.abs(effect.imag)) > 1e-12:
        raise ValueError("This moment formula uses a real symmetric effect")
    effect = effect.real
    if not np.allclose(effect, effect.T, atol=1e-12, rtol=1e-12):
        raise ValueError("Effect must be symmetric")
    if np.linalg.eigvalsh(effect).min() < -1e-12:
        raise ValueError("Effect must be positive")
    if (isinstance(environment_dimension, bool)
            or not isinstance(environment_dimension, (int, np.integer))
            or environment_dimension < 1):
        raise ValueError("Environment dimension must be a positive integer")
    trace = float(np.trace(effect))
    square_trace = float(np.trace(effect @ effect))
    if trace <= 0:
        raise ValueError("Effect must have positive trace")
    mean = environment_dimension * trace
    variance = 2 * environment_dimension * square_trace
    return {"mean": mean, "variance": variance,
            "relative_variance": variance / mean**2,
            "effective_rank": trace**2 / square_trace}


def audit_example():
    frame_x, frame_y = np.eye(3)[:, :2], np.eye(3)[:, 2:]
    reversed_x = frame_x @ np.diag([1, -1])
    vector = np.ones(3) / np.sqrt(3)
    rho = np.outer(vector, vector)
    report = {}
    for name, coherent in (("coarse", False), ("coherent", True)):
        for sign, frame in (("original", frame_x), ("rephased", reversed_x)):
            effects = [conditioning_effect(frame, coherent),
                       conditioning_effect(frame_y, coherent)]
            report[name + "_" + sign] = relative_weights(rho, effects).tolist()
        report[name + "_moments_D1"] = gaussian_weight_moments(
            conditioning_effect(frame_x, coherent), 1)
    return report


if __name__ == "__main__":
    print(json.dumps(audit_example(), indent=2))
