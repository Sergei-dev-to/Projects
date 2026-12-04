"""Positivity gate: a single-system warp is not an apparatus channel.

Finite-dimensional checks of standard Schur-multiplier positivity. Neither
the chosen smearing nor the positivity threshold is an emergent physical law.
"""

import json
from pathlib import Path

import numpy as np


def phase_matrix(charges, kappa):
    charges = np.asarray(charges, dtype=float)
    return kappa * (np.outer(charges[:, 1], charges[:, 0]) - np.outer(charges[:, 0], charges[:, 1]))


def warp_kernel(charges, kappa):
    return np.exp(1j * phase_matrix(charges, kappa))


def apparatus_kernel(charges, pointer_charges, probabilities, kappa):
    charges, pointer = np.asarray(charges), np.asarray(pointer_charges)
    probabilities = np.asarray(probabilities, dtype=float)
    if np.any(probabilities < 0) or not np.isclose(probabilities.sum(), 1):
        raise ValueError("pointer probabilities must be a probability distribution")
    phases = kappa * (np.outer(charges[:, 1], pointer[:, 0]) - np.outer(charges[:, 0], pointer[:, 1]))
    amplitudes = np.exp(1j * phases) * np.sqrt(probabilities)
    return amplitudes @ amplitudes.conj().T


def triangle_phase(charges, kappa):
    phases = phase_matrix(charges, kappa)
    return float(np.angle(np.exp(1j * (phases[0, 1] + phases[1, 2] + phases[2, 0]))))


def coherence_limit(loop_phase):
    """Largest common off-diagonal factor making the three-charge kernel PSD."""
    principal = abs(np.angle(np.exp(1j * loop_phase)))
    return float(-1 / (2 * np.cos((2 * np.pi + principal) / 3)))


def example():
    rapidities = np.array([-1., 0., 1.])
    charges = np.column_stack((np.cosh(rapidities), np.sinh(rapidities)))
    kappa = np.pi / (2 * np.sinh(1.) * (np.cosh(1.) - 1))
    kernel = warp_kernel(charges, kappa)
    physical = apparatus_kernel(charges, charges, [1/3] * 3, kappa)
    loop = triangle_phase(charges, kappa)
    return {"classification": "known positivity constraint; rejects warp/channel identification",
            "kappa": float(kappa), "triangle_phase": loop,
            "warped_rank_one_effect_eigenvalues": np.linalg.eigvalsh(kernel / 3).tolist(),
            "actual_reduced_channel_effect_eigenvalues": np.linalg.eigvalsh(physical / 3).tolist(),
            "uniform_coherence_limit": coherence_limit(loop),
            "noise_model_is_chosen_not_derived": True}


if __name__ == "__main__":
    result = example()
    Path(__file__).with_name("warped_measurement_gate_results.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
