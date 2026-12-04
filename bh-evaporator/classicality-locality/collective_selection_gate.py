"""Excited-product selection gate for the existing positive-square model.

No initial graph is chosen. Pair-odd perturbations are competing modes, not
an ansatz for the evolving state. All numerical spectra retain an onsite
cutoff; canonical g=0 formulas are stated separately.
"""
from dataclasses import dataclass
import argparse
import json
import math
from numbers import Integral, Real
from pathlib import Path

import numpy as np
from scipy.linalg import eigvals, expm
from scipy.optimize import brentq, root

from relative_locality_parity import oscillator
from relative_locality_square_model import SquareHartreeModel


@dataclass(frozen=True)
class Parameters:
    kinetic: float = 1.
    quartic: float = 1.
    gamma: float = .5
    balance: float = 1.
    non_gaussian: float = 0.

    def __post_init__(self):
        for name, value in self.__dict__.items():
            if (not isinstance(value, Real) or isinstance(value, (bool, np.bool_))
                    or not math.isfinite(value) or value < 0
                    or (name != "non_gaussian" and value == 0)):
                raise ValueError(f"Invalid {name}: expected finite {'nonnegative' if name == 'non_gaussian' else 'positive'} real")

    def model(self, sites, cutoff):
        return SquareHartreeModel(sites, cutoff, **self.__dict__)


def canonical_stationary(level=2, parameters=Parameters()):
    if (not isinstance(level, Integral) or isinstance(level, (bool, np.bool_))
            or level < 0 or level % 2):
        raise ValueError("The selected onsite level must be nonnegative and even")
    if parameters.non_gaussian != 0:
        raise ValueError("Canonical scaled-number formula requires g=0")
    p, nu = parameters, level + .5
    equation = lambda r: 2*nu*(p.quartic+p.gamma)*r**4-p.kinetic*r-2*p.gamma*nu*p.balance**2
    upper = 1.
    while equation(upper) <= 0:
        upper *= 2
    scale = brentq(equation, 1e-12, upper, xtol=1e-14)
    q, momentum = nu*scale, nu/scale
    difference = q-p.balance*momentum
    a = p.kinetic-2*p.gamma*p.balance*difference
    b = 2*p.quartic*q+2*p.gamma*difference
    omega = 2*np.sqrt(a*b)
    u = (scale+p.balance/scale)/2
    v = (scale-p.balance/scale)/2
    pair_d = np.array([-2*omega, 0., 0., 2*omega])
    pair_b = np.array([u*level, v*np.sqrt(level*(level+1)),
                       v*np.sqrt(level*(level+1)), u*(level+1)])
    active = np.array([level > 0, level > 0, level > 0, True])
    return {"level": level, "scale": scale, "Q": q, "P": momentum,
            "A": a, "B": b, "Omega": omega,
            "stationarity_residual": abs(a*momentum-b*q),
            "pair_D": pair_d[active], "pair_b": pair_b[active],
            "nonzero_frequency_squared": [4*omega**2,
                4*omega**2+16*p.gamma*omega*u*u*(2*level+1)] if level else
                [4*omega**2+16*p.gamma*omega*u*u],
            "zero_mode_shear": (16*p.gamma*v*v*level*(level+1) /
                (1+4*p.gamma*u*u*(2*level+1)/omega)) if level else 0.}


