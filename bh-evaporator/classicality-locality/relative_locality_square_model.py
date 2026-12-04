"""A distinct positive-square completion, not a repair of the native model.

At fixed site cutoff its Hartree energy is coercive in second moments. This
does not supply a cutoff-independent propagation bound or a common mechanism
of records and geometry. The finite-N Hamiltonian includes full positive
squares, unlike the original flavor-excluded interaction.
Non-Gaussian checks here retain the cutoff; continuum self-adjointness and
well-posedness are not inferred from positivity of the energy functional.
"""
from dataclasses import dataclass
import argparse
import json
import math
from numbers import Integral, Real
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

from relative_locality_rigidity import HartreeModel


def _real(name, value, positive=False, nonnegative=False):
    if not isinstance(value, Real) or isinstance(value, (bool, np.bool_)):
        raise ValueError(f"{name} must be a finite real number")
    value = float(value)
    if (not math.isfinite(value) or (positive and value <= 0)
            or (nonnegative and value < 0)):
        raise ValueError(f"Invalid {name}")
    return value


@dataclass
class SquareHartreeModel(HartreeModel):
    """e = U Tr P + lambda sum Q_ii^2 + g sum <q_i^4> + gamma ||Q-sP||_F^2.

    coupling is derived as 2 gamma balance. An explicitly inconsistent value
    is rejected rather than silently defining a different energy functional.
    """

    coupling: float | None = None
    gamma: float = .5
    balance: float = 1.

    def __post_init__(self):
        self.gamma = _real("gamma", self.gamma, positive=True)
        self.balance = _real("balance", self.balance, positive=True)
        self.kinetic = _real("kinetic", self.kinetic, positive=True)
        self.quartic = _real("quartic", self.quartic, positive=True)
        self.non_gaussian = _real("non_gaussian", self.non_gaussian, nonnegative=True)
        if self.density != 0:
            raise ValueError("The square model excludes the density counterinteraction")
        required = 2 * self.gamma * self.balance
        if not math.isfinite(required):
            raise ValueError("Derived coupling exceeds floating-point range")
        if self.coupling is not None:
            supplied = _real("coupling", self.coupling)
            if not math.isclose(supplied, required, rel_tol=1e-13, abs_tol=0.):
                raise ValueError("coupling must equal 2 gamma balance")
        self.coupling = required
        super().__post_init__()

    def energy(self, state):
        q, p = self.moments(state)
        correction = self.gamma * np.dot(self.weights, q*q + self.balance**2 * p*p)
        return float(super().energy(state) + correction)

    def h_action(self, state):
        q, p = self.moments(state)
        result = super().h_action(state)
        for weight, qvalue, pvalue, qq, pp in zip(self.weights, q, p, self.qq, self.pp):
            result += 2 * self.gamma * weight * (
                qvalue * (qq @ state) + self.balance**2 * pvalue * (pp @ state))
        return result

    def product_energy_per_flavor(self, state, flavors):
        """Exact finite-cutoff product-state energy for the full-square H_N.

        The 1/N variance corrections need not be uniform as site count grows.
        This identity does not prove dynamical mean-field convergence.
        """
        if not isinstance(flavors, Integral) or isinstance(flavors, (bool, np.bool_)) or flavors < 1:
            raise ValueError("flavors must be a positive integer")
        norm = np.vdot(state, state).real
        q, p = self.moments(state)
        correction = 0.
        for index in self.diagonal:
            operated = self.qq[index] @ state
            correction += self.quartic * (np.vdot(operated, operated).real / norm - q[index]**2)
        for weight, qvalue, pvalue, qq, pp in zip(self.weights, q, p, self.qq, self.pp):
            operated = (qq - self.balance * pp) @ state
            variance = np.vdot(operated, operated).real / norm - (qvalue - self.balance * pvalue)**2
            correction += self.gamma * weight * variance
        return float(self.energy(state) + correction / flavors)


def gaussian_coefficients(q, p, gamma=.5, balance=1., kinetic=1., quartic=1.):
    difference = q - balance * p
    return kinetic - 2 * gamma * balance * difference, 2 * quartic * q + 2 * gamma * difference


def gaussian_energy(state, gamma=.5, balance=1., kinetic=1., quartic=1.):
    q, p, _ = np.asarray(state)
    return kinetic * p + quartic * q*q + gamma * (q-balance*p)**2


def gaussian_rhs(time, state, gamma=.5, balance=1., kinetic=1., quartic=1.):
    """Exact canonical one-site moment equation for g=0, without a cutoff."""
    q, p, c = state
    a, b = gaussian_coefficients(q, p, gamma, balance, kinetic, quartic)
    return np.array([4*a*c, -4*b*c, 2*a*p-2*b*q])


