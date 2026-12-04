"""Retarded flat-space electric-dipole transfer factors, c=epsilon0=1.

These are kernels for the far-zone embedding, not a full detector/noise
channel or a Schwarzschild Maxwell solution.
"""

import numpy as np


def electric_dipole_transfer(displacement, omega):
    """E(omega)=G(omega) p(omega), with transform integral exp(i omega t)."""
    displacement = np.asarray(displacement, dtype=float)
    radius = np.linalg.norm(displacement)
    if displacement.shape != (3,) or radius <= 0:
        raise ValueError("A nonzero three-dimensional separation is required")
    normal = displacement/radius
    nn = np.outer(normal, normal)
    omega = np.asarray(omega)
    return (np.exp(1j*omega*radius)[..., None, None]/(4*np.pi)
            *((1-1j*omega*radius)[..., None, None]*(3*nn-np.eye(3))/radius**3
              -omega[..., None, None]**2*(nn-np.eye(3))/radius))


def null_axis(source, receiver, dipole_direction):
    """Known geometry sets polarization; the unknown source sign is not used."""
    source, receiver = np.asarray(source), np.asarray(receiver)
    direction = np.asarray(dipole_direction)
    direct = (electric_dipole_transfer(receiver-source, 0)@direction).real
    body = (electric_dipole_transfer(receiver, 0)@direction).real
    if direct@direct == 0:
        raise ValueError("Nonzero source dipole required")
    axis = body-direct*(body@direct)/(direct@direct)
    norm = np.linalg.norm(axis)
    if norm <= 1e-12*np.linalg.norm(body):
        raise ValueError("This location cannot separate the two static directions")
    return axis/norm


def response_paths(source, receiver, direction, axis, omega, susceptibility):
    """Direct and body-scattered transfer, for an isotropic dipole response."""
    source, receiver = np.asarray(source), np.asarray(receiver)
    direction, axis = np.asarray(direction), np.asarray(axis)
    direct = np.einsum("i,...ij,j->...", axis,
                       electric_dipole_transfer(receiver-source, omega), direction)
    scattered = np.einsum("i,...ij,...jk,k->...", axis,
                          electric_dipole_transfer(receiver, omega),
                          electric_dipole_transfer(-source, omega), direction)*susceptibility
    return direct, scattered
