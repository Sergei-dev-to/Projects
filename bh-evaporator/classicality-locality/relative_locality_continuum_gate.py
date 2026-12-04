"""Analytic continuum moment gates, counterexamples, and collapse benchmark.

These are canonical oscillator calculations, not finite-cutoff identities.
Positive moment bounds are conditional on a regular continuum solution;
they do not establish a continuum Lieb-Robinson theorem.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad


def energy(q, p, fourth, g=0., kinetic=1., coupling=1., quartic=1.):
    return (kinetic - coupling * q) * p + quartic * q*q + g * fourth


def chirped_gaussian(variance=.5, chirp=0.):
    if variance <= 0:
        raise ValueError("Variance must be positive")
    return {"q": variance, "p": 1 / (4*variance) + chirp*chirp*variance,
            "c": chirp*variance, "fourth": 3*variance**2,
            "mixed31": 3*chirp*variance**2}


def fixed_energy_gaussian(variance, target_energy=.65, g=.2):
    if variance <= 1 or g < 0:
        raise ValueError("This family uses variance > 1 and g >= 0")
    p = ((1 + 3*g)*variance**2 - target_energy) / (variance - 1)
    chirp_squared = (p - 1/(4*variance)) / variance
    if chirp_squared < 0:
        raise ValueError("Target is incompatible with a pure Gaussian")
    result = chirped_gaussian(variance, math.sqrt(chirp_squared))
    result["energy"] = energy(result["q"], result["p"], result["fourth"], g)
    return result


def one_site_gate(initial_q, conserved_energy, g=0., kinetic=1., coupling=1., quartic=1.):
    if min(kinetic, coupling, quartic) <= 0 or g < 0:
        raise ValueError("Need positive U,R,lambda and nonnegative g")
    threshold = kinetic / coupling
    barrier = (quartic + g) * threshold**2
    if not 0 < initial_q < threshold or not 0 <= conserved_energy < barrier:
        raise ValueError("State is outside this sufficient positive-kinetic gate")
    q_bound = math.sqrt(conserved_energy / (quartic + g))
    if initial_q > q_bound + 1e-12:
        raise ValueError("Initial variance is inconsistent with supplied energy")
    gap = kinetic - coupling*q_bound
    return {"barrier": barrier, "q_bound": q_bound, "kinetic_gap": gap,
            "p_bound": conserved_energy/gap,
            "fourth_bound": conserved_energy/g if g else None}


def low_total_excess_gate(excess):
    """g=0, U=R=lambda=1; initial I-Q>0 is a separate assumption."""
    if not 0 <= excess < .25:
        raise ValueError("Need total excess energy in [0, 1/4)")
    root = math.sqrt(excess**2 + 2*excess)
    lower, upper = (1+excess-root)/2, (1+excess+root)/2
    gap = 1-upper
    return {"q_lower": lower, "q_upper": upper, "kinetic_gap": gap,
            "p_operator_bound": 1/(4*lower) + excess/gap}


def collective_soft_mode(sites, momentum=None, g=.2):
    if not isinstance(sites, int) or sites < 1 or g < 0:
        raise ValueError("Need a positive integer site count and g >= 0")
    momentum = float(sites**2 if momentum is None else momentum)
    if momentum < .25:
        raise ValueError("Pure Gaussian collective momentum must be >= 1/4")
    u = np.ones(sites)/math.sqrt(sites)
    projector = np.outer(u, u)
    q = .5*np.eye(sites) + .5*projector
    p = .5*np.eye(sites) + (momentum-.5)*projector
    c = math.sqrt(momentum-.25)*projector
    coefficient = 1+3*g
    value = (sites-1)/4 + coefficient*(sites/4 + .5 + 1/(4*sites))
    return {"Q": q, "P": p, "C": c, "energy": value,
            "vacuum_energy": sites*(1+coefficient)/4,
            "local_p": .5+(momentum-.5)/sites,
            "excess": coefficient/2-.25+coefficient/(4*sites)}


def collapse_time(theta=2.):
    """Finite Gaussian blow-up time for theta>sqrt(2), g=0, U=R=lambda=1."""
    if theta <= math.sqrt(2):
        raise ValueError("Finite-time positive-chirp collapse requires theta > sqrt(2)")
    conserved = .5+.25*theta**2
    determinant = .25

    def radicand(q):
        return q*(conserved-q*q)-determinant*(1-q)

    result, error = quad(lambda u: .5/math.sqrt(radicand(1-u*u)),
                         0., math.sqrt(.5), epsabs=2e-13, epsrel=2e-13)
    critical = math.sqrt((conserved+determinant)/3)
    samples = [.5, 1.]
    if .5 < critical < 1:
        samples.append(critical)
    minimum = min(radicand(q) for q in samples)
    maximum = max(radicand(q) for q in samples)
    return {"theta": theta, "energy": conserved, "time": result,
            "quadrature_error_estimate": error,
            "elementary_lower_bound": 1/(2*math.sqrt(2*maximum)),
            "elementary_upper_bound": 1/(2*math.sqrt(2*minimum))}


def even_coherent_tail(scale, tail_budget=.01, g=.2):
    """Exact pure even superposition of vacuum and parity-paired coherent states.

    Packet centers are (q,p)=(scale,scale**2) and its negative. Small overlaps
    are retained; this does not replace the pure state by a mixed state.
    """
    if scale <= 0 or not 0 < tail_budget < scale**4:
        raise ValueError("Need scale>0 and 0<tail_budget<scale**4")
    weight = tail_budget/scale**4
    alpha = (scale + 1j*scale**2)/math.sqrt(2)
    labels = np.array([0., alpha, -alpha], dtype=complex)
    amplitudes = np.array([math.sqrt(1-weight), math.sqrt(weight/2), math.sqrt(weight/2)])
    bra, ket = labels.conj()[:, None], labels[None, :]
    overlap = np.exp(-.5*(abs(labels[:, None])**2+abs(labels[None, :])**2)+bra*ket)
    x, y = (bra+ket)/math.sqrt(2), (ket-bra)/(1j*math.sqrt(2))
    factors = amplitudes[:, None]*amplitudes[None, :]*overlap
    norm = float(factors.sum().real)
    symbols = {"q": x*x+.5, "p": y*y+.5, "c": x*y,
               "fourth": x**4+3*x*x+.75, "mixed31": (x**3+1.5*x)*y}
    moments = {name: float(np.sum(factors*symbol).real/norm)
               for name, symbol in symbols.items()}
    q, p, c, fourth, mixed = (moments[name] for name in ("q", "p", "c", "fourth", "mixed31"))
    moments.update({"scale": scale, "tail_weight": weight, "normalization": norm,
                    "energy": energy(q, p, fourth, g),
                    "p_derivative": -4*(2*q-p)*c-8*g*mixed,
                    "default_square_energy": p+q*q+g*fourth+.5*(q-p)**2,
                    "default_square_p_derivative": -4*(3*q-p)*c-8*g*mixed})
    return moments


def report():
    g, theta = .2, .3
    initial = chirped_gaussian(chirp=theta)
    initial_energy = energy(initial["q"], initial["p"], initial["fourth"], g)
    soft = []
    for sites in (2, 8, 32, 128):
        row = collective_soft_mode(sites, g=g)
        soft.append({"sites": sites, "collective_p": sites**2,
                     **{name: row[name] for name in ("energy", "vacuum_energy", "local_p", "excess")}})
    return {
        "scope": "Canonical continuum calculations; not a cutoff-uniform locality theorem",
        "evaluation": "Floating-point evaluations, not interval certificates",
        "fixed_energy_gaussians": [fixed_energy_gaussian(s, g=g) for s in (2., 8., 32., 128.)],
        "single_site_protected_example": {"g": g, "theta": theta, "energy": initial_energy,
                                           **one_site_gate(.5, initial_energy, g)},
        "collective_soft_modes": soft,
        "low_total_excess_example": {"g": 0., "excess": .1, **low_total_excess_gate(.1)},
        "gaussian_collapse": collapse_time(),
        "pure_even_tail_family": [even_coherent_tail(scale) for scale in (2., 4., 16., 64., 256.)],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(report(), indent=2, allow_nan=False) + "\n"
    print(serialized, end="")
    if args.output:
        args.output.write_text(serialized, encoding="utf-8")