def gaussian_solution(theta=2., time=2., gamma=.5, balance=1., kinetic=1.,
                      quartic=1., samples=401, rtol=2e-11, atol=2e-13):
    theta = _real("theta", theta)
    time = _real("time", time, nonnegative=True)
    gamma = _real("gamma", gamma, positive=True)
    balance = _real("balance", balance, positive=True)
    kinetic = _real("kinetic", kinetic, positive=True)
    quartic = _real("quartic", quartic, positive=True)
    if not isinstance(samples, Integral) or isinstance(samples, (bool, np.bool_)) or samples < 2:
        raise ValueError("samples must be an integer of at least two")
    initial = np.array([.5, .5*(1+theta**2), .5*theta])
    if time == 0:
        times, moments = np.array([0.]), initial[:, None]
    else:
        times = np.linspace(0., time, samples)
        solution = solve_ivp(lambda t, state: gaussian_rhs(t, state, gamma, balance, kinetic, quartic),
                             (0., time), initial, method="DOP853", t_eval=times,
                             rtol=rtol, atol=atol)
        if not solution.success:
            raise RuntimeError(solution.message)
        moments = solution.y
    energy = gaussian_energy(moments, gamma, balance, kinetic, quartic)
    determinant = moments[0] * moments[1] - moments[2]**2
    initial_energy = float(gaussian_energy(initial, gamma, balance, kinetic, quartic))
    a, _ = gaussian_coefficients(moments[0], moments[1], gamma, balance, kinetic, quartic)
    return {"times": times, "moments": moments,
            "initial_energy": initial_energy,
            "energy_error": float(np.max(np.abs(energy-initial_energy))),
            "purity_error": float(np.max(np.abs(determinant-.25))),
            "sampled_max_Q": float(moments[0].max()),
            "sampled_max_P": float(moments[1].max()),
            "sampled_min_kinetic_coefficient": float(a.min()),
            "Q_energy_bound": math.sqrt(initial_energy / quartic),
            "P_energy_bound": initial_energy / kinetic}


def report():
    trajectory = gaussian_solution()
    summary = {key: value for key, value in trajectory.items() if key not in ("times", "moments")}
    selected = np.linspace(0, len(trajectory["times"])-1, 9, dtype=int)
    return {
        "scope": "Distinct positive-square model; no cutoff-uniform locality theorem or novelty claim",
        "parameters": {"gamma": .5, "balance": 1., "kinetic": 1., "quartic": 1.,
                       "non_gaussian": 0., "theta": 2., "time": 2., "samples": 401},
        "gaussian_continuum_summary": summary,
        "kinetic_sector_caveat": ("A positive total energy functional need not give a positive "
                                  "effective kinetic coefficient. This trajectory leaves that sector; "
                                  "no continuum non-Gaussian well-posedness claim is made."),
        "sampled_trajectory": [{"time": float(trajectory["times"][index]),
                                "Q": float(trajectory["moments"][0, index]),
                                "P": float(trajectory["moments"][1, index]),
                                "C": float(trajectory["moments"][2, index])}
                               for index in selected],
        "native_comparison": {
            "scope": "Same initial chirped vacuum, different Hamiltonian and energy",
            "native_energy": 1.5, "native_collapse_time_approx": .46706336762385314},
        "canonical_selection_control": {
            "parameters": "U=lambda=balance=1, g=0, gamma>0",
            "energy_lower_bound": "e >= sum_i[P_ii+Q_ii^2] >= sum_i[1/(4Q_ii)+Q_ii^2] >= 3L/4",
            "unique_minimizer": "Product oscillator vacuum: Q=P=I/2, C=0",
            "reason": "Equality fixes each marginal to the pure minimum-uncertainty vacuum, hence the joint state is a product",
            "scope": "Canonical untruncated algebra only; this is not selection of extended geometry"},
        "finite_N_caveat": {
            "exact_product_correction": "[lambda sum_i Var(q_i^2) + gamma sum_ij Var(q_i q_j-s p_i p_j)]/N",
            "vacuum_square_correction_per_flavor": "gamma (1+s)^2 L(L+1)/(4N)",
            "vacuum_square_correction_per_site": "gamma (1+s)^2 (L+1)/(4N)",
            "scope": "Fixed-L mean-field order; no arbitrary joint N,L limit is claimed"},
        "evaluation": "Floating-point diagnostics, not interval certificates",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(report(), indent=2, allow_nan=False) + "\n"
    print(serialized, end="")
    if args.output:
        args.output.write_text(serialized, encoding="utf-8")
