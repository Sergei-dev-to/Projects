"""Finite-N, two-site low-energy audit of the exact full-square Hamiltonian.

Parity is an exact symmetry reduction, NOT the low-energy approximation.
Only states above a subsequently computed spectral threshold are eliminated.
This does not establish a large-N or continuum effective theory.
"""
import argparse
import json
import math
from numbers import Integral, Real
from pathlib import Path

import numpy as np
from scipy.linalg import eigh, expm


def kron_all(factors):
    result = np.array([[1.]])
    for factor in factors:
        result = np.kron(result, factor)
    return result


def site_data(cutoff=24, flavors=1, kinetic=1., quartic=1., non_gaussian=0., balance=1.):
    if (not isinstance(cutoff, Integral) or isinstance(cutoff, (bool, np.bool_))
            or not isinstance(flavors, Integral) or isinstance(flavors, (bool, np.bool_))
            or cutoff < 4 or flavors < 1):
        raise ValueError("Use integer cutoff >= 4 and positive integer flavors")
    parameters = (kinetic, quartic, non_gaussian, balance)
    if (any(not isinstance(value, Real) or isinstance(value, (bool, np.bool_))
            or not math.isfinite(float(value)) for value in parameters)
            or kinetic <= 0 or quartic <= 0 or non_gaussian < 0 or balance <= 0):
        raise ValueError("Invalid Hamiltonian parameters")
    annihilation = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
    q = (annihilation + annihilation.T)/np.sqrt(2.)
    p = (annihilation - annihilation.T)/(1j*np.sqrt(2.))
    identity = np.eye(cutoff)
    qops, pops = [], []
    for flavor in range(flavors):
        qops.append(kron_all([q if a == flavor else identity for a in range(flavors)]))
        pops.append(kron_all([p if a == flavor else identity for a in range(flavors)]))
    q2 = sum(operator @ operator for operator in qops)
    p2 = sum(operator @ operator for operator in pops)
    h0 = kinetic*p2 + quartic/flavors*(q2 @ q2)
    h0 += non_gaussian*sum((operator @ operator) @ (operator @ operator) for operator in qops)
    occupation = np.array(list(np.ndindex(*([cutoff]*flavors))))
    even = np.flatnonzero(occupation.sum(axis=1) % 2 == 0)
    parity = np.diag((-1.)**occupation.sum(axis=1))
    values, vectors_even = eigh(h0[np.ix_(even, even)])
    vectors = np.zeros((cutoff**flavors, len(even)), dtype=complex)
    vectors[even] = vectors_even
    def transform(operator):
        return vectors.conj().T @ operator @ vectors
    difference = q2-balance*p2
    onsite = transform(difference @ difference)/flavors
    terms = {"same_flavor": [], "distinct_flavor": []}
    for a in range(flavors):
        for b in range(flavors):
            group = "same_flavor" if a == b else "distinct_flavor"
            for weight, operator in ((1., qops[a] @ qops[b]),
                                     (balance**2, pops[a] @ pops[b]),
                                     (-balance, qops[a] @ pops[b]),
                                     (-balance, pops[a] @ qops[b])):
                terms[group].append((2*weight/flavors, transform(operator)))
    return {"energies": values, "vectors": vectors, "h0_full": h0,
            "parity": parity, "even_indices": even, "onsite": onsite,
            "terms": terms, "density": transform(q2)/flavors,
            "qops": qops, "pops": pops, "flavors": flavors, "balance": balance,
            "cutoff": cutoff}


def perturbation_columns(site, columns):
    size = len(site["energies"])
    identity = np.eye(size)
    components = {name: np.zeros((size*size, len(columns)), dtype=complex)
                  for name in ("onsite", "same_flavor", "distinct_flavor")}
    for index, column in enumerate(columns):
        a, b = divmod(int(column), size)
        components["onsite"][:, index] = (
            np.outer(site["onsite"][:, a], identity[:, b])
            + np.outer(identity[:, a], site["onsite"][:, b])).ravel()
        for name, terms in site["terms"].items():
            for weight, operator in terms:
                components[name][:, index] += weight*np.outer(operator[:, a], operator[:, b]).ravel()
    components["total"] = sum(components.values())
    return components


