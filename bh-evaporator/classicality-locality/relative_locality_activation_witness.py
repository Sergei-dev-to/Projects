"""A fixed-marginal activation witness in the positive-square Hartree model.

The proved comparison concerns a short-time phase-harmonic coefficient, not
a globally optimized finite-time signal. Mixed states evolve by their own
self-consistent density equation, never by averaging pure Hartree trajectories.
Finite oscillator cutoffs can break canonical identities, including exact
Gaussian moment closure. No finite-N or cutoff-removal estimate is supplied.
The novelty gate failed: this model-specific realization has no greater
detection power than the existing covariance criterion, arXiv:0803.0757,
Proposition IV.2, Eq. (42). It is not a new entanglement criterion.
"""
import argparse
import json
import math
from numbers import Integral
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

from relative_locality_square_model import SquareHartreeModel, _real


def _cutoff(cutoff):
    if not isinstance(cutoff, Integral) or isinstance(cutoff, (bool, np.bool_)) or cutoff < 4:
        raise ValueError("cutoff must be an integer of at least four")
    return int(cutoff)


def _weight(w):
    w = _real("w", w, nonnegative=True)
    if w > 1:
        raise ValueError("w must be at most one")
    return w


def fixed_marginal_xstate(cutoff, w, joint_weight, c=0., d=0.):
    """Embed an X-state in |00>, |01>, |30>, |31>; c=rho00,31, d=rho01,30."""
    cutoff, w = _cutoff(cutoff), _weight(w)
    joint_weight = _real("joint_weight", joint_weight, nonnegative=True)
    if not max(0., 2*w-1) <= joint_weight <= w:
        raise ValueError("joint_weight is incompatible with the marginals")
    c, d = complex(c), complex(d)
    if not all(math.isfinite(value) for value in (c.real, c.imag, d.real, d.imag)):
        raise ValueError("Coherences must be finite")
    small = np.diag([1-2*w+joint_weight, w-joint_weight, w-joint_weight, joint_weight]).astype(complex)
    small[0, 3], small[3, 0] = c, c.conjugate()
    small[1, 2], small[2, 1] = d, d.conjugate()
    if np.linalg.eigvalsh(small).min() < -2e-12:
        raise ValueError("The requested X-state is not positive")
    indices = [0, 1, 3*cutoff, 3*cutoff+1]
    density = np.zeros((cutoff**2, cutoff**2), dtype=complex)
    density[np.ix_(indices, indices)] = small
    return density


def entangled_state(cutoff, w):
    w = _weight(w)
    return fixed_marginal_xstate(cutoff, w, w, math.sqrt(w*(1-w)))


def separable_extremizer(cutoff, w):
    """PPT-saturating two-qubit X-state attaining the canonical harmonic bound."""
    w = _weight(w)
    amplitude = w*(1-w)
    return fixed_marginal_xstate(cutoff, w, w*w, amplitude, 1j*amplitude)


def marginals(density, cutoff):
    cutoff = _cutoff(cutoff)
    shaped = np.asarray(density).reshape((cutoff,)*4)
    return np.trace(shaped, axis1=1, axis2=3), np.trace(shaped, axis1=0, axis2=2)


def partial_transpose(density, cutoff):
    cutoff = _cutoff(cutoff)
    return np.asarray(density).reshape((cutoff,)*4).transpose(0, 3, 2, 1).reshape((cutoff**2,)*2)


def source_phase(density, cutoff, phi):
    """Apply exp(i phi n_A/3); the |31> ket acquires phase exp(i phi)."""
    cutoff, phi = _cutoff(cutoff), _real("phi", phi)
    occupation = np.repeat(np.arange(cutoff), cutoff)
    density = np.asarray(density)
    if density.shape != (cutoff**2, cutoff**2):
        raise ValueError("Density shape does not match the cutoff")
    return np.exp(1j*phi*(occupation[:, None]-occupation[None, :])/3)*density


