"""Non-Gaussian Hartree rigidity checks with per-site oscillator cutoffs.

Large-N dynamics is evolved as a one-flavor wavefunction, not a closed
Gaussian covariance system. Site labels do not supply a neighbor graph.
"""
from dataclasses import dataclass
import argparse
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from scipy.sparse.linalg import expm_multiply

from relative_locality_parity import oscillator, tensor


@dataclass
class HartreeModel:
    sites: int
    cutoff: int
    coupling: float = 1.
    kinetic: float = 1.
    quartic: float = 1.
    non_gaussian: float = 0.
    density: float = 0.

    def __post_init__(self):
        if self.sites < 1 or self.cutoff < 3:
            raise ValueError("Need at least one site and three levels per site")
        q, p = oscillator(self.cutoff)
        eye = sparse.eye(self.cutoff, format="csr")
        self.qs = [tensor([q if i == j else eye for j in range(self.sites)])
                   for i in range(self.sites)]
        self.ps = [tensor([p if i == j else eye for j in range(self.sites)])
                   for i in range(self.sites)]
        self.pairs = [(i, j) for i in range(self.sites) for j in range(i, self.sites)]
        self.weights = np.array([1. if i == j else 2. for i, j in self.pairs])
        self.diagonal = np.array([k for k, (i, j) in enumerate(self.pairs) if i == j])
        self.qq = [(self.qs[i] @ self.qs[j]).tocsr() for i, j in self.pairs]
        self.pp = [(self.ps[i] @ self.ps[j]).tocsr() for i, j in self.pairs]
        self.fourth = [(self.qq[k] @ self.qq[k]).tocsr() for k in self.diagonal]
        self.bare = (self.kinetic * sum(self.pp[k] for k in self.diagonal)
                     + self.non_gaussian * sum(self.fourth)).tocsr()
        self.dimension = self.cutoff**self.sites

    def moments(self, state):
        norm = np.vdot(state, state).real
        q = np.array([np.vdot(state, op @ state).real / norm for op in self.qq])
        p = np.array([np.vdot(state, op @ state).real / norm for op in self.pp])
        return q, p

    def h_action(self, state):
        q, p = self.moments(state)
        result = self.bare @ state
        for weight, q_value, p_value, qq, pp in zip(self.weights, q, p, self.qq, self.pp):
            result -= self.coupling * weight * (p_value * (qq @ state) + q_value * (pp @ state))
        local_q = q[self.diagonal]
        density_potential = (self.density * (local_q.sum() - local_q) / (self.sites - 1)
                             if self.sites > 1 else np.zeros(1))
        for i, k in enumerate(self.diagonal):
            result += (2 * self.quartic * q[k] + density_potential[i]) * (self.qq[k] @ state)
        return result

    def energy(self, state):
        q, p = self.moments(state)
        norm = np.vdot(state, state).real
        energy = np.vdot(state, self.bare @ state).real / norm
        energy -= self.coupling * np.dot(self.weights * q, p)
        local_q = q[self.diagonal]
        energy += self.quartic * np.dot(local_q, local_q)
        if self.sites > 1:
            energy += self.density * (local_q.sum()**2 - np.dot(local_q, local_q)) / (2 * (self.sites - 1))
        return float(energy)

    def prepare(self, bonds, theta=0., source=0):
        state = np.zeros(self.dimension, dtype=complex)
        state[0] = 1.
        operator = sparse.csr_matrix((self.dimension, self.dimension), dtype=complex)
        for first, second, strength in bonds:
            if not 0 <= first < second < self.sites:
                raise ValueError("Bond indices must satisfy 0 <= first < second < sites")
            operator += strength * self.qq[self.pairs.index((first, second))]
        state = expm_multiply(operator, state)
        state /= np.linalg.norm(state)
        if theta:
            state = expm_multiply(.5j * theta * self.qq[self.diagonal[source]], state)
        return state

    def evolve(self, state, time, rtol=2e-11, atol=2e-13):
        if time < 0:
            raise ValueError("Time must be nonnegative")
        if time == 0:
            return state.copy()
        solution = solve_ivp(lambda _, psi: -1j * self.h_action(psi), (0., time), state,
                             method="DOP853", rtol=rtol, atol=atol, t_eval=[time])
        if not solution.success:
            raise RuntimeError(solution.message)
        return solution.y[:, -1]

    def response(self, bonds, time, theta=.3, source=0):
        initial = [self.prepare(bonds, angle, source) for angle in (0., theta)]
        final = [self.evolve(state, time) for state in initial]
        values = [self.moments(state)[0][self.diagonal] for state in final]
        cumulants = []
        for state, second in zip(final, values):
            fourth = np.array([np.vdot(state, op @ state).real / np.vdot(state, state).real
                               for op in self.fourth])
            cumulants.append(fourth - 3 * second**2)
        return {
            "response": (values[1] - values[0]).tolist(),
            "norm_error": max(abs(np.vdot(state, state).real - 1) for state in final),
            "energy_error": max(abs(self.energy(after) - self.energy(before))
                                for before, after in zip(initial, final)),
            "fourth_cumulants": [value.tolist() for value in cumulants],
        }


def report(cutoff=10):
    rows = []
    for g in (0., .2, .5):
        model = HartreeModel(3, cutoff, non_gaussian=g)
        for epsilon in (.02, .04, .08):
            result = model.response([(0, 1, epsilon), (1, 2, epsilon)], .3)
            signal = np.array(result["response"])
            row = {"g": g, "epsilon": epsilon, **result,
                   "distance1_over_epsilon2": float(signal[1] / epsilon**2),
                   "distance2_over_epsilon4": float(signal[2] / epsilon**4)}
            rows.append(row)
            print(json.dumps(row), flush=True)
    return {"scope": "Fixed-cutoff Hartree response; no large-system or continuum bound",
            "sites": 3, "cutoff": cutoff, "time": .3, "theta": .3,
            "numpy_version": np.__version__, "rows": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=int, default=10)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = report(args.cutoff)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
