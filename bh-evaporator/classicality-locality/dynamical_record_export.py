"""Exact free-source record export: known measurement and twisting physics.

H = p^2/(2M) + (kappa/T)*r*sum(n_j), during a rectangular effective pulse.
The fast valley has already been eliminated. This does not validate that
elimination for an arbitrarily short pulse or produce emergent geometry.
"""

import numpy as np

from supersymmetric_valley import oscillator


def meter_state(mean, width, mass, duration, kappa, records, mean_momentum=0.0):
    if width <= 0 or mass <= 0 or duration <= 0 or not 1 <= records <= 12:
        raise ValueError("Positive scales and 1 <= records <= 12 required")
    n = np.array([i.bit_count() for i in range(2**records)])
    beta = kappa * duration / (2 * mass)
    gamma = kappa**2 * duration / (12 * mass)
    phase = kappa * mean + beta * mean_momentum
    variance = kappa**2 * width**2 + beta**2 / (4 * width**2)
    difference = n[:, None] - n[None, :]
    rho = np.exp(-1j * difference * phase - difference**2 * variance / 2
                 + 1j * gamma * (n[:, None]**2 - n[None, :]**2)) / 2**records
    return rho


def one_meter(rho):
    rest = len(rho) // 2
    return np.trace(rho.reshape(2, rest, 2, rest), axis1=1, axis2=3)


def receiver_error(mean_difference, width, mass, duration, kappa, records):
    beta = kappa * duration / (2 * mass)
    gamma = kappa**2 * duration / (12 * mass)
    visibility = np.exp(-(kappa**2 * width**2 + beta**2/(4 * width**2)) / 2)
    visibility *= abs(np.cos(gamma))**(records - 1)
    return float((1 - visibility * abs(np.sin(kappa * mean_difference / 2))) / 2)


def fock_meter_state(mean, width, mass, duration, kappa, records, cutoff=100):
    """Independent direct unitary evolution in a source oscillator basis."""
    q, p = oscillator(cutoff, omega=1 / (2 * width**2))
    r = q + mean * np.eye(cutoff)
    branches = []
    for n in range(records + 1):
        hamiltonian = p @ p / (2 * mass) + (kappa / duration) * n * r
        values, vectors = np.linalg.eigh(hamiltonian)
        branches.append(vectors @ (np.exp(-1j * values * duration) * vectors[0, :].conj()))
    columns = np.column_stack([branches[i.bit_count()] for i in range(2**records)])
    return columns.T @ columns.conj() / 2**records


def source_moments(mean, width, mass, duration, kappa, records):
    return {"mean_position": mean - kappa * records * duration / (4 * mass),
            "position_variance": width**2 + duration**2/(4*mass**2*width**2)
                                 + kappa**2*duration**2*records/(16*mass**2),
            "mean_momentum": -kappa*records/2,
            "momentum_variance": 1/(4*width**2) + kappa**2*records/4}