class SquareDensityDynamics:
    """Normalized-density Hartree evolution, linear h[rho] on trace-one inputs."""

    def __init__(self, model):
        if type(model) is not SquareHartreeModel or model.sites != 2 or model.cutoff < 4:
            raise ValueError("Need the two-site square model with at least four levels")
        self.model = model
        self.qq = np.array([operator.toarray() for operator in model.qq])
        self.pp = np.array([operator.toarray() for operator in model.pp])
        self.bare = model.bare.toarray()
        self.receiver = self.qq[model.diagonal[1]]

    def moments(self, density):
        # Do not normalize derivatives: rho^(n) is traceless for n >= 1.
        return (np.einsum("kij,ji->k", self.qq, density).real,
                np.einsum("kij,ji->k", self.pp, density).real)

    def linear_h(self, density):
        model = self.model
        q, p = self.moments(density)
        qcoeff = model.weights*(2*model.gamma*q-model.coupling*p)
        pcoeff = model.weights*(2*model.gamma*model.balance**2*p-model.coupling*q)
        qcoeff[model.diagonal] += 2*model.quartic*q[model.diagonal]
        return np.einsum("k,kij->ij", qcoeff, self.qq) + np.einsum("k,kij->ij", pcoeff, self.pp)

    def h_dense(self, density):
        return self.bare + self.linear_h(density)

    def energy(self, density):
        q, p = self.moments(density)
        model = self.model
        return float(np.trace(self.bare @ density).real
                     + model.quartic*np.dot(q[model.diagonal], q[model.diagonal])
                     + model.gamma*np.dot(model.weights, (q-model.balance*p)**2))

    @staticmethod
    def commutator(first, second):
        return first @ second-second @ first

    def taylor_derivatives(self, density):
        """Exact finite-matrix rho', rho'', rho''' evaluated in floating point."""
        h0 = self.h_dense(density)
        first = -1j*self.commutator(h0, density)
        h1 = self.linear_h(first)
        second = -1j*(self.commutator(h1, density)+self.commutator(h0, first))
        h2 = self.linear_h(second)
        third = -1j*(self.commutator(h2, density)+2*self.commutator(h1, first)
                     + self.commutator(h0, second))
        return first, second, third

    def cubic_receiver_coefficient(self, density):
        return float(np.trace(self.receiver @ self.taylor_derivatives(density)[2]).real / 6)

    def evolve(self, density, time, rtol=2e-11, atol=2e-13):
        time = _real("time", time, nonnegative=True)
        density = np.asarray(density, dtype=complex)
        dimension = self.model.dimension
        if density.shape != (dimension, dimension):
            raise ValueError("Density shape does not match the model")
        if time == 0:
            return density.copy()
        def rhs(_, flat):
            state = flat.reshape((dimension, dimension))
            return (-1j*self.commutator(self.h_dense(state), state)).ravel()
        solution = solve_ivp(rhs, (0., time), density.ravel(), method="DOP853",
                             rtol=rtol, atol=atol, t_eval=[time])
        if not solution.success:
            raise RuntimeError(solution.message)
        return solution.y[:, -1].reshape((dimension, dimension))


def harmonic(values, phases):
    values, phases = np.asarray(values), np.asarray(phases)
    sine = float(2*np.mean(values*np.sin(2*phases)))
    cosine = float(2*np.mean(values*np.cos(2*phases)))
    return {"constant": float(np.mean(values)), "sine": sine, "cosine": cosine,
            "amplitude": math.hypot(sine, cosine)}


