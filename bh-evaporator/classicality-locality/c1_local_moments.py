"""Smeared native moment access in the spatial phase-pulse experiment.

Supplied lattice geometry and a continuum closure comparison; not gravity.
"""

import json

import numpy as np
from scipy.sparse import diags

from c1_spatial_export import bump, classical_edges


def local_operators(x, hbar, center=1.2, width=.3):
    dx = x[1]-x[0]
    sites = len(x)
    weight = bump(x-center, width)
    if weight.sum() == 0:
        raise ValueError("Window contains no sites")
    weight /= dx*weight.sum()
    w = diags(weight, format="csr")
    p = diags([np.full(sites-1, 1j*hbar/(2*dx)),
               np.full(sites-1, -1j*hbar/(2*dx)),
               [-1j*hbar/(2*dx)], [1j*hbar/(2*dx)]],
              [-1, 1, -(sites-1), sites-1], shape=(sites, sites), format="csr")
    return [w, (w@p+p@w)/2, p@w@p]


def moment_statistics(orbitals, operators, hbar):
    """Exact symmetrized Wick covariance, retaining every cross term."""
    action = [a@orbitals for a in operators]
    occupied = [orbitals.conj().T@av for av in action]
    scale = 2*np.pi*hbar
    means = scale*np.array([np.trace(b).real for b in occupied])
    covariance = np.empty((len(operators), len(operators)))
    for i in range(len(operators)):
        for j in range(len(operators)):
            covariance[i, j] = scale**2*(np.vdot(action[i], action[j])
                                          - np.trace(occupied[i]@occupied[j])).real
    return means, covariance


def edge_moments(edges, highest=2):
    edges = np.asarray(edges)
    if len(edges) % 2 or np.any(np.diff(edges) < 0):
        raise ValueError("Require ordered pairs of occupied interval edges")
    return np.array([np.sum(edges[1::2]**(r+1)-edges[::2]**(r+1))/(r+1)
                     for r in range(highest+1)])


def two_edge_stress(m0, m1):
    if np.any(np.asarray(m0) <= 0):
        raise ValueError("Require positive occupied momentum measure")
    return m1*m1/m0+m0**3/12


def classical_window(time, sign, center=1.2, width=.3, samples=201):
    """Integrate pointwise closure; closure of averaged moments is different."""
    x = np.linspace(center-width, center+width, samples)
    weight = bump(x-center, width)
    weight /= np.trapezoid(weight, x)
    moments = np.array([edge_moments(classical_edges(q, time, sign)) for q in x])
    averages = np.trapezoid(weight[:, None]*moments, x, axis=0)
    closure = np.trapezoid(weight*two_edge_stress(moments[:, 0], moments[:, 1]), x)
    return averages, float(closure)


if __name__ == "__main__":
    from c1_spatial_export import evolve, initial_orbitals

    classical, closure = classical_window(.5, -1, center=1.4, width=.65, samples=801)
    results = []
    for sites, hbar in [(2048, .025), (4096, .0125), (8192, .00625), (16384, .00625)]:
        x, v = initial_orbitals(sites, hbar, sign=-1)
        means, covariance = moment_statistics(evolve(v, hbar, .5),
                                              local_operators(x, hbar, 1.4, .65), hbar)
        distance = means[2]-closure-.1
        bound = covariance[2, 2]/(covariance[2, 2]+distance**2) if distance > 0 else 1.
        results.append({"sites": sites, "hbar": hbar, "means": means.tolist(),
                        "covariance": covariance.tolist(), "one_sided_bound": float(bound)})
    print(json.dumps({"classical_moments": classical.tolist(), "pointwise_closure": closure,
                      "runs": results}, indent=2))
