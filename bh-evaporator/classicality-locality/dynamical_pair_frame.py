"""One physical fermion pair coupled to a dynamical Ising sign.

This is a spectral diagnostic with a supplied pairing scale and sign spin,
not a microscopic theory of condensate formation or spatial propagation.
"""

import numpy as np


def model(xi, real_pairing, signed_pairing, tunneling):
    if not all(np.isfinite(x) for x in (xi, real_pairing, signed_pairing, tunneling)):
        raise ValueError("finite parameters required")
    if tunneling < 0:
        raise ValueError("nonnegative sign tunneling required")
    eye = np.eye(2)
    x = np.array([[0, 1], [1, 0]])
    z = np.diag([1, -1])
    lower = np.array([[0, 1], [0, 0]])
    r, l = np.kron(lower, eye), np.kron(z, lower)
    pair = r.conj().T @ l.conj().T
    normal = xi*(r.conj().T @ r + l.conj().T @ l - np.eye(4))
    h = np.kron(eye, normal + real_pairing*(pair+pair.conj().T))
    h = h + np.kron(z, 1j*signed_pairing*(pair.conj().T-pair))
    h = h + tunneling*np.kron(x, np.eye(4))
    return h, np.kron(eye, r)


def addition_removal_spectrum(xi, real_pairing, signed_pairing, tunneling):
    """Positive excitation energies, summing addition and removal of R.

    Equal averaging over an exactly degenerate ground subspace defines the
    zero-temperature symmetric state. Individual zero weights are retained.
    """
    h, r = model(xi, real_pairing, signed_pairing, tunneling)
    energies, vectors = np.linalg.eigh(h)
    ground = vectors[:, np.isclose(energies, energies[0], rtol=0, atol=1e-12)]
    weights = np.zeros(8)
    for op in (r, r.conj().T):
        matrix_elements = vectors.conj().T @ op @ ground
        weights += np.sum(abs(matrix_elements)**2, axis=1)/ground.shape[1]
    return energies-energies[0], weights


def analytic_poles(xi, real_pairing, signed_pairing, tunneling):
    """Exact two-pole energies and summed addition/removal weights."""
    base = np.hypot(xi, real_pairing)
    length = np.hypot(base+tunneling, signed_pairing)
    if length == 0:
        return np.array([0.0, 0.0]), np.array([0.5, 0.5])
    # Stable evaluation of length - tunneling near the transverse node.
    low = (base*base+2*base*tunneling+signed_pairing**2)/(length+tunneling)
    weight = (1+(base+tunneling)/length)/2
    return np.array([low, length+tunneling]), np.array([weight, 1-weight])