def low_band(site):
    energies = (site["energies"][:, None]+site["energies"][None, :]).ravel()
    top = 2*site["energies"][1]
    low = np.flatnonzero(energies <= top+1e-9)
    high = np.flatnonzero(energies > top+1e-9)
    if not len(high):
        raise ValueError("Cutoff leaves no eliminated high-energy states")
    gap = float(energies[high].min()-energies[low].max())
    return energies, low, high, gap


def connected_diagonal(matrix):
    diagonal = np.diag(matrix).real
    return float(diagonal[3]-diagonal[2]-diagonal[1]+diagonal[0])


def sw_audit(site):
    energies, low, high, gap = low_band(site)
    size = len(site["energies"])
    target = np.array([0, 1, size, size+1])
    components = perturbation_columns(site, target)
    inverse = 1./(energies[target][None, :]-energies[high][:, None])
    h1 = components["total"][target]
    coupling = components["total"][high]
    h2 = .5*((coupling*inverse).conj().T @ coupling
             + coupling.conj().T @ (coupling*inverse))
    component_h2 = {}
    for name, values in components.items():
        if name == "total":
            continue
        v = values[high]
        component_h2[name] = connected_diagonal(np.diag(np.sum(np.abs(v)**2*inverse, axis=0)))
    interference = connected_diagonal(h2)-sum(component_h2.values())
    return {"energies": energies, "low": low, "high": high, "gap": gap,
            "target": target, "components": components, "h1": h1, "h2": h2,
            "h2_components": component_h2, "h2_interference": interference,
            "inverse_denominators": inverse}


def exact_comparison(site, gamma=1e-4, time=.7):
    if (not isinstance(gamma, Real) or not math.isfinite(gamma) or gamma <= 0
            or not isinstance(time, Real) or not math.isfinite(time) or time < 0):
        raise ValueError("Require positive finite gamma and nonnegative finite time")
    audit = sw_audit(site)
    if len(audit["low"]) != 4 or not np.array_equal(audit["low"], audit["target"]):
        raise ValueError("Exact four-state comparison requires an isolated product doublet band")
    size = len(site["energies"])
    dimension = size*size
    perturbation = perturbation_columns(site, np.arange(dimension))["total"]
    hamiltonian = np.diag(audit["energies"])+gamma*perturbation
    eigenvalues, eigenvectors = eigh(hamiltonian, subset_by_index=(0, 4))
    low_vectors = eigenvectors[:, :4]
    overlap = low_vectors[audit["low"]]
    positive = overlap @ overlap.conj().T
    weights, directions = eigh(positive)
    inverse_sqrt = (directions/np.sqrt(weights)) @ directions.conj().T
    # Canonical direct-rotation isometry fixes the effective basis gauge.
    isometry = low_vectors @ overlap.conj().T @ inverse_sqrt
    effective = isometry.conj().T @ hamiltonian @ isometry
    zeroth = np.diag(audit["energies"][audit["low"]])
    first = zeroth+gamma*audit["h1"]
    second = first+gamma**2*audit["h2"]
    def spectral_nonadditivity(matrix):
        values = eigh(matrix, eigvals_only=True)
        return float(values[3]+values[0]-values[2]-values[1])
    receiver = np.kron(np.eye(size), site["density"])
    dressed_receiver = isometry.conj().T @ receiver @ isometry
    bare_receiver = receiver[np.ix_(audit["low"], audit["low"])]
    initial = np.array([1., 1., 1j, -1j])/2
    full_final = expm(-1j*hamiltonian*time) @ (isometry @ initial)
    effective_final = expm(-1j*effective*time) @ initial
    full_expectation = np.vdot(full_final, receiver @ full_final).real
    dressed_expectation = np.vdot(effective_final, dressed_receiver @ effective_final).real
    undressed_expectation = np.vdot(effective_final, bare_receiver @ effective_final).real
    norm_v = float(np.max(np.abs(eigh(perturbation, eigvals_only=True))))
    return {"gamma": gamma, "bare_gap": audit["gap"],
            "actual_gap": float(eigenvalues[4]-eigenvalues[3]),
            "perturbation_norm": norm_v,
            "weyl_gap_lower_bound": audit["gap"]-2*gamma*norm_v,
            "first_order_error": float(np.linalg.norm(effective-first, 2)),
            "second_order_error": float(np.linalg.norm(effective-second, 2)),
            "connected_exact": connected_diagonal(effective),
            "connected_first": gamma*connected_diagonal(audit["h1"]),
            "connected_second": gamma**2*connected_diagonal(audit["h2"]),
            "spectral_nonadditivity_exact": spectral_nonadditivity(effective),
            "spectral_nonadditivity_first": spectral_nonadditivity(first),
            "spectral_nonadditivity_second": spectral_nonadditivity(second),
            "isometry_error": float(np.linalg.norm(isometry.conj().T @ isometry-np.eye(4))),
            "intertwining_residual": float(np.linalg.norm(hamiltonian @ isometry-isometry @ effective)),
            "dressing_norm": float(np.linalg.norm(dressed_receiver-bare_receiver, 2)),
            "dressed_expectation_error": float(abs(full_expectation-dressed_expectation)),
            "undressed_expectation_error": float(abs(full_expectation-undressed_expectation))}


