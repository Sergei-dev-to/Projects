"""Empty-graph matching sector: a known atom-molecule conversion control.

No spatial background or matter transport exists in this invariant sector.
The radial reduction retains the exact unitary dynamics, not a rate equation.
"""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.stats import hypergeom


def matching_tridiagonal(particles, gap, conversion):
    if not isinstance(particles, int) or particles < 1:
        raise ValueError("A positive integer particle count is required")
    if not np.isfinite(gap) or not np.isfinite(conversion):
        raise ValueError("Finite parameters are required")
    r = np.arange(particles // 2 + 1, dtype=float)
    monomers = particles - 2*r[:-1]
    off = conversion*np.sqrt((r[:-1]+1)*monomers*(monomers-1)/2)
    return gap*r, off


def limiting_ground(particle_scaled_conversion, gap):
    """Energy per initially occupied vertex and dimers per such vertex.

    Hold k_n*sqrt(n) fixed. Positive gap is the empty-edge-favoured regime.
    """
    kappa = abs(particle_scaled_conversion)
    if gap < 0 or not np.isfinite(gap) or not np.isfinite(kappa):
        raise ValueError("Finite coupling and nonnegative gap required")
    if kappa == 0:
        return {"energy_density": 0., "dimer_density": 0.}
    x = 2*kappa/(gap+np.hypot(gap, np.sqrt(12)*kappa))
    nu = x*x/2
    return {"energy_density": gap*nu-kappa*(1-2*nu)*x,
            "dimer_density": nu}


def ground_statistics(particles, gap, conversion):
    diagonal, off = matching_tridiagonal(particles, gap, conversion)
    if len(diagonal) == 1:
        energy, vector = 0., np.ones(1)
    else:
        values, vectors = eigh_tridiagonal(diagonal, off, select="i", select_range=(0, 0))
        energy, vector = values[0], vectors[:, 0]
    probability = vector**2
    r = np.arange(len(diagonal))
    mean = float(r@probability)
    row_lower = diagonal.copy()
    row_lower[:-1] -= np.abs(off)
    row_lower[1:] -= np.abs(off)
    return {"energy_density": float(energy/particles),
            "dimer_density": mean/particles,
            "dimer_density_variance": float(((r-mean)**2)@probability/particles**2),
            "all_edges_off_probability": float(probability[0]),
            "single_edge_probability": 2*mean/(particles*(particles-1)) if particles > 1 else 0.,
            "gershgorin_energy_density_lower": float(row_lower.min()/particles)}


def full_charge_energy_bounds(particles, gap, hopping, conversion):
    """Bounds for the all-candidate-edge model, Q=particles <= vertices.

    Conversion block norm is at most the matching radial off-diagonal.
    With r edges, conditional hopping has norm at most abs(hopping)*r.
    The upper bound is a matching-component variational state. This is
    not a claim that the full ground state is a matching state.
    """
    if not np.isfinite(hopping):
        raise ValueError("Finite hopping required")
    lower = ground_statistics(particles, gap-abs(hopping), conversion)["energy_density"]
    upper = ground_statistics(particles, gap, conversion)["energy_density"]
    return {"lower_energy_density": lower, "upper_energy_density": upper}


def evolved_dimer_distribution(particles, gap, conversion, time):
    diagonal, off = matching_tridiagonal(particles, gap, conversion)
    if not np.isfinite(time):
        raise ValueError("Finite time required")
    h = diags([off, diagonal, off], [-1, 0, 1], shape=(len(diagonal), len(diagonal)), format="csr")
    initial = np.zeros(len(diagonal), dtype=complex)
    initial[0] = 1
    final = expm_multiply(-1j*time*h, initial, traceA=-1j*time*diagonal.sum())
    return np.abs(final)**2


def fragment_count_distribution(particles, fragment_size, dimer_distribution):
    """Exact diagonal matter readout after tracing every edge and other sites.

    Receiver sites must all have been initially occupied. The probability
    of each pattern depends only on its count, so count TV is full reduced
    matter trace distance between two symmetric preparations.
    """
    if (not isinstance(particles, int) or particles < 1
            or not isinstance(fragment_size, int) or not 0 <= fragment_size <= particles):
        raise ValueError("Valid integer particle and fragment counts required")
    p = np.asarray(dimer_distribution)
    if (p.shape != (particles//2+1,) or np.any(p < 0)
            or not np.isclose(p.sum(), 1, atol=1e-10, rtol=0)):
        raise ValueError("Normalized dimer distribution required")
    remaining = particles-2*np.arange(len(p))
    counts = np.arange(fragment_size+1)
    conditional = hypergeom.pmf(counts[:, None], particles, remaining[None, :], fragment_size)
    return conditional@p


def sender_receiver_distance(vertices, removed, fragment_size, gap, kappa, time):
    """Local encoding removes sender particles; receiver is outside sender.

    k_N=kappa/sqrt(vertices) is held identical for both encoded states.
    No geometry is selected: 'outside' means disjoint tensor factors only.
    """
    if (not isinstance(vertices, int) or not isinstance(removed, int)
            or vertices < 2 or not 0 <= removed < vertices):
        raise ValueError("Valid vertex and sender counts required")
    conversion = kappa/np.sqrt(vertices)
    distributions = []
    for particles in (vertices, vertices-removed):
        p = evolved_dimer_distribution(particles, gap, conversion, time)
        distributions.append(fragment_count_distribution(particles, fragment_size, p))
    return float(np.abs(distributions[0]-distributions[1]).sum()/2)


def mean_field_occupation(particle_scaled_conversion, gap, time):
    """Known two-mode mean-field comparison, not an all-time error bound."""
    kappa = particle_scaled_conversion
    if not all(np.isfinite(x) for x in (kappa, gap, time)):
        raise ValueError("Finite parameters required")
    if time == 0:
        return 1.

    def rhs(_, state):
        a, b = state
        return -1j*np.array([np.sqrt(2)*kappa*b*a.conjugate(),
                             gap*b+kappa*a*a/np.sqrt(2)])

    result = solve_ivp(rhs, (0, time), np.array([1+0j, 0j]), rtol=1e-11, atol=1e-13)
    if not result.success:
        raise RuntimeError(result.message)
    return float(abs(result.y[0, -1])**2)


if __name__ == "__main__":
    import json

    rows = []
    for vertices in (100, 400, 1600):
        row = {"vertices": vertices, **ground_statistics(vertices, 5., 1/np.sqrt(vertices))}
        row["one_sender_one_receiver_distance_t1"] = sender_receiver_distance(vertices, 1, 1, 5., 1., 1.)
        row["half_sender_one_receiver_distance_t1"] = sender_receiver_distance(vertices, vertices//2, 1, 5., 1., 1.)
        row["half_sender_twenty_receiver_distance_t1"] = sender_receiver_distance(vertices, vertices//2, 20, 5., 1., 1.)
        rows.append(row)
    print(json.dumps({"limiting_ground": limiting_ground(1., 5.), "finite_size": rows}, indent=2))
