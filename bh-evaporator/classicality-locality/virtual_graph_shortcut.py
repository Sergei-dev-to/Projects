"""Charge-conserving virtual shortcuts in a bounded evolving-graph control.

Background bonds are supplied. Candidate edges consume two hard-core
particles when created. This is a low-energy kernel, not emergent spacetime.
"""

import numpy as np
from scipy.integrate import quad
from scipy.special import exp1, gammaln, roots_genlaguerre


def graph_sector(vertices, background, candidates, charge, gap, hopping, conversion):
    """Exact sector N_particles + 2*N_candidate_edges = charge.

    Returns H and (edge_bitmask, particle_bitmask) basis. Background edges
    are fixed and are not counted in the variable part of the charge.
    """
    if not isinstance(vertices, int) or vertices < 2 or charge < 0:
        raise ValueError("At least two vertices and nonnegative charge required")
    background = [tuple(sorted(edge)) for edge in background]
    candidates = [tuple(sorted(edge)) for edge in candidates]
    all_edges = background+candidates
    if (len(set(all_edges)) != len(all_edges)
            or any(len(e) != 2 or e[0] < 0 or e[0] >= e[1] or e[1] >= vertices for e in all_edges)):
        raise ValueError("Distinct valid background and candidate edges required")
    basis = [(edges, particles) for edges in range(1 << len(candidates))
             for particles in range(1 << vertices)
             if particles.bit_count()+2*edges.bit_count() == charge]
    if not basis:
        raise ValueError("The requested sector is empty")
    index = {state: i for i, state in enumerate(basis)}
    h = np.zeros((len(basis), len(basis)))
    for column, (edges, particles) in enumerate(basis):
        h[column, column] = gap*edges.bit_count()
        active = background+[edge for a, edge in enumerate(candidates) if edges & (1 << a)]
        for i, j in active:
            mask = (1 << i) | (1 << j)
            if (particles & mask).bit_count() == 1:
                h[index[(edges, particles ^ mask)], column] -= hopping
        for a, (i, j) in enumerate(candidates):
            mask = (1 << i) | (1 << j)
            occupied = particles & mask
            if not (edges & (1 << a)) and occupied == mask:
                target = (edges | (1 << a), particles ^ mask)
                h[index[target], column] += conversion
            elif (edges & (1 << a)) and occupied == 0:
                target = (edges ^ (1 << a), particles | mask)
                h[index[target], column] += conversion
    return h, basis


def feshbach_kernel(hamiltonian, basis, energy=0):
    """Exact energy-dependent self-energy on the all-candidate-edges-off sector."""
    p = [i for i, (edges, _) in enumerate(basis) if edges == 0]
    q = [i for i, (edges, _) in enumerate(basis) if edges != 0]
    h = np.asarray(hamiltonian)
    if not p or not q:
        raise ValueError("Both retained and virtual sectors must be nonempty")
    coupling = h[np.ix_(q, p)]
    kernel = coupling.conj().T@np.linalg.solve(energy*np.eye(len(q))-h[np.ix_(q, q)], coupling)
    return kernel, p


def bridge_kernel(gap, hopping, conversion, energy=0):
    """Four-site, three-particle elastic kernel for one candidate bridge.

    Background 0--1 and 2--3; candidate 1--2. Initial particles 0,1,2;
    final particles 1,2,3. This is not a transition probability or rate.
    """
    z = np.asarray(gap)-energy
    if hopping < 0 or np.any(z <= (1+np.sqrt(5))*hopping/2):
        raise ValueError("Energy must lie below the virtual chain spectrum")
    return -conversion**2*hopping**3/(z**4-3*z*z*hopping**2+hopping**4)


def bath_bridge_kernel(bare_gap, hopping, conversion, energies, weights, energy=0):
    """Elastic bath-ground-state matrix element of the virtual kernel.

    energies are eigenvalues of H_bath,on measured from the off-bath ground
    energy; weights are its spectral measure in the off-bath ground state.
    No projection onto the on-bath ground state alone is made.
    """
    energies, weights = np.asarray(energies), np.asarray(weights)
    if (energies.shape != weights.shape or energies.ndim != 1
            or np.any(weights < 0) or not np.isclose(weights.sum(), 1)):
        raise ValueError("A normalized positive spectral measure is required")
    return float(np.dot(weights, bridge_kernel(bare_gap+energies, hopping, conversion, energy)))