def coefficient_report(site):
    audit = sw_audit(site)
    return {"flavors": site["flavors"], "cutoff": site["cutoff"],
            "onsite_even_energies": site["energies"][:4].tolist(),
            "low_band_dimension": len(audit["low"]), "high_band_gap": audit["gap"],
            "minimum_denominator_magnitude": float(np.min(np.abs(1/audit["inverse_denominators"]))),
            "connected_first_coefficient": connected_diagonal(audit["h1"]),
            "connected_second_coefficient": connected_diagonal(audit["h2"]),
            "second_components": audit["h2_components"],
            "second_interference": audit["h2_interference"]}


def report():
    one = [coefficient_report(site_data(cutoff=d)) for d in (16, 24, 32, 40)]
    two = [coefficient_report(site_data(cutoff=d, flavors=2, non_gaussian=.25))
           for d in (6, 8, 10, 12)]
    site = site_data(cutoff=24)
    comparisons = [exact_comparison(site, gamma) for gamma in (2e-4, 1e-4, 5e-5)]
    return {"scope": "Two-site finite-N low-energy elimination of the SAME full-square H+; no large-N theorem",
            "one_flavor_parameters": {"U": 1., "lambda": 1., "g": 0., "s": 1.},
            "two_flavor_parameters": {"U": 1., "lambda": 1., "g": .25, "s": 1.},
            "one_flavor_cutoffs": one, "two_flavor_projection_countercontrol": two,
            "two_flavor_warning": ("The spectral low band is not a product. Even an onsite-only "
                                   "perturbation has a connected canonical effective diagonal; "
                                   "these four entries of the enlarged effective matrix are NOT "
                                   "an isolated logical-qubit Hamiltonian or conditional eigenenergies."),
            "exact_dressing_checks": comparisons,
            "scaling_limit": "N=1,2 checks do not establish the N->infinity or joint N,L limit",
            "evaluation": "Floating-point convergence and residual checks, not interval certificates"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    serialized = json.dumps(report(), indent=2, allow_nan=False)+"\n"
    print(serialized, end="")
    if arguments.output:
        arguments.output.write_text(serialized, encoding="utf-8")
