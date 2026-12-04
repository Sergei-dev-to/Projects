"""Exact paired-mode quench and one-partner access; no spatial detector model."""

import numpy as np
from scipy.linalg import expm


TAU_Y = np.array([[0, -1j], [1j, 0]])


def pair_states(h0, vertex, epsilon, duration):
    """Conditional states in the initial ground/excited (vacuum/pair) basis."""
    h0 = np.asarray(h0, dtype=complex)
    vertex = np.asarray(vertex, dtype=complex)
    if h0.shape != (2, 2) or vertex.shape != (2, 2):
        raise ValueError("two-level Hermitian matrices required")
    if not np.allclose(h0, h0.conj().T) or not np.allclose(vertex, vertex.conj().T):
        raise ValueError("Hermitian matrices required")
    if not np.isfinite(epsilon) or not np.isfinite(duration) or duration < 0:
        raise ValueError("finite epsilon and nonnegative duration required")
    energies, basis = np.linalg.eigh(h0)
    if energies[1] - energies[0] <= 0:
        raise ValueError("initial two-level gap must be nonzero")
    initial = basis[:, 0]
    return tuple(basis.conj().T @ expm(-1j * duration * (h0 + sign*epsilon*vertex))
                 @ initial for sign in (-1, 1))


def physical_pair_states(h0, states):
    """Return physical empty/occupied pair amplitudes from energy-basis states.

    h0 uses the Nambu-compatible ordered physical basis (occupied, empty).
    This basis change mixes the two quasiparticle modes; it is not a channel
    acting on only one quasiparticle partner.
    """
    _, basis = np.linalg.eigh(h0)
    return tuple((basis @ state)[::-1] for state in states)


def quench_coefficients(h0, vertex, duration):
    """P_+/- = A epsilon^2 +/- B epsilon^3 + O(epsilon^4)."""
    energies, basis = np.linalg.eigh(h0)
    energy = (energies[1] - energies[0]) / 2
    if energy <= 0:
        raise ValueError("initial gap must be nonzero")
    v = basis.conj().T @ vertex @ basis
    alpha = abs(v[1, 0])**2
    beta = float((v[1, 1] - v[0, 0]).real / 2)
    f = np.sin(energy * duration)**2 / energy**2
    df = duration * np.sin(2 * energy * duration) / energy**2 \
        - 2 * np.sin(energy * duration)**2 / energy**3
    a, b = float(alpha * f), float(alpha * beta * df)
    return {"A": a, "B": b, "global_quadratic": 2*a,
            "partner_quartic": b*b/(2*a) if a > 0 else None}


def access_rates(states):
    """Per-pair overlap exponent and root-fidelity exponent of one partner."""
    minus, plus = states
    overlap = min(1.0, abs(np.vdot(minus, plus)))
    probabilities = np.clip([abs(minus[1])**2, abs(plus[1])**2], 0, 1)
    p, q = probabilities
    # Hellinger differences avoid subtracting a root fidelity close to one.
    loss = ((np.sqrt(p) - np.sqrt(q))**2
            + (np.sqrt(1-p) - np.sqrt(1-q))**2) / 2
    return {"probabilities": probabilities,
            "global_exponent": float(-np.log(overlap)) if overlap > 0 else np.inf,
            "partner_exponent": float(-np.log1p(-loss)) if loss < 1 else np.inf}


def repeated_access(states, count):
    """Data-processing bound for any receiver fed one partner per pair."""
    if not isinstance(count, int) or count < 1:
        raise ValueError("count must be a positive integer")
    rates = access_rates(states)
    global_exponent = count * rates["global_exponent"]
    partner_exponent = count * rates["partner_exponent"]
    return {"source_visibility": float(np.exp(-global_exponent)),
            "receiver_error_lower_bound": float(
                (1 - np.sqrt(-np.expm1(-2 * partner_exponent))) / 2),
            "global_exponent": global_exponent,
            "partner_exponent": partner_exponent}


def captured_pair_density(state, right, left):
    """Retain each channel with a branch-independent vacuum loss coupling.

    Both retained modes belong to one receiver. This is not a spatial map.
    Basis order is 00,01,10,11; vacuum/pair coherence is parity even.
    """
    if not all(np.isfinite(x) and 0 <= x <= 1 for x in (right, left)):
        raise ValueError("capture probabilities must lie in [0, 1]")
    state = np.asarray(state, dtype=complex)
    if state.shape != (2,) or not np.isclose(np.vdot(state, state), 1):
        raise ValueError("normalized vacuum/pair state required")
    a, c = state
    p = abs(c)**2
    rho = np.diag([abs(a)**2 + (1-right)*(1-left)*p,
                   (1-right)*left*p, right*(1-left)*p, right*left*p]).astype(complex)
    rho[0, 3] = np.sqrt(right*left)*a*c.conjugate()
    rho[3, 0] = rho[0, 3].conjugate()
    return rho


def captured_root_fidelity(states, right, left):
    """Exact block formula, using det of the even block analytically."""
    minus, plus = [captured_pair_density(s, right, left) for s in states]
    indices = np.ix_([0, 3], [0, 3])
    even = np.trace(minus[indices] @ plus[indices]).real
    p, q = [abs(s[1])**2 for s in states]
    even += 2*right*left*(1-right)*(1-left)*p*q
    odd = (right*(1-left) + (1-right)*left)*np.sqrt(p*q)
    return float(np.clip(np.sqrt(max(0, even)) + odd, 0, 1))
