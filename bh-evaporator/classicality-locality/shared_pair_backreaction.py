"""Shared sign dynamics, paired-mode records, and physical probe spectra.

Exact in the permutation-symmetric even-parity bath sector. Physical
fragment readout is twirled over its total particle number. Laboratory
momentum structure and mean-field pairing remain supplied.
"""

from math import comb

import numpy as np

from spin_record_rigidity import spin_matrices


X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])


def environment(count, energy, coupling, tunneling):
    """Q tensor symmetric bath, with fixed per-mode energy and coupling."""
    if not isinstance(count, int) or count < 0:
        raise ValueError("nonnegative integer mode count required")
    if not all(np.isfinite(v) for v in (energy, coupling, tunneling)):
        raise ValueError("finite parameters required")
    if energy <= 0 or tunneling < 0:
        raise ValueError("positive mode energy and nonnegative tunneling required")
    jx, _, jz = spin_matrices(count/2) if count else np.zeros((3, 1, 1))
    return (2*energy*np.kron(np.eye(2), jz)
            + 2*coupling*np.kron(Z, jx)
            + tunneling*np.kron(X, np.eye(count+1)))


def shared_spectrum(count, energy, coupling, tunneling, xi, a, d):
    """Physical probe addition/removal weights and conditional bath states.

    The probe is another paired mode with the same Q_z vertex. Its odd
    sectors retain the full Q+bath Hamiltonian, not a fitted Omega_eff.
    """
    h_env = environment(count, energy, coupling, tunneling)
    qz = np.kron(Z, np.eye(count+1))
    even = np.kron(h_env, np.eye(2)) + np.kron(np.eye(len(h_env)), xi*Z+a*X)
    even = even + np.kron(qz, d*Y)
    e_even, v_even = np.linalg.eigh(even)
    ground = v_even[:, np.isclose(e_even, e_even[0], rtol=0, atol=1e-12)]
    e_odd, v_odd = np.linalg.eigh(h_env)
    weights = np.zeros(len(e_odd))
    conditional = [np.zeros((count+1, count+1), complex) for _ in range(2)]
    for state in ground.T:
        components = state.reshape(len(h_env), 2)
        weights += np.sum(abs(v_odd.conj().T @ components)**2, axis=1)/len(ground.T)
        for q in range(2):
            psi = components.reshape(2, count+1, 2)[q]
            conditional[q] += psi @ psi.conj().T/len(ground.T)
    priors = np.array([np.trace(rho).real for rho in conditional])
    conditional = [rho/p for rho, p in zip(conditional, priors)]
    return {"energies": e_odd-e_even[0], "weights": weights,
            "conditional_bath": conditional, "priors": priors,
            "source_gap": e_odd[1]-e_odd[0] if len(e_odd) > 1 else 0,
            "even_ground_energy": e_even[0], "odd_ground_energy": e_odd[0]}


def symmetric_fragment(rho, count, fragment):
    """Partial trace of a symmetric N-qubit state in the Dicke basis."""
    if not 0 <= fragment <= count or rho.shape != (count+1, count+1):
        raise ValueError("valid Dicke density and fragment size required")
    result = np.zeros((fragment+1, fragment+1), complex)
    for rest in range(count-fragment+1):
        factors = np.array([np.sqrt(comb(fragment, k)*comb(count-fragment, rest)
                                     /comb(count, k+rest)) for k in range(fragment+1)])
        block = rho[rest:rest+fragment+1, rest:rest+fragment+1]
        result += block*np.outer(factors, factors)
    return result


def dicke_embedding(count):
    """Small explicit isometry, used only for fragment rotations and tests."""
    result = np.zeros((2**count, count+1))
    for k in range(2**count):
        downs = k.bit_count()
        result[k, downs] = 1/np.sqrt(comb(count, downs))
    return result


def physical_rotation(xi, a, sign):
    """W^dagger (xi Z+a X) W=E Z and W^dagger sign Y W=X."""
    energies, vectors = np.linalg.eigh(xi*Z+a*X)
    if energies[1] <= 0 or sign not in (-1, 1):
        raise ValueError("nonzero normal energy and sign +/-1 required")
    w = vectors[:, ::-1].astype(complex)
    phase = (w.conj().T @ (sign*Y) @ w)[0, 1]
    w[:, 1] *= phase.conjugate()
    return w


def number_conserving_fragment(rho, count, pairs_per_sign, xi, a):
    """L positive and L negative p_y blocks, restricted to number observables.

    Each paired block represents two physical fermion modes. This fragment
    is a momentum collection, not a compact spatial receiver.
    """
    length = pairs_per_sign
    if not isinstance(length, int) or length < 1 or 2*length > count or length > 8:
        raise ValueError("require 1 <= L <= 8 and 2L <= mode count")
    small = symmetric_fragment(rho, count, 2*length)
    split = np.zeros(((length+1)**2, 2*length+1))
    for i in range(length+1):
        for j in range(length+1):
            split[i*(length+1)+j, i+j] = np.sqrt(
                comb(length, i)*comb(length, j)/comb(2*length, i+j))
    small = split @ small @ split.T
    embedding = dicke_embedding(length)
    rotations = []
    for sign in (1, -1):
        w = physical_rotation(xi, a, sign)
        full = np.array([[1]])
        for _ in range(length):
            full = np.kron(full, w)
        rotations.append(embedding.T @ full @ embedding)
    rotation = np.kron(*rotations)
    physical = rotation @ small @ rotation.conj().T
    downs = np.add.outer(np.arange(length+1), np.arange(length+1)).ravel()
    return physical*(downs[:, None] == downs[None, :])


def fragment_error(result, count, pairs_per_sign, xi, a):
    """Helstrom error using only number-conserving fragment observables."""
    states = [number_conserving_fragment(rho, count, pairs_per_sign, xi, a)
              for rho in result["conditional_bath"]]
    weighted = result["priors"][0]*states[0]-result["priors"][1]*states[1]
    return float((1-np.abs(np.linalg.eigvalsh(weighted)).sum())/2)
