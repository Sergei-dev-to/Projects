"""Unitary large-spin records versus same-space commuting approximations.

Known ingredients: spin Bott obstruction and a noisy Landau-Streater channel.
This is a criterion control, not emergent spatial geometry.
"""

import numpy as np
from scipy.special import comb


PAULI = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def spin_matrices(j):
    if j <= 0 or not np.isclose(2*j, round(2*j)):
        raise ValueError("j must be a positive integer or half integer")
    m = j - np.arange(round(2*j)+1)
    raising = np.diag(np.sqrt((j-m[1:])*(j+m[1:]+1)), 1)
    return np.array([(raising+raising.T)/2, (raising-raising.T)/(2*1j), np.diag(m)])


def coherent_state(j, direction):
    n = np.asarray(direction, dtype=float)
    n = n/np.linalg.norm(n)
    theta, phi = np.arccos(np.clip(n[2], -1, 1)), np.arctan2(n[1], n[0])
    size = round(2*j)
    k = np.arange(size+1)
    return (np.sqrt(comb(size, k))*np.cos(theta/2)**(size-k)
            *np.sin(theta/2)**k*np.exp(1j*k*phi))


def collision_coefficients(j, pulse):
    if j <= 0:
        raise ValueError("Positive spin required")
    upper, lower = np.exp(-1j*pulse), np.exp(1j*pulse*(j+1)/j)
    a = ((j+1)*upper+j*lower)/(2*j+1)
    b = j*(upper-lower)/(2*j+1)
    return a, b


def collision_kraus(j, pulse):
    a, b = collision_coefficients(j, pulse)
    matrices = spin_matrices(j)
    return np.concatenate([(a*np.eye(matrices.shape[1]))[None], b*matrices/j])


def joint_history(j, pulse, direction, collisions):
    """Exact small-system pure state, axes source then successive 4-level pairs."""
    state = coherent_state(j, direction)[:, None]
    kraus = collision_kraus(j, pulse)
    for _ in range(collisions):
        state = np.einsum("aij,jk->ika", kraus, state).reshape(len(state), -1)
    return state


def fragment_state(joint, collisions, selected):
    if len(set(selected)) != len(selected) or any(i < 0 or i >= collisions for i in selected):
        raise ValueError("Selected pair indices must be distinct and in range")
    keep = [i+1 for i in selected]
    rest = [i for i in range(collisions+1) if i not in keep]
    tensor = joint.reshape((joint.shape[0],)+(4,)*collisions)
    matrix = tensor.transpose(keep+rest).reshape(4**len(selected), -1)
    return matrix@matrix.conj().T


def ideal_probe(j, pulse, direction):
    a, b = collision_coefficients(j, pulse)
    vector = np.concatenate([[a], b*np.asarray(direction)])
    return vector/np.linalg.norm(vector)


def trace_distance(first, second):
    difference = first-second
    return np.sum(np.abs(np.linalg.eigvalsh((difference+difference.conj().T)/2)))/2


def helstrom_error(first, second):
    return (1-trace_distance(first, second))/2


def analytic_certificate(j, pulse, collisions, fragment_size, angle):
    """Sufficient record bounds; large j uses no large matrix allocation."""
    if collisions < fragment_size or fragment_size < 1 or collisions < 1:
        raise ValueError("Require 1 <= fragment size <= collision count")
    a, b = collision_coefficients(j, pulse)
    loss = abs(b)**2/j
    q = 1-loss
    overlap = (abs(a)**2+abs(b)**2*np.cos(angle))/q
    global_distance = np.sqrt(-np.expm1(collisions*np.log1p(-loss)))
    ideal_error = (1-np.sqrt(max(0, 1-abs(overlap)**(2*fragment_size))))/2
    return {
        "spin": j, "pulse": pulse, "collisions": collisions,
        "fragment_size": fragment_size, "angle": angle,
        "fragments": collisions//fragment_size,
        "single_step_product_fidelity_squared": q,
        "joint_product_trace_distance": global_distance,
        "ideal_fragment_error": ideal_error,
        "fragment_error_upper_bound": min(.5, ideal_error+global_distance),
        "source_operator_disturbance_upper_bound": min(2, 2*abs(pulse)*collisions/j),
        "commutator_norm": 1/j,
        "commuting_triple_distance_lower_bound": 1/3,
        "bott_index": 1,
    }


def bott_spectrum(j):
    x = spin_matrices(j)/j
    return np.linalg.eigvalsh(sum(np.kron(sigma, matrix) for sigma, matrix in zip(PAULI, x)))


def tomography_observables(j, pulse):
    """Fixed pair readouts with ideal means visibility*n_i; outcomes -1,0,+1."""
    a, b = collision_coefficients(j, pulse)
    magnitude = abs(a*b)
    phase = a*b.conjugate()/magnitude if magnitude > 0 else 1
    result = np.zeros((3, 4, 4), dtype=complex)
    for i in range(3):
        result[i, 0, i+1] = phase
        result[i, i+1, 0] = np.conjugate(phase)
    return result, 2*magnitude/(abs(a)**2+abs(b)**2)


def tomography_certificate(j, pulse, samples_per_axis, fragments, coordinate_error):
    """Uniform direction-estimation bound, not just pairwise discrimination."""
    if samples_per_axis < 1 or fragments < 1 or coordinate_error <= 0:
        raise ValueError("Positive sample count, fragment count, and error required")
    a, b = collision_coefficients(j, pulse)
    q = 1-abs(b)**2/j
    visibility = 2*abs(a*b)/q
    collisions = 3*samples_per_axis*fragments
    delta = np.sqrt(-np.expm1(collisions*np.log1p(-abs(b)**2/j)))
    ideal_failure = min(1, 6*np.exp(-samples_per_axis*visibility**2*coordinate_error**2/2))
    return {"spin": j, "collisions": collisions, "fragments": fragments,
            "samples_per_axis": samples_per_axis, "coordinate_error": coordinate_error,
            "visibility": visibility, "ideal_failure_upper_bound": ideal_failure,
            "joint_product_trace_distance": delta,
            "per_fragment_failure_upper_bound": min(1, ideal_failure+delta)}
