"""Exactly conversion-dressed third-order graph transport coefficient.

The expansion is in tagged matter hops, NOT in extensive pair conversion.
It is a connected elastic resolvent coefficient, not a finite-time channel.
"""

import numpy as np
from scipy.linalg import eigh_tridiagonal, expm
from scipy.sparse import diags, eye, lil_matrix
from scipy.sparse.linalg import eigsh, expm_multiply, spsolve

from matching_graph_limit import limiting_ground, matching_tridiagonal


def matching_ground(particles, gap, conversion):
    diagonal, off = matching_tridiagonal(particles, gap, conversion)
    energy, vectors = eigh_tridiagonal(diagonal, off, select="i", select_range=(0, 0))
    vector = vectors[:, 0]
    if vector[0] < 0:
        vector = -vector
    return float(energy[0]), vector


def defect_radial(particles, gap, conversion):
    """One q=2 centre, n-2 q=1 vertices, all remaining q=0.

    A_s: centre occupied with one edge, s other dimers.
    B_s: centre empty with two edges, s other dimers.
    Returns a sparse Hamiltonian and ordered (type, s) basis.
    """
    if not isinstance(particles, int) or particles < 3:
        raise ValueError("At least three particles required")
    if not np.isfinite(gap) or not np.isfinite(conversion):
        raise ValueError("Finite parameters required")
    basis = [(kind, s) for kind, count in (("A", particles-3), ("B", particles-4))
             for s in range(count//2+1)]
    index = {state: row for row, state in enumerate(basis)}
    h = lil_matrix((len(basis), len(basis)), dtype=float)
    for row, (kind, s) in enumerate(basis):
        centre_degree = 1 if kind == "A" else 2
        h[row, row] = gap*(s+centre_degree)
        free = particles-2-centre_degree-2*s
        if (kind, s+1) in index:
            other = index[(kind, s+1)]
            h[row, other] = h[other, row] = conversion*np.sqrt((s+1)*free*(free-1)/2)
        if kind == "A" and ("B", s) in index:
            other = index[("B", s)]
            h[row, other] = h[other, row] = conversion*np.sqrt(2*free)
    return h.tocsr(), basis


def dressed_shortcut_coefficient(particles, gap, conversion, check_gap=True):
    """Positive C_n for one oriented process with kernel -J_L J_C J_R C_n.

    All n(n-1)/2 conversion links are included in the dressed matching
    state. q=2 propagates along its occupied candidate edge in the middle
    step. The candidate hop projected between symmetric defect states is
    delta_(s,s')/(n-2), not an independent mean-field edge probability.
    """
    energy, ground = matching_ground(particles, gap, conversion)
    h, basis = defect_radial(particles, gap, conversion)
    source = np.zeros(len(basis))
    a_indices = []
    for row, (kind, s) in enumerate(basis):
        if kind == "A":
            r = s+1
            source[row] = ground[r]*np.sqrt(2*r*(particles-2*r)/(particles*(particles-1)))
            a_indices.append(row)
    defect_gap = None
    if check_gap:
        if len(basis) < 3:
            smallest = np.linalg.eigvalsh(h.toarray())[0]
        else:
            smallest = eigsh(h, k=1, which="SA", return_eigenvectors=False,
                             v0=np.ones(len(basis)), tol=1e-11)[0]
        defect_gap = float(smallest-energy)
        if defect_gap <= 0:
            raise ValueError("Matching energy must lie below this symmetric defect spectrum")
    shifted = h.copy()
    shifted.setdiag(h.diagonal()-energy)
    response = spsolve(shifted, source)
    coefficient = float(response[a_indices]@response[a_indices]/(particles-2))
    source_norm = float(source@source)
    source_energy = float(source@shifted@source)
    mean_dimers = float(np.arange(len(ground))@(ground**2))
    energy_sum_rule = (particles-2)/(particles*(particles-1))*(gap*mean_dimers-energy)
    # Entire q=2 component, not only the permutation-symmetric block.
    gap_lower = 1.5*gap-np.sqrt(.25*gap**2+2*conversion**2*(particles-3))
    lower = source_norm**3/source_energy**2/(particles-2) if source_norm > 0 and gap_lower > 0 else None
    return {"coefficient": coefficient, "particles_times_coefficient": particles*coefficient,
            "symmetric_defect_gap": defect_gap, "full_defect_gap_lower": float(gap_lower),
            "coefficient_lower": lower, "source_norm_squared": source_norm,
            "source_energy": source_energy, "source_energy_sum_rule": energy_sum_rule,
            "matching_energy": energy, "radial_basis": basis,
            "source": source, "response": response}


def thermodynamic_coefficient_prediction(kappa, gap):
    """Two-channel large-n prediction for n*C_n, not an all-time theorem."""
    if gap <= 0 or kappa == 0:
        raise ValueError("Positive gap and nonzero kappa required")
    nu = limiting_ground(kappa, gap)["dimer_density"]
    return float((2*nu)**2/(kappa**2*(1-2*nu)))


def thermodynamic_coefficient_limit(kappa, gap):
    """Proved n*C_n limit for 0 < abs(kappa) < gap; see CUTOFF_TRANSPORT_LIMIT.md."""
    if not np.isfinite(kappa) or not np.isfinite(gap) or not 0 < abs(kappa) < gap:
        raise ValueError("Use finite 0 < abs(kappa) < gap")
    return thermodynamic_coefficient_prediction(kappa, gap)


def _cutoff_channel_data(particles, gap, kappa):
    thermodynamic_coefficient_limit(kappa, gap)
    conversion = abs(kappa)/np.sqrt(particles)
    energy, ground = matching_ground(particles, gap, conversion)
    ground = np.abs(ground)
    nu = limiting_ground(kappa, gap)["dimer_density"]
    width = min(nu, .5-nu)/2
    density = np.arange(len(ground))/particles
    cutoff = np.clip(2-2*np.abs(density-nu)/width, 0., 1.)
    packet = cutoff*ground
    h, basis = defect_radial(particles, gap, conversion)
    signs = np.array([(-1.)**(s+(1 if kind == "A" else 2)) for kind, s in basis])
    channels = np.zeros((len(basis), 2))
    source = np.zeros(len(basis))
    for row, (kind, s) in enumerate(basis):
        r = s+(1 if kind == "A" else 2)
        channels[row, 0 if kind == "A" else 1] = packet[r]
        if kind == "A":
            source[row] = ground[r]*np.sqrt(2*r*(particles-2*r)/(particles*(particles-1)))
    x = np.sqrt(2*nu)
    reduced = abs(kappa)*np.array([[1/x, -np.sqrt(2*(1-x*x))],
                                  [-np.sqrt(2*(1-x*x)), 2*(1-x*x)/x]])
    shifted = diags(signs)@h@diags(signs)-energy*eye(len(basis), format="csr")
    source_amplitude = np.array([x*np.sqrt(1-x*x), 0.])
    lower_gap = 1.5*gap-np.sqrt(.25*gap**2+2*conversion**2*(particles-3))
    return {"shifted": shifted, "channels": channels, "reduced": reduced,
            "source_amplitude": source_amplitude, "source": source,
            "a_mask": np.array([kind == "A" for kind, _ in basis]),
            "lower_gap": lower_gap}


def cutoff_channel_diagnostics(particles, gap, kappa):
    """Check the two-channel intertwining residual in the positive ground gauge.

    No fitted packet is used. The compact density cutoff removes endpoint
    singularities from the coefficient differences in the convergence proof.
    """
    data = _cutoff_channel_data(particles, gap, kappa)
    channels, reduced = data["channels"], data["reduced"]
    source, source_amplitude = data["source"], data["source_amplitude"]
    action = data["shifted"]@channels
    amplitudes = np.linalg.solve(reduced, source_amplitude)
    trial = channels@amplitudes
    residual = source-action@amplitudes
    error = np.linalg.norm(residual)/data["lower_gap"]
    a_norm = np.linalg.norm(trial[data["a_mask"]])
    factor = particles/(particles-2)
    return {"channel_gram": channels.T@channels,
            "intertwining_residual": float(np.linalg.norm(action-channels@reduced)),
            "source_residual": float(np.linalg.norm(source-channels@source_amplitude)),
            "inverse_vector_error_upper": float(error),
            "scaled_coefficient_lower": float(factor*max(0., a_norm-error)**2),
            "scaled_coefficient_upper": float(factor*(a_norm+error)**2),
            "limit": thermodynamic_coefficient_limit(kappa, gap)}


def finite_time_defect_kernel(particles, gap, kappa, left_time, right_time):
    """Scaled one-defect two-pulse kernel, not a full communication channel.

    The middle occupied-link overlap is P_A/(n-2). The returned error bound
    compares exact radial unitary evolution with the cutoff two-channel
    trial at this finite n; no large-n rate is assumed.
    """
    if not np.isfinite(left_time) or not np.isfinite(right_time):
        raise ValueError("Finite times required")
    data = _cutoff_channel_data(particles, gap, kappa)
    h, channels, reduced = data["shifted"], data["channels"], data["reduced"]
    source, b = data["source"], data["source_amplitude"]
    trace = h.diagonal().sum()
    left = expm_multiply(1j*left_time*h, source, traceA=1j*left_time*trace)
    right = expm_multiply(-1j*right_time*h, source, traceA=-1j*right_time*trace)
    small_left = expm(1j*left_time*reduced)@b
    small_right = expm(-1j*right_time*reduced)@b
    trial_left, trial_right = channels@small_left, channels@small_right
    residual = np.linalg.norm(h@channels-channels@reduced)
    source_error = np.linalg.norm(source-channels@b)
    left_bound = source_error+abs(left_time)*residual*np.linalg.norm(b)
    right_bound = source_error+abs(right_time)*residual*np.linalg.norm(b)
    mask, factor = data["a_mask"], particles/(particles-2)
    kernel = factor*np.vdot(left[mask], right[mask])
    trial_kernel = factor*np.vdot(trial_left[mask], trial_right[mask])
    kernel_bound = factor*(left_bound*np.linalg.norm(source)
                           +np.linalg.norm(trial_left)*right_bound)
    limit_kernel = np.conj(small_left[0])*small_right[0]
    return {"scaled_kernel": complex(kernel), "scaled_trial_kernel": complex(trial_kernel),
            "limit_kernel": complex(limit_kernel), "kernel_error_upper": float(kernel_bound),
            "left_vector_error": float(np.linalg.norm(left-trial_left)),
            "right_vector_error": float(np.linalg.norm(right-trial_right)),
            "left_vector_error_upper": float(left_bound),
            "right_vector_error_upper": float(right_bound)}


def thermodynamic_coefficient_bounds(kappa, gap):
    """Proved liminf/limsup bounds for n*C_n at k_n=kappa/sqrt(n)."""
    kappa = abs(kappa)
    if not 0 < kappa < gap:
        raise ValueError("Use 0 < abs(kappa) < gap for the uniform gap bound")
    nu = limiting_ground(kappa, gap)["dimer_density"]
    x_squared = 2*nu
    gamma = 1.5*gap-np.sqrt(.25*gap**2+2*kappa**2)
    return {"liminf_lower": x_squared**2*(1-x_squared)/kappa**2,
            "limsup_upper": x_squared*(1-x_squared)/gamma**2,
            "full_defect_gap_lower": gamma}


def two_channel_residual_certificate(particles, gap, conversion):
    """Finite-size certificate for a trial inverse, using the full defect gap.

    This controls the coefficient at this N; a sequence of certificates
    is not by itself a proof of convergence for all N.
    """
    result = dressed_shortcut_coefficient(particles, gap, conversion, check_gap=False)
    lower_gap = result["full_defect_gap_lower"]
    if lower_gap <= 0 or conversion == 0:
        raise ValueError("Positive certified gap and nonzero conversion required")
    energy, ground = matching_ground(particles, gap, conversion)
    h, basis = defect_radial(particles, gap, conversion)
    kappa = abs(conversion)*np.sqrt(particles)
    x = np.sqrt(2*limiting_ground(kappa, gap)["dimer_density"])
    reduced = np.array([[kappa/x, -kappa*np.sqrt(2*(1-x*x))],
                        [-kappa*np.sqrt(2*(1-x*x)), 2*kappa*(1-x*x)/x]])
    amplitudes = np.linalg.solve(reduced, [x*np.sqrt(1-x*x), 0.])
    trial = np.array([amplitudes[0]*ground[s+1] if kind == "A"
                      else amplitudes[1]*ground[s+2]
                      for kind, s in basis])
    residual = result["source"]-(h@trial-energy*trial)
    error = float(np.linalg.norm(residual)/lower_gap)
    norm_a = float(np.linalg.norm([v for v, (kind, _) in zip(trial, basis) if kind == "A"]))
    factor = particles/(particles-2)
    return {"inverse_vector_error_upper": error,
            "scaled_coefficient_lower": factor*max(0., norm_a-error)**2,
            "scaled_coefficient_upper": factor*(norm_a+error)**2,
            "scaled_exact": result["particles_times_coefficient"]}


if __name__ == "__main__":
    import json

    rows = []
    for n in (20, 100, 400, 1600):
        result = dressed_shortcut_coefficient(n, 5., 1/np.sqrt(n))
        rows.append({"particles": n, **{key: result[key] for key in
                     ("coefficient", "particles_times_coefficient", "symmetric_defect_gap", "coefficient_lower",
                      "source_norm_squared")}})
    print(json.dumps(rows, indent=2))
