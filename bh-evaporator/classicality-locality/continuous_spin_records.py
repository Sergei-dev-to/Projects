"""Finite-resolution public records versus the spin instrument's rank-one limit.

Hermitian couplings L_a = sqrt(gamma*g_a) J_a, vacuum fields, no source
Hamiltonian. tau=gamma*T. These are state-family bounds, not diamond norms.
"""

import numpy as np
from scipy.linalg import expm
from scipy.stats import ncx2, norm

from spin_record_rigidity import coherent_state, spin_matrices


def _parameters(spin, tau, strengths, direction=None):
    g = np.asarray(strengths, dtype=float)
    if (not np.isfinite(spin) or spin <= 0 or not np.isfinite(tau) or tau < 0
            or g.shape != (3,) or np.any(~np.isfinite(g)) or np.any(g <= 0)):
        raise ValueError("Positive spin/three strengths and nonnegative finite time required")
    if direction is None:
        return g, None
    n = np.asarray(direction, dtype=float)
    if n.shape != (3,) or np.any(~np.isfinite(n)) or not np.isclose(n@n, 1, atol=1e-12, rtol=0):
        raise ValueError("A unit direction is required")
    return g, n


def output_overlap(spin, tau, strengths, direction):
    """Exact continuum joint overlap with unchanged spin and coherent outputs.

    Dense finite-spin verification only. The reference field amplitudes are
    sqrt(gamma*g_a)*j*n_a. Its contraction generates -sum(L_a-l_a)^2/2.
    """
    g, n = _parameters(spin, tau, strengths, direction)
    matrices = spin_matrices(spin)
    identity = np.eye(matrices.shape[1])
    q = sum(rate*(a-spin*component*identity)@(a-spin*component*identity)
            for rate, a, component in zip(g, matrices, n))
    state = coherent_state(spin, n)
    return float(np.vdot(state, expm(-tau*q/2)@state).real)


def record_certificate(spin, tau, strengths, fragments, resolution, direction=None):
    """Bound probability that ANY fragment's ANY coordinate misses its input.

    Each fragment owns three output time bins of duration T/fragments and
    uses fixed homodyne readouts. The joint trace-distance penalty is added
    once, not once per observer. Coordinates are not angular distances.
    """
    g, n = _parameters(spin, tau, strengths, direction)
    if (not isinstance(fragments, (int, np.integer)) or fragments < 1
            or not np.isfinite(resolution) or resolution <= 0):
        raise ValueError("Positive integer fragment count and resolution required")
    transverse = np.sum(g)-(np.min(g) if n is None else np.dot(g, n*n))
    exponent = spin*tau*transverse/2
    distance = np.sqrt(-np.expm1(-exponent))
    z = 2*resolution*spin*np.sqrt(g*tau/fragments)
    tails = 2*norm.sf(z)
    with np.errstate(divide="ignore"):
        ideal_failure = -np.expm1(fragments*np.log1p(-tails).sum())
    return {
        "spin": float(spin), "tau": float(tau), "fragments": int(fragments),
        "coordinate_resolution": float(resolution),
        "joint_trace_distance_upper_bound": float(distance),
        "source_fidelity_lower_bound": float(np.exp(-exponent)),
        "ideal_any_fragment_failure": float(ideal_failure),
        "any_fragment_failure_upper_bound": float(min(1, ideal_failure+distance)),
    }


def effect_spectrum_summary(spin, radius):
    """Normalized exp(2*a*Jz) spectrum, without allocating a spin matrix."""
    if spin <= 0 or not np.isfinite(spin) or radius < 0 or not np.isfinite(radius):
        raise ValueError("Positive finite spin and nonnegative finite radius required")
    d = 2*spin+1
    if radius == 0:
        return {"second_first_ratio": 1., "largest_eigenvalue": 1/d, "effective_rank": d}
    return {
        "second_first_ratio": float(np.exp(-2*radius)),
        "largest_eigenvalue": float(np.expm1(-2*radius)/np.expm1(-2*d*radius)),
        "effective_rank": float(np.tanh(d*radius)/np.tanh(radius)),
    }


def isotropic_effect_quantile(spin, tau, probability=.95):
    """Upper Born radius quantile; not a first-passage or anisotropic law."""
    if spin <= 0 or tau <= 0 or not 0 < probability < 1:
        raise ValueError("Positive spin/time and an interior probability required")
    d = 2*spin+1
    radius = np.sqrt(tau*ncx2.ppf(probability, df=3, nc=d*d*tau))
    return {"radius": float(radius), **effect_spectrum_summary(spin, radius)}


def cat_output_overlap(spin, tau, strengths, direction):
    """Exact overlap for (|n>+|-n>)/sqrt(2) and its two-branch output state."""
    g, n = _parameters(spin, tau, strengths, direction)
    matrices = spin_matrices(spin)
    identity = np.eye(matrices.shape[1])
    states = [coherent_state(spin, n), coherent_state(spin, -n)]
    cat = sum(states)/np.sqrt(2)
    overlap = 0j
    for state, branch in zip(states, [n, -n]):
        q = sum(rate*(a-spin*component*identity)@(a-spin*component*identity)
                for rate, a, component in zip(g, matrices, branch))
        overlap += np.vdot(state, expm(-tau*q/2)@cat)/np.sqrt(2)
    return overlap


def cat_certificate(spin, tau, strengths, fragments, direction):
    """Equal antipodal cat, fixed matched homodyne sign decoder in each bin.

    Success means every decoder agrees with a final source projection onto
    |+n> or |-n>; leaving that source subspace also counts as failure.
    """
    g, n = _parameters(spin, tau, strengths, direction)
    base = record_certificate(spin, tau, g, fragments, 1, n)
    exponent = spin*tau*(np.sum(g)-np.dot(g, n*n))/2
    if np.all(g == g[0]):
        distance = base["joint_trace_distance_upper_bound"]
    else:
        distance = min(1, 2*np.sqrt(-np.expm1(-exponent/2)))
    signal = spin*spin*tau*np.dot(g, n*n)
    tail = norm.sf(2*np.sqrt(signal/fragments))
    ideal_failure = -np.expm1(fragments*np.log1p(-tail))
    return {
        "joint_branch_state_trace_distance_upper_bound": float(distance),
        "any_fragment_branch_failure_upper_bound": float(min(1, distance+ideal_failure)),
        "source_distance_from_equal_mixture_upper_bound": float(min(1, distance+.5*np.exp(-2*signal))),
        "source_fragment_distance_from_branch_mixture_upper_bound": float(
            min(1, distance+.5*np.exp(-2*signal*(1-1/fragments)))),
    }


if __name__ == "__main__":
    import json

    rows = []
    for j in [1e4, 1e8, 1e12]:
        tau, count = j**-1.5, round(j**.25)
        rows.append({
            "isotropic_records": record_certificate(j, tau, [1, 1, 1], count, .3),
            "anisotropic_records": record_certificate(j, tau, [.8, 1, 1.2], count, .3),
            "isotropic_effect_at_95pct_radius": isotropic_effect_quantile(j, tau),
        })
    print(json.dumps(rows, indent=2))