def phase_scan(dynamics, density, angles=8, time=None):
    if not isinstance(angles, Integral) or isinstance(angles, bool) or angles < 5:
        raise ValueError("At least five uniformly spaced phases are required")
    phases = 2*np.pi*np.arange(angles)/angles
    coefficients, values, diagnostics = [], [], []
    for phase in phases:
        initial = source_phase(density, dynamics.model.cutoff, phase)
        coefficients.append(dynamics.cubic_receiver_coefficient(initial))
        if time is not None:
            final = dynamics.evolve(initial, time)
            values.append(float(np.trace(dynamics.receiver @ final).real))
            diagnostics.append({"trace_error": float(abs(np.trace(final)-1)),
                                "hermiticity_error": float(np.linalg.norm(final-final.conj().T)),
                                "energy_error": abs(dynamics.energy(final)-dynamics.energy(initial))})
    result = {"phases": phases.tolist(), "cubic_coefficients": coefficients,
              "cubic_harmonic": harmonic(coefficients, phases)}
    if time is not None:
        result.update({"time": time, "receiver_values": values,
                       "finite_time_harmonic": harmonic(values, phases),
                       "max_trace_error": max(item["trace_error"] for item in diagnostics),
                       "max_hermiticity_error": max(item["hermiticity_error"] for item in diagnostics),
                       "max_energy_error": max(item["energy_error"] for item in diagnostics)})
    return result


def analytic_harmonic(c, d, gamma=.5, balance=1., g=.2):
    factor = 32*gamma*balance**2*g**2
    z = complex(c)**2-complex(d)**2
    return {"sine": factor*z.real, "cosine": -factor*z.imag, "amplitude": factor*abs(z)}


def witness_bounds(w, gamma=.5, balance=1., g=.2):
    """Tight trusted-model separable bound for the canonical cubic harmonic."""
    w = _weight(w)
    population = w*(1-w)
    entangled = 32*gamma*balance**2*g**2*population
    separable = 64*gamma*balance**2*g**2*population**2
    return {"w": w, "entangled_amplitude": entangled, "separable_upper_bound": separable,
            "ratio": None if population == 0 else 1/(2*population)}


def report():
    model = SquareHartreeModel(2, 6, non_gaussian=.2)
    dynamics = SquareDensityDynamics(model)
    w, time = .01, .01
    entangled, separable = entangled_state(6, w), separable_extremizer(6, w)
    return {
        "scope": "Trusted Hartree-model cubic-coefficient witness, not a generic classical-model exclusion",
        "novelty_assessment": {
            "status": "Failed as a new entanglement criterion",
            "prior": "https://arxiv.org/abs/0803.0757",
            "location": "Proposition IV.2, Eq. (42)",
            "implication": ("The existing covariance criterion implies |c|,|d| <= w(1-w) for separable states. "
                            "Every cubic-harmonic violation also violates that criterion; no enhanced detection power is established."),
            "remaining_scope": "A model-specific dynamical realization, not a new common-emergence mechanism"},
        "parameters": {"cutoff": 6, "gamma": model.gamma, "balance": model.balance,
                       "kinetic": model.kinetic, "quartic": model.quartic,
                       "g": model.non_gaussian, "w_for_phase_scan": w, "time": time, "angles": 8},
        "analytic_bounds": [witness_bounds(value) for value in (.01, .1, .25, .5)],
        "entangled_scan": phase_scan(dynamics, entangled, time=time),
        "separable_extremizer_scan": phase_scan(dynamics, separable, time=time),
        "initial_resources": {"entangled_Hartree_energy": dynamics.energy(entangled),
                              "separable_Hartree_energy": dynamics.energy(separable),
                              "source_mean_occupation": 3*w, "receiver_mean_occupation": w,
                              "scope": "Same complete local marginals and leading Hartree energy; finite-N variance corrections can differ"},
        "limitations": ["Finite-time phase scans do not optimize over all separable states",
                        "The g=0 canonical exact-zero result need not hold at every finite oscillator cutoff",
                        "Fixed-cutoff Taylor evaluations use floating point, not interval certificates",
                        "No finite-N approximation error or cutoff-removal estimate is included",
                        "The separable quantum-state bound is not a bound over arbitrary classical phase-space models"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(report(), indent=2, allow_nan=False) + "\n"
    print(serialized, end="")
    if args.output:
        args.output.write_text(serialized, encoding="utf-8")
