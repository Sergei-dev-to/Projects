"""Unitary information transfer in a frozen SU(2) transverse fast sector.

Two target directions, each a color doublet, with residual SO(2) Gauss charge
zero. H = omega*(N+2) + (g^2/(2*omega^2))*det(Q)^2, omega=g*r.
The background separation is held fixed; this is not full BFSS dynamics.
"""

import argparse
from functools import lru_cache
import itertools
import json
from pathlib import Path

import numpy as np
from scipy import sparse


def occupation_basis(cutoff):
    return sorted((state for state in itertools.product(range(cutoff + 1), repeat=4)
                   if sum(state) <= cutoff), key=lambda state: (sum(state), state))


def annihilators(basis):
    lookup = {state: i for i, state in enumerate(basis)}
    result = []
    for mode in range(4):
        rows, cols, data = [], [], []
        for col, state in enumerate(basis):
            if state[mode]:
                target = list(state)
                target[mode] -= 1
                rows.append(lookup[tuple(target)])
                cols.append(col)
                data.append(np.sqrt(state[mode]))
        result.append(sparse.csr_matrix((data, (rows, cols)), shape=(len(basis), len(basis))))
    return result


@lru_cache(maxsize=4)
def sector(cutoff=8):
    if cutoff < 4 or cutoff % 2:
        raise ValueError("An even cutoff >= 4 is required")
    # Extra shells retain all intermediate states in the quartic polynomial.
    extended = occupation_basis(cutoff + 4)
    operators = annihilators(extended)
    q = [(a + a.T) / np.sqrt(2) for a in operators]
    determinant = q[0] @ q[3] - q[1] @ q[2]
    quartic = determinant @ determinant
    squeeze = 0.25j * sum((a.T @ a.T - a @ a for a in operators),
                          sparse.csr_matrix(quartic.shape))
    radius_squared = sum((x @ x for x in q), sparse.csr_matrix(quartic.shape))
    charge = -1j * (operators[0].T @ operators[1] - operators[1].T @ operators[0]
                   + operators[2].T @ operators[3] - operators[3].T @ operators[2])
    keep = [i for i, state in enumerate(extended) if sum(state) <= cutoff and sum(state) % 2 == 0]
    basis = [extended[i] for i in keep]
    occupation = np.asarray(basis)
    number = occupation.sum(axis=1)
    quartic = quartic[np.ix_(keep, keep)].toarray()
    charge = charge[np.ix_(keep, keep)].toarray()
    squeeze = squeeze[np.ix_(keep, keep)].toarray()
    radius_squared = radius_squared[np.ix_(keep, keep)].toarray()
    columns, shell_labels = [], []
    for total in range(0, cutoff + 1, 2):
        shell = np.flatnonzero(number == total)
        eigenvalues, eigenvectors = np.linalg.eigh(charge[np.ix_(shell, shell)])
        singlets = eigenvectors[:, np.abs(eigenvalues) < 1e-10]
        for vector in singlets.T:
            embedded = np.zeros(len(basis), dtype=complex)
            embedded[shell] = vector
            columns.append(embedded)
            shell_labels.append(total)
    embedding = np.column_stack(columns)
    potential = embedding.conj().T @ quartic @ embedding
    shell_labels = np.asarray(shell_labels)
    resonance = potential * (shell_labels[:, None] == shell_labels[None, :])
    initial = np.zeros((len(basis), 2), dtype=complex)
    initial[basis.index((0, 0, 0, 0)), 0] = 1
    initial[basis.index((2, 0, 0, 0)), 1] = 1 / np.sqrt(2)
    initial[basis.index((0, 2, 0, 0)), 1] = 1 / np.sqrt(2)
    pair_receiver = np.zeros(len(basis))
    pair_receiver[basis.index((0, 0, 2, 0))] = 1 / np.sqrt(2)
    pair_receiver[basis.index((0, 0, 0, 2))] = 1 / np.sqrt(2)
    return {
        "basis": basis, "embedding": embedding, "charge": charge,
        "quartic_full": quartic, "potential": potential, "resonance": resonance,
        "number": shell_labels, "initial": embedding.conj().T @ initial,
        "receiver_number": occupation[:, 2:].sum(axis=1),
        "squeeze": embedding.conj().T @ squeeze @ embedding,
        "radius_squared": embedding.conj().T @ radius_squared @ embedding,
        "pair_receiver": embedding.conj().T @ pair_receiver,
    }


def evolve_observables(r, times, coupling=1.0, cutoff=8, resonant=False, interaction=True):
    if r <= 0 or coupling <= 0:
        raise ValueError("Positive separation and coupling required")
    data = sector(cutoff)
    omega, strength = coupling * r, 1 / (2 * r**2)
    hamiltonian = np.diag(omega * (data["number"] + 2)).astype(complex)
    if interaction:
        hamiltonian += strength * data["resonance" if resonant else "potential"]
    values, vectors = np.linalg.eigh(hamiltonian)
    initial = vectors.conj().T @ data["initial"]
    rows = []
    for time in np.atleast_1d(times):
        evolved = vectors @ (np.exp(-1j * (values - values[0]) * time)[:, None] * initial)
        amplitudes = data["embedding"] @ evolved
        weights = np.abs(amplitudes)**2
        distributions = np.array([weights[data["receiver_number"] == n].sum(axis=0)
                                  for n in range(cutoff + 1)])
        error = 0.5 - 0.25 * np.abs(distributions[:, 0] - distributions[:, 1]).sum()
        receiver_mean = np.arange(cutoff + 1) @ distributions
        outside_shell = [float(np.sum(np.abs(evolved[data["number"] != n, i])**2))
                         for i, n in enumerate((0, 2))]
        rows.append({
            "time": float(time), "scaled_time": float(strength * time),
            "receiver_error": float(error),
            "receiver_mean_vacuum": float(receiver_mean[0]),
            "receiver_mean_pair": float(receiver_mean[1]),
            "shell_leakage": outside_shell,
            "norm_error": float(np.max(np.abs(weights.sum(axis=0) - 1))),
        })
    return rows


def scan():
    results = []
    scaled = np.array([0, 0.5, 1, 2, np.pi, 2 * np.pi])
    for r in (2, 4, 8, 16):
        exact = evolve_observables(r, 2 * r**2 * scaled)
        fine = evolve_observables(r, 2 * r**2 * scaled, cutoff=10)
        resonant = evolve_observables(r, 2 * r**2 * scaled, resonant=True)
        results.append({
            "r": r, "omega": r, "quartic_strength": 1 / (2 * r**2),
            "epsilon": 1 / (2 * r**3),
            "one_fast_time": evolve_observables(r, [1/r])[0],
            "scaled_dynamics": exact,
            "max_cutoff_error": max(abs(a["receiver_error"] - b["receiver_error"]) for a, b in zip(exact, fine)),
            "max_resonant_error": max(abs(a["receiver_error"] - b["receiver_error"]) for a, b in zip(exact, resonant)),
            "resonant_receiver_errors": [row["receiver_error"] for row in resonant],
        })
    return {"scope": "Frozen-background residual-gauge-invariant fast-sector transfer, not a thermalization or gravity simulation",
            "results": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    payload = json.dumps(scan(), indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(payload)
