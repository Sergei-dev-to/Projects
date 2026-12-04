"""Finite-time vacuum bound for the full multimode Rabi Hamiltonian.

The proof is infinite-Fock-space. Sparse truncations here are independent
numerical checks, not replacements for that proof or physical detectors.
"""

import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from scipy.sparse.linalg import expm_multiply


def resource_bound(modes, cavity, spin, energy, time):
    """energy is S = sum(c_n**2 / omega_n), not full-model excess energy."""
    if (not isinstance(modes, (int, np.integer)) or isinstance(modes, bool)
            or modes < 1):
        raise ValueError("modes must be a positive integer")
    if not np.all(np.isfinite([cavity, spin, energy, time])):
        raise ValueError("parameters must be finite")
    if cavity <= 0 or energy < 0:
        raise ValueError("cavity must be positive and energy nonnegative")
    harmonic = np.sum(1 / np.arange(1, modes + 1, dtype=float))
    displacement = energy * harmonic / (modes * cavity)
    d1 = np.sqrt(-2 * np.expm1(-displacement / 2))
    d2 = np.sqrt(-2 * np.expm1(-2 * displacement))
    epsilon = 2 * d1 + abs(spin * time) * d2 / 2
    return {"g": np.sqrt(energy * cavity / modes),
            "displacement_squared": displacement,
            "vector_bound": epsilon,
            "simple_bound": (2 + abs(spin * time)) * np.sqrt(displacement),
            "field_trace_bound": min(1., epsilon),
            "alternative_trace_bound": min(1., 2 * epsilon)}


def rabi_hamiltonian(modes, cutoff, cavity, spin, energy):
    """Return Hf + Hspin + i sigma_x sum c_n(a_n^dagger-a_n) + S."""
    params = resource_bound(modes, cavity, spin, energy, 0)
    if (not isinstance(cutoff, (int, np.integer)) or isinstance(cutoff, bool)
            or cutoff < 2):
        raise ValueError("cutoff must be an integer >= 2")
    dim = cutoff ** modes
    field = sparse.csr_matrix((dim, dim), dtype=complex)
    coupling = field.copy()
    annihilator = sparse.diags(np.sqrt(np.arange(1, cutoff)), 1, format="csr")
    for mode in range(modes):
        op = sparse.kron(sparse.eye(cutoff ** mode),
                         sparse.kron(annihilator,
                                     sparse.eye(cutoff ** (modes-mode-1))),
                         format="csr")
        field += (mode + 1) * cavity * (op.getH() @ op)
        coupling += 1j * params["g"] * np.sqrt(mode + 1) * (op.getH() - op)
    sx = sparse.csr_matrix([[0., 1.], [1., 0.]])
    sz = sparse.diags([1., -1.], format="csr")
    return (sparse.kron(sparse.eye(2), field, format="csr")
            + sparse.kron(sx, coupling, format="csr")
            + sparse.kron(spin * sz / 2, sparse.eye(dim), format="csr")
            + energy * sparse.eye(2 * dim, format="csr"))


def vacuum_isometries(modes, cutoff, cavity, spin, energy, time):
    """Columns evolve each spin basis vector from vacuum, including +S phase."""
    hamiltonian = rabi_hamiltonian(modes, cutoff, cavity, spin, energy)
    dim = cutoff ** modes
    initial = np.zeros((2 * dim, 2), dtype=complex)
    initial[0, 0] = initial[dim, 1] = 1
    evolved = expm_multiply(-1j * time * hamiltonian, initial)
    free = initial @ np.diag(np.exp(-1j * time * spin * np.array([1., -1.]) / 2))
    return evolved, free


def field_trace_distance_from_vacuum(state):
    """State shape (source including any reference, field dimension)."""
    state = np.asarray(state, dtype=complex)
    density = np.einsum("si,sj->ij", state, state.conj())
    density[0, 0] -= 1
    return np.sum(np.abs(np.linalg.eigvalsh(density))) / 2


def sine_pulse_isometries(modes, cutoff, cavity, spin, energy, duration,
                          rtol=1e-10, atol=1e-12):
    """Effective-model mu(t)=sin(pi*t/T)^2; no electromagnetic control claim."""
    resource_bound(modes, cavity, spin, energy, duration)
    if duration <= 0:
        raise ValueError("duration must be positive")
    free_h = rabi_hamiltonian(modes, cutoff, cavity, spin, 0.)
    identity = sparse.eye(free_h.shape[0], format="csr")
    interaction = (rabi_hamiltonian(modes, cutoff, cavity, spin, energy)
                   - free_h - energy * identity)
    dim = cutoff ** modes
    initial = np.zeros((2*dim, 2), dtype=complex)
    initial[0, 0] = initial[dim, 1] = 1

    def rhs(time, vector):
        mu = np.sin(np.pi*time/duration)**2
        state = vector.reshape(2*dim, 2)
        return (-1j * (free_h @ state + mu * (interaction @ state)
                       + energy * mu**2 * state)).ravel()

    solution = solve_ivp(rhs, (0., duration), initial.ravel(), method="DOP853",
                         rtol=rtol, atol=atol, t_eval=[duration])
    if not solution.success:
        raise RuntimeError(solution.message)
    free = initial @ np.diag(np.exp(-1j*duration*spin*np.array([1., -1.])/2))
    result = solution.y[:, -1].reshape(2*dim, 2)
    return result, free