def network_virtual_kernel(adjacency, candidate, initial, final, gap, hopping, conversion,
                           energy=0, enable_candidate_hopping=True):
    """Three-particle sector, one virtual edge, without allocating its full P sector.

    Retained configurations contain both candidate endpoints and one extra
    particle at initial/final. The virtual sector contains that one particle.
    """
    a = np.asarray(adjacency, dtype=float).copy()
    if (a.ndim != 2 or a.shape[0] != a.shape[1] or not np.allclose(a, a.T)
            or np.any(a < 0) or np.any(np.diag(a) != 0)):
        raise ValueError("A symmetric nonnegative loop-free adjacency is required")
    i, j = candidate
    if (len({i, j, initial, final}) != 4 or min(i, j, initial, final) < 0
            or max(i, j, initial, final) >= len(a) or a[i, j] != 0):
        raise ValueError("Distinct valid sites and an absent candidate edge required")
    if enable_candidate_hopping:
        a[i, j] = a[j, i] = 1
    if hopping < 0 or gap-energy <= hopping*np.max(a.sum(axis=1)):
        raise ValueError("Use energy below the virtual spectrum's degree bound")
    resolvent_column = np.linalg.solve((gap-energy)*np.eye(len(a))-hopping*a,
                                      np.eye(len(a))[:, initial])
    return float(-conversion**2*resolvent_column[final])


def ohmic_inverse_moment(gap, exponent, cutoff, power=4):
    """E[(gap+E)^(-power)] for E~Gamma(exponent, scale=cutoff).

    The exponent-zero case is a point mass at E=0. Laplace integration is
    stable also for exponents below one, where the energy density diverges.
    """
    if gap <= 0 or exponent < 0 or cutoff <= 0 or power <= 0:
        raise ValueError("Positive gap/cutoff/power and nonnegative exponent required")
    integral = quad(lambda u: np.exp((power-1)*np.log(u)-u
                                    -exponent*np.log1p(cutoff*u/gap)-gammaln(power)),
                    0, np.inf, epsabs=2e-12, epsrel=2e-12)[0]
    return integral/gap**power


def ohmic_bridge_kernel(gap, hopping, conversion, exponent, cutoff, order=96):
    if exponent == 0:
        return float(bridge_kernel(gap, hopping, conversion))
    if exponent < 0 or cutoff <= 0:
        raise ValueError("Nonnegative exponent and positive cutoff required")
    nodes, weights = roots_genlaguerre(order, exponent-1)
    weights *= np.exp(-gammaln(exponent))
    return bath_bridge_kernel(gap, hopping, conversion, cutoff*nodes, weights)


def ohmic_ground_overlap_squared(exponent, infrared_cutoff, ultraviolet_cutoff=1):
    if exponent < 0 or infrared_cutoff <= 0 or ultraviolet_cutoff <= 0:
        raise ValueError("Positive cutoffs and nonnegative exponent required")
    return float(np.exp(-exponent*exp1(infrared_cutoff/ultraviolet_cutoff)))


if __name__ == "__main__":
    import json

    rows = []
    gap, hopping, conversion, cutoff = 5., 1., .1, 1.
    for exponent in [0., .5, 2., 10.]:
        exact = ohmic_bridge_kernel(gap, hopping, conversion, exponent, cutoff)
        rows.append({
            "ohmic_exponent": exponent,
            "kernel_magnitude": abs(exact),
            "finite_quench_energy_lower_bound": conversion**2*hopping**3/(gap+exponent*cutoff)**4,
            "ground_overlap_squared_at_ir_1e_minus_12": ohmic_ground_overlap_squared(exponent, 1e-12),
        })
    print(json.dumps(rows, indent=2))
