"""Joint two-matrix SU(2) dynamics, not a gravity or redundancy model.

H = (p_x^2+p_y^2+x^2+y^2)/2 + g^2 |x cross y|^2.
An invariant total-occupation cutoff retains the full polynomial before
projection. Receiver reductions use the extended space only to evaluate
invariant Y-only measurements on physical singlet states.
"""

import argparse
import json
from functools import lru_cache

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply


@lru_cache(maxsize=None)
def occupations(modes, cutoff):
    if modes == 1:
        return tuple((n,) for n in range(cutoff + 1))
    return tuple((n,) + tail for n in range(cutoff + 1)
                 for tail in occupations(modes - 1, cutoff - n))


def annihilator(states, mode):
    index = {state: i for i, state in enumerate(states)}
    rows, cols, values = [], [], []
    for col, state in enumerate(states):
        if state[mode]:
            target = list(state)
            target[mode] -= 1
            rows.append(index[tuple(target)])
            cols.append(col)
            values.append(np.sqrt(state[mode]))
    return sparse.csr_matrix((values, (rows, cols)),
                             shape=(len(states), len(states)))


def build(cutoff=8, coupling=0.3):
    if not isinstance(cutoff, int) or cutoff < 2 or coupling < 0:
        raise ValueError("Integer cutoff >= 2 and nonnegative coupling required")
    states = occupations(6, cutoff)
    padded = occupations(6, cutoff + 2)
    padded_index = {state: i for i, state in enumerate(padded)}
    select = np.array([padded_index[state] for state in states])
    a = [annihilator(padded, i) for i in range(6)]
    q = [(op + op.T) / np.sqrt(2) for op in a]
    p = [-1j * (op - op.T) / np.sqrt(2) for op in a]
    cross2 = sparse.csr_matrix((len(states), len(states)))
    gauge = []
    for b, c in [(1, 2), (2, 0), (0, 1)]:
        w = (q[b] @ q[c + 3] - q[c] @ q[b + 3])[:, select]
        cross2 += w.T @ w
        rotation = sum((a[b + offset].T @ a[c + offset]
                        - a[c + offset].T @ a[b + offset])
                       for offset in (0, 3))
        gauge.append((-1j * rotation)[select, :][:, select].tocsr())
    total = np.sum(states, axis=1)
    h = sparse.diags(total + 3.0) + coupling**2 * cross2

    def quadratic(ops, modes):
        return sum(ops[i][:, select].conj().T @ ops[i][:, select]
                   for i in modes).tocsr()

    index = {state: i for i, state in enumerate(states)}
    initial = np.zeros((len(states), 2), dtype=complex)
    initial[index[(0,) * 6], 0] = 1
    for i in range(3):
        excited = [0] * 6
        excited[i] = 2
        initial[index[tuple(excited)], 1] = 1 / np.sqrt(3)
    local = occupations(3, cutoff)
    local_index = {state: i for i, state in enumerate(local)}
    x_index = np.array([local_index[state[:3]] for state in states])
    y_index = np.array([local_index[state[3:]] for state in states])
    return dict(hamiltonian=h.tocsr(), cross2=cross2.tocsr(), gauge=gauge,
                radius2=quadratic(q, range(3)),
                receiver_p2=quadratic(p, range(3, 6)), initial=initial,
                states=states, local=local, x_index=x_index, y_index=y_index,
                cutoff=cutoff)


def receiver_density(model, state):
    count = len(model["local"])
    amplitudes = np.zeros((count, count), dtype=complex)
    amplitudes[model["x_index"], model["y_index"]] = state
    return amplitudes.T @ amplitudes.conj()


def preparation(model, mode="number"):
    if mode == "number":
        return model["initial"]
    if mode != "matched" or model["cutoff"] < 4:
        raise ValueError("Matched preparation requires cutoff >= 4")
    index = {state: i for i, state in enumerate(model["states"])}
    pair4 = np.zeros(len(index), dtype=complex)
    for i in range(3):
        state = [0] * 6
        state[i] = 4
        pair4[index[tuple(state)]] = 1 / np.sqrt(5)
        for j in range(i):
            state = [0] * 6
            state[i] = state[j] = 2
            pair4[index[tuple(state)]] = np.sqrt(2 / 15)
    return np.column_stack((model["initial"][:, 1],
                            (model["initial"][:, 0] + pair4) / np.sqrt(2)))


def evaluate(model, time, mode="number"):
    h = model["hamiltonian"]
    initial = preparation(model, mode)
    evolved = expm_multiply(-1j * time * h, initial)
    rho = [receiver_density(model, evolved[:, i]) for i in range(2)]
    distance = np.sum(np.abs(np.linalg.eigvalsh(rho[0] - rho[1]))) / 2
    receiver_n = np.sum(model["local"], axis=1)
    distributions = [np.bincount(receiver_n, weights=np.diag(r).real,
                                 minlength=model["cutoff"] + 1) for r in rho]
    number_distance = np.sum(np.abs(distributions[0] - distributions[1])) / 2

    def means(operator, vectors=evolved):
        return np.real(np.sum(vectors.conj() * (operator @ vectors), axis=0))

    norm = np.sum(np.abs(evolved)**2, axis=0)
    gauge_error = sum(np.sum(np.abs(g @ evolved)**2, axis=0)
                      for g in model["gauge"])
    total = np.sum(model["states"], axis=1)
    edge = np.sum(np.abs(evolved[total >= model["cutoff"] - 1])**2, axis=0)
    return dict(time=time, preparation=mode, cutoff=model["cutoff"], dimension=len(total),
                optimal_receiver_error=float((1 - distance) / 2),
                number_receiver_error=float((1 - number_distance) / 2),
                source_radius2=means(model["radius2"]).tolist(),
                receiver_p2=means(model["receiver_p2"]).tolist(),
                cross2=means(model["cross2"]).tolist(),
                norm_error=float(np.max(np.abs(norm - 1))),
                energy_error=float(np.max(np.abs(means(h) - means(h, initial)))),
                gauge_error=float(np.max(gauge_error)),
                edge_probability=edge.tolist())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=int, default=8)
    parser.add_argument("--coupling", type=float, default=0.3)
    parser.add_argument("--time", type=float, default=0.5)
    parser.add_argument("--preparation", choices=("number", "matched"), default="number")
    args = parser.parse_args()
    print(json.dumps(evaluate(build(args.cutoff, args.coupling), args.time,
                              args.preparation), indent=2))