def stationary_site(cutoff, level=2, parameters=Parameters(), seed=None):
    if (not isinstance(cutoff, Integral) or isinstance(cutoff, (bool, np.bool_))
            or not isinstance(level, Integral) or isinstance(level, (bool, np.bool_))
            or cutoff <= level+1 or level < 0 or level % 2):
        raise ValueError("Require an even level and a cutoff above the neighboring odd level")
    q, p = (operator.toarray() for operator in oscillator(cutoff))
    q2, p2 = q @ q, p @ p
    even, odd = np.arange(0, cutoff, 2), np.arange(1, cutoff, 2)
    par = parameters

    def data(moments):
        Q, P = moments
        difference = Q-par.balance*P
        a = par.kinetic-2*par.gamma*par.balance*difference
        b = 2*par.quartic*Q+2*par.gamma*difference
        h = a*p2+b*q2+par.non_gaussian*(q2 @ q2)
        values, vectors = np.linalg.eigh(h[np.ix_(even, even)])
        phi = np.zeros(cutoff, dtype=complex)
        phi[even] = vectors[:, level//2]
        moments_out = np.array([np.vdot(phi, q2 @ phi).real,
                                np.vdot(phi, p2 @ phi).real])
        return moments_out, h, phi, float(values[level//2]), a, b

    if seed is None:
        base = canonical_stationary(level, Parameters(**{**par.__dict__, "non_gaussian": 0.}))
        seed = [base["Q"], base["P"]]
    solution = root(lambda moments: data(moments)[0]-moments, seed, tol=1e-11)
    moments, h, phi, energy, a, b = data(solution.x)
    residual = float(np.linalg.norm(moments-solution.x))
    if residual > 1e-8:
        raise RuntimeError(f"Self-consistency failed: {solution.message}; residual={residual}")
    odd_values, odd_vectors = np.linalg.eigh(h[np.ix_(odd, odd)])
    basis = np.zeros((cutoff, len(odd)), dtype=complex)
    basis[odd] = odd_vectors
    q_vector, p_vector = basis.conj().T @ q @ phi, basis.conj().T @ p @ phi
    pair_b = np.kron(q_vector, q_vector)-par.balance*np.kron(p_vector, p_vector)
    if np.max(np.abs(pair_b.imag)) > 1e-10:
        raise RuntimeError("Real parity basis unexpectedly gives a complex pair vector")
    pair_D = (odd_values[:, None]+odd_values[None, :]-2*energy).ravel()
    fourth = float(np.vdot(phi, q2 @ q2 @ phi).real)
    return {"cutoff": cutoff, "level": level, "parameters": par.__dict__,
            "Q": float(moments[0]), "P": float(moments[1]), "A": float(a), "B": float(b),
            "onsite_eigenvalue": energy, "self_consistency_residual": residual,
            "eigenstate_residual": float(np.linalg.norm(h @ phi-energy*phi)),
            "energy_per_site": float(par.kinetic*moments[1]+par.quartic*moments[0]**2+
                                     par.non_gaussian*fourth+par.gamma*(moments[0]-par.balance*moments[1])**2),
            "fourth_cumulant": float(fourth-3*moments[0]**2),
            "top_two_probability": float(np.linalg.norm(phi[-2:])**2),
            "phi": phi, "h": h, "odd_basis": basis, "odd_values": odd_values,
            "pair_D": pair_D, "pair_b": pair_b.real}


def pair_matrix(diagonal, vector, gamma):
    diagonal, vector = np.asarray(diagonal), np.asarray(vector)
    if diagonal.ndim != 1 or vector.shape != diagonal.shape:
        raise ValueError("Pair diagonal and vector must have matching one-dimensional shapes")
    d = np.diag(diagonal)
    zero = np.zeros_like(d)
    return np.block([[zero, d], [-d-8*gamma*np.outer(vector, vector), zero]])


def pair_spectrum(site):
    d, v = site["pair_D"], site["pair_b"]
    gamma = site["parameters"]["gamma"]
    # Squared-frequency reduction includes the full odd-odd onsite basis.
    frequency_squared = eigvals(np.diag(d*d)+8*gamma*np.outer(d*v, v))
    exponents = np.sqrt(-frequency_squared.astype(complex))
    growth = float(np.max(exponents.real))
    return {"pair_complex_dimension": len(d), "max_growth_rate": growth,
            "min_frequency_squared_real": float(np.min(frequency_squared.real)),
            "max_frequency_squared_imag": float(np.max(np.abs(frequency_squared.imag))),
            "smallest_abs_pair_detuning": float(np.min(np.abs(d)))}


def canonical_stationary_orbit(level=2, angle=.37, parameters=Parameters()):
    """Canonical passive-mode orbit; the finite basis contains its full support.

    This adapted-basis algebra control is separate from the standard-basis
    regulated SquareHartreeModel. The number-conserving orbit never reaches
    the boundary, including the extra levels required by fourth moments.
    """
    reference = canonical_stationary(level, parameters)
    cutoff = 2*level+5
    q0, p0 = (operator.toarray() for operator in oscillator(cutoff))
    scale = reference["scale"]
    q, p = np.sqrt(scale)*q0, p0/np.sqrt(scale)
    annihilator = (q0+1j*p0)/np.sqrt(2)
    eye = np.eye(cutoff)
    a0, a1 = np.kron(annihilator, eye), np.kron(eye, annihilator)
    generator = a0.conj().T @ a1+a1.conj().T @ a0
    initial = np.zeros(cutoff**2, complex)
    initial[level*cutoff+level] = 1
    state = expm(-1j*angle*generator) @ initial
    qs, ps = [np.kron(q, eye), np.kron(eye, q)], [np.kron(p, eye), np.kron(eye, p)]
    Q = np.array([[np.vdot(state, left @ right @ state).real for right in qs] for left in qs])
    P = np.array([[np.vdot(state, left @ right @ state).real for right in ps] for left in ps])
    h = sum(reference["A"]*(op_p @ op_p)+reference["B"]*(op_q @ op_q)
            for op_q, op_p in zip(qs, ps))
    eigenvalue = 2*reference["Omega"]*(level+.5)
    fourth = qs[0] @ qs[0] @ qs[0] @ qs[0]
    return {"level": level, "angle": angle, "adapted_basis_cutoff": cutoff,
            "state_trace_distance": float(np.sqrt(max(0., 1-abs(np.vdot(initial, state))**2))),
            "Q_error": float(np.linalg.norm(Q-reference["Q"]*np.eye(2))),
            "P_error": float(np.linalg.norm(P-reference["P"]*np.eye(2))),
            "frozen_eigenstate_residual": float(np.linalg.norm(h @ state-eigenvalue*state)),
            "onsite_fourth_moment_change": float(np.vdot(state, fourth @ state).real-
                                                 np.vdot(initial, fourth @ initial).real)}


def frozen_action(model, state, target):
    q, p = model.moments(state)
    result = model.bare @ target
    for index in model.diagonal:
        result += 2*model.quartic*q[index]*(model.qq[index] @ target)
    for weight, Q, P, qq, pp in zip(model.weights, q, p, model.qq, model.pp):
        result += 2*model.gamma*weight*(Q-model.balance*P)*((qq-model.balance*pp) @ target)
    return result


def full_tangent_action(model, state, tangent):
    """Derivative in the rotating frame of a normalized stationary state.

    The reference eigenvalue is held fixed while differentiating. This is
    not a state-dependent phase projection or a general projective flow.
    """
    norm = np.vdot(state, state).real
    overlap = 2*np.vdot(state, tangent).real/norm
    q, p = model.moments(state)
    dq = np.array([2*np.vdot(operator @ state, tangent).real/norm for operator in model.qq])-overlap*q
    dp = np.array([2*np.vdot(operator @ state, tangent).real/norm for operator in model.pp])-overlap*p
    energy = np.vdot(state, model.h_action(state)).real/norm
    result = frozen_action(model, state, tangent)-energy*tangent
    for index in model.diagonal:
        result += 2*model.quartic*dq[index]*(model.qq[index] @ state)
    for weight, dQ, dP, qq, pp in zip(model.weights, dq, dp, model.qq, model.pp):
        result += 2*model.gamma*weight*(dQ-model.balance*dP)*((qq-model.balance*pp) @ state)
    return -1j*result


def public_site_summary(site):
    excluded = {"phi", "h", "odd_basis", "odd_values", "pair_D", "pair_b"}
    return {key: value for key, value in site.items() if key not in excluded}


def report():
    canonical = canonical_stationary()
    canonical_public = {key: value.tolist() if isinstance(value, np.ndarray) else value
                        for key, value in canonical.items()}
    rows = []
    for g in (0., .2, .5):
        for cutoff in (10, 14, 20, 28):
            site = stationary_site(cutoff, parameters=Parameters(non_gaussian=g))
            rows.append({**public_site_summary(site), **pair_spectrum(site)})
    return {"scope": "Positive-square H+ only; excited homogeneous products; no graph, records, or priority claim",
            "canonical_g0": canonical_public, "canonical_stationary_orbit": canonical_stationary_orbit(),
            "regulated_results": rows,
            "evaluation": "Floating-point eigenvalue and residual checks, not interval certificates",
            "mode_degeneracy": "Every unordered site pair has the same full odd-odd tangent block; L(L-1)/2 copies",
            "limits": ["No finite-N or joint site/flavor limit", "No uniform oscillator-cutoff theorem",
                       "No endogenous record formation", "Linear growth is not an attracting phase"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(report(), indent=2, allow_nan=False)+"\n"
    print(serialized, end="")
    if args.output:
        args.output.write_text(serialized, encoding="utf-8")
