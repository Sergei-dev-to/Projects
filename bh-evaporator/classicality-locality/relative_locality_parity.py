"""Finite-cutoff checks of Lee's native finite-N Hamiltonian, not its saddle.

The analytic formulas concern t=0 Taylor coefficients. They do not establish
a time interval uniform in N, a relativistic cone, or record redundancy.
"""

from itertools import combinations
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from scipy.special import poch


def oscillator(cutoff):
    a = sparse.diags(np.sqrt(np.arange(1, cutoff)), 1, shape=(cutoff, cutoff))
    return (a + a.T) / np.sqrt(2), 1j * (a.T - a) / np.sqrt(2)


def tensor(items):
    result = items[0]
    for item in items[1:]:
        result = sparse.kron(result, item, format="csr")
    return result.tocsr()


def site_operators(flavors, cutoff):
    if flavors < 2 or cutoff < 2:
        raise ValueError("Need at least two flavors and two oscillator levels")
    q, p = oscillator(cutoff)
    eye = sparse.eye(cutoff, format="csr")
    qs, ps = [], []
    for a in range(flavors):
        qs.append(tensor([q if b == a else eye for b in range(flavors)]))
        ps.append(tensor([p if b == a else eye for b in range(flavors)]))
    return qs, ps


def two_site_hamiltonian(flavors, cutoff, coupling=1., kinetic=1., quartic=1.):
    qs, ps = site_operators(flavors, cutoff)
    dimension = cutoff**flavors
    eye = sparse.eye(dimension, format="csr")
    q2, p2 = [q @ q for q in qs], [p @ p for p in ps]
    radius2 = sum(q2)
    local = kinetic * sum(p2) + quartic / flavors * (radius2 @ radius2)
    cross = sparse.csr_matrix((dimension**2, dimension**2), dtype=complex)
    for a in range(flavors):
        for b in range(flavors):
            if a == b:
                continue
            local -= coupling / (flavors - 1) * (q2[a] @ p2[b])
            k = qs[a] @ ps[b]
            cross -= 2 * coupling / (flavors - 1) * sparse.kron(k, k, format="csr")
    full = sparse.kron(local, eye, format="csr") + sparse.kron(eye, local, format="csr") + cross
    return full.tocsr(), cross


def chirped_vacuum(cutoff, theta):
    """Projection of exp(i theta q^2/2)|0>; returns its missing norm too."""
    state = np.zeros(cutoff, dtype=complex)
    state[0] = (1 - .5j * theta)**(-.5)
    z = 1j * theta / (2 - 1j * theta)
    for n in range(0, cutoff - 2, 2):
        state[n + 2] = state[n] * z * np.sqrt((n + 1) / (n + 2))
    norm2 = np.vdot(state, state).real
    return state / np.sqrt(norm2), max(0., 1 - norm2)


def initial_state(flavors, cutoff, theta=0.):
    single, _ = chirped_vacuum(cutoff, theta)
    source = single
    for _ in range(flavors - 1):
        source = np.kron(source, single)
    receiver = np.zeros(cutoff**flavors)
    receiver[0] = 1
    return np.kron(source, receiver)


def receiver_odd_mask(flavors, cutoff, accessed=None):
    if accessed is None:
        accessed = flavors
    if not 0 <= accessed <= flavors:
        raise ValueError("Invalid receiver fragment size")
    indices = np.arange(cutoff**flavors)
    odd = np.zeros_like(indices, dtype=bool)
    for a in range(accessed):
        odd |= ((indices // cutoff**(flavors - 1 - a)) % cutoff) % 2 == 1
    return odd


def odd_probability(state, flavors, cutoff, accessed=None):
    joint = state.reshape(cutoff**flavors, cutoff**flavors)
    mask = receiver_odd_mask(flavors, cutoff, accessed)
    return float(np.sum(np.abs(joint[:, mask])**2))


def parity_rate(flavors, theta=0., coupling=1., accessed=None):
    """Coefficient of t^2, not a probability at finite time."""
    if accessed is None:
        accessed = flavors
    if flavors < 2 or not 0 <= accessed <= flavors:
        raise ValueError("Invalid flavor counts")
    touching_pairs = accessed * (2 * flavors - accessed - 1) / 2
    return coupling**2 * (1 + theta**2) * touching_pairs / (flavors - 1)**2


def source_energy_cost(flavors, theta, coupling=1., kinetic=1.):
    return flavors * theta**2 * (2 * kinetic - coupling) / 4


def radial_phase_changes(flavors, derivative_coefficients, coupling=1., kinetic=1.):
    """Apply exp(i f(s)), s=sum(q_a^2), to the source Gaussian.

    Coefficients specify f'(s) in increasing powers. Results are exact
    Gaussian moment formulas, not an evolution or a finite-time bound.
    """
    if flavors < 2:
        raise ValueError("Need at least two flavors")
    squared = np.polynomial.polynomial.polymul(derivative_coefficients, derivative_coefficients)
    weighted = [sum(value * poch(flavors / 2, degree + power)
                    for degree, value in enumerate(squared)) for power in [1, 2]]
    kinetic_change = 4 * kinetic * weighted[0]
    hopping_change = -4 * coupling * weighted[1] / (flavors + 2)
    signal_rate = 8 * coupling**2 * weighted[1] / ((flavors - 1) * (flavors + 2))
    return {"kinetic": kinetic_change, "onsite_hopping": hopping_change,
            "total_energy": kinetic_change + hopping_change, "signal_rate": signal_rate}


def vacuum_cross_tangent(flavors, cutoff, coupling=1.):
    dimension = cutoff**flavors
    result = np.zeros((dimension, dimension), dtype=complex)
    for a, b in combinations(range(flavors), 2):
        index = cutoff**(flavors - 1 - a) + cutoff**(flavors - 1 - b)
        result[index, index] = coupling / (flavors - 1)
    return result.ravel()


def symmetric_cross_excitation(flavors, cutoff, count):
    """Symmetric state with `count` flavors excited once at both sites."""
    if not 0 <= count <= flavors:
        raise ValueError("Invalid excitation count")
    dimension = cutoff**flavors
    result = np.zeros((dimension, dimension), dtype=complex)
    for active in combinations(range(flavors), count):
        index = sum(cutoff**(flavors - 1 - a) for a in active)
        result[index, index] = 1
    return result.ravel() / np.linalg.norm(result)


def report():
    theta = .3
    print("Analytic t^2 signal coefficient, theta=.3, R=U=1")
    for flavors in [2, 4, 16, 64, 256]:
        full = parity_rate(flavors, theta) - parity_rate(flavors)
        one = parity_rate(flavors, theta, accessed=1) - parity_rate(flavors, accessed=1)
        print(f"N={flavors:3d} full={full:.9f} one={one:.9f} energy={source_energy_cost(flavors, theta):.6f}")
    flavors, cutoff = 2, 10
    h, _ = two_site_hamiltonian(flavors, cutoff)
    for time in [.002, .001, .0005]:
        probabilities = []
        for phase in [0., theta]:
            state = expm_multiply(-1j * time * h, initial_state(flavors, cutoff, phase))
            probabilities.append(odd_probability(state, flavors, cutoff))
        print(f"t={time:.4g} measured_signal/t^2={(probabilities[1]-probabilities[0])/time**2:.9f}")


if __name__ == "__main__":
    report()
