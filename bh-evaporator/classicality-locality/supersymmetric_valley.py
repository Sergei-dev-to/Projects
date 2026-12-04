"""Known supersymmetric flat-valley toy model, in H=Q^2/2 normalization.

Q = sigma_x*p_r/sqrt(M) + sigma_y*p_y + sigma_z*g*r*y.
The clamped fast Hamiltonian alone need not be positive: radial kinetic
energy is part of the positive full Hamiltonian.
"""

import numpy as np


SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.diag([1, -1]).astype(complex)


def oscillator(cutoff, omega=1.0):
    a = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
    return (a + a.T) / np.sqrt(2 * omega), -1j * np.sqrt(omega / 2) * (a - a.T)


def fast_check(radius, mass=1.0, coupling=1.0, cutoff=20):
    if radius <= 0 or mass <= 0 or coupling <= 0 or cutoff < 4:
        raise ValueError("Positive parameters and cutoff >=4 required")
    omega = coupling * radius
    y, _ = oscillator(cutoff, omega)
    h0 = np.kron(np.diag(omega * (np.arange(cutoff) + 0.5)), np.eye(2))
    h0 += np.kron(np.eye(cutoff), omega * SX / 2).real
    interaction = -coupling * np.kron(y, SY) / (2 * np.sqrt(mass))
    values, vectors = np.linalg.eigh(h0)
    initial = vectors[:, 0]
    strengths = np.abs(vectors[:, 1:].conj().T @ interaction @ initial)**2
    second_order = -np.sum(strengths / (values[1:] - values[0]))
    geometric = 1 / (16 * mass * radius**2)
    exact = np.linalg.eigvalsh(h0 + interaction)[0]
    return {"radius": radius, "fast_vacuum_energy": float(values[0]),
            "second_order_spin_correction": float(second_order),
            "born_huang_term": geometric,
            "leading_scalar_sum": float(second_order + geometric),
            "clamped_fast_lowest_energy": float(exact),
            "residual_after_leading_geometric_term": float(exact + geometric),
            "conditional_qfi_leading": 1 / (2 * radius**2)}


def supercharge_check(cutoff=8, mass=1.0, coupling=1.0):
    r, pr = oscillator(cutoff)
    y, py = oscillator(cutoff)
    identity = np.eye(cutoff)
    r, pr = np.kron(r, identity), np.kron(pr, identity)
    y, py = np.kron(identity, y), np.kron(identity, py)
    charge = (np.kron(pr / np.sqrt(mass), SX) + np.kron(py, SY)
              + coupling * np.kron(r @ y, SZ))
    expanded = (np.kron(pr @ pr / mass + py @ py + coupling**2 * r @ r @ y @ y, np.eye(2))
                + coupling * np.kron(r, SX) - coupling * np.kron(y, SY) / np.sqrt(mass)) / 2
    low = [2 * (i * cutoff + j) + spin for i in range(cutoff - 2)
           for j in range(cutoff - 2) for spin in range(2)]
    difference = (charge @ charge / 2 - expanded)[np.ix_(low, low)]
    return float(np.max(np.abs(difference)))
