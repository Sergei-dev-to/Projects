"""Known thermal record controls; neither model is a closed quantum fluid.

The coherent ladder checks the failure of an isolated-pair extrapolation.
Relative entropy is not a lower bound on record distinguishability.
"""

import json

import numpy as np
from scipy.linalg import eigh_tridiagonal


def thermal_pair(beta_low, beta_gap, angle, pairs=1):
    """Opposite passive rotations of two independent thermal oscillators."""
    if beta_low <= 0 or beta_gap < 0 or pairs < 1:
        raise ValueError("Positive low frequency, nonnegative gap, positive count")
    r_low, r_high = np.exp(-beta_low), np.exp(-beta_low-beta_gap)
    n_low = r_low / (-np.expm1(-beta_low))
    n_high = r_high / (-np.expm1(-beta_low-beta_gap))
    numerator = (-np.expm1(-beta_low)) * (-np.expm1(-beta_low-beta_gap))
    excess = (r_low+r_high)*2*np.sin(angle)**2
    log_visibility = -pairs*np.log1p(excess/numerator)
    relative_entropy = pairs*beta_gap*(n_low-n_high)*np.sin(2*angle)**2
    return dict(log_visibility=float(log_visibility),
                relative_entropy=float(relative_entropy),
                trace_distance_upper_bound=float(min(1, np.sqrt(relative_entropy/2))))


def ladder_unitary(first_mode, last_mode, angle):
    """One-particle exp(-i angle K), K[n+1,n] = sqrt(n(n+1))."""
    if not 1 <= first_mode < last_mode:
        raise ValueError("Require 1 <= first_mode < last_mode")
    modes = np.arange(first_mode, last_mode+1, dtype=float)
    off = np.sqrt(modes[:-1]*(modes[:-1]+1))
    values, vectors = eigh_tridiagonal(np.zeros(len(modes)), off)
    unitary = (vectors*np.exp(-1j*angle*values)) @ vectors.T
    return modes, unitary


def coherent_ladder(beta_gap, angle, last_mode, first_mode=1):
    """Exact finite-mode relative entropy, with no Fock occupation cutoff.

The relative rotation is twice the branch rotation. Pairing its symmetric
transition probabilities makes the thermal energy change a positive sum.
"""
    if beta_gap <= 0:
        raise ValueError("Positive dimensionless gap required")
    modes, relative = ladder_unitary(first_mode, last_mode, 2*angle)
    r = np.exp(-beta_gap*modes)
    occupations = r / (-np.expm1(-beta_gap*modes))
    energy_difference = modes[:, None]-modes[None, :]
    occupation_difference = occupations[None, :]-occupations[:, None]
    terms = energy_difference*occupation_difference*abs(relative)**2
    entropy = beta_gap*np.sum(np.tril(terms, -1))
    return dict(relative_entropy=float(entropy),
                thermal_dimensionless_energy=float(beta_gap*np.dot(modes, occupations)),
                first_mode=int(first_mode), last_mode=int(last_mode))


def infinite_ladder(beta_gap, angle, thermal_tail=45):
    """SL(2,R) limit for all modes n>=1; excludes the scalar zero mode."""
    if beta_gap <= 0:
        raise ValueError("Positive dimensionless gap required")
    modes = np.arange(1, int(np.ceil(thermal_tail/beta_gap))+1, dtype=float)
    r = np.exp(-beta_gap*modes)
    energy = beta_gap*np.sum(modes*r/(-np.expm1(-beta_gap*modes)))
    return dict(relative_entropy=float(energy*2*np.sinh(2*angle)**2),
                thermal_dimensionless_energy=float(energy))


def ladder_heterodyne(beta_gap, angle, last_mode, access_first, access_last):
    """Achievable error bound for joint heterodyne on an output frequency band.

This is frequency-mode access, not localized receiver access. Opposite
    branches have conjugate complex Gaussian heterodyne covariances C=I+N.
Their classical Bhattacharyya coefficient bounds the equal-prior error.
"""
    if beta_gap <= 0 or not 1 <= access_first <= access_last <= last_mode:
        raise ValueError("Positive gap and nonempty band within the cutoff required")
    modes, branch = ladder_unitary(1, last_mode, angle)
    r = np.exp(-beta_gap*modes)
    occupations = r/(-np.expm1(-beta_gap*modes))
    selected = branch[access_first-1:access_last, :]
    covariance = (selected*occupations) @ selected.conj().T
    covariance += np.eye(len(covariance))
    sign, logdet = np.linalg.slogdet(covariance)
    average_sign, average_logdet = np.linalg.slogdet(covariance.real)
    if abs(sign-1) > 1e-9 or abs(average_sign-1) > 1e-9:
        raise ArithmeticError("Heterodyne covariance must be positive definite")
    log_overlap = min(0.0, float(logdet-average_logdet))
    overlap = np.exp(log_overlap)
    return dict(log_bhattacharyya=log_overlap,
                equal_prior_error_upper_bound=float(overlap/2),
                trace_distance_lower_bound=float(1-overlap),
                modes=access_last-access_first+1)


def main():
    rows = []
    for gap in (0.2, 0.1, 0.05):
        for angle in (0.03, 0.15):
            limit = infinite_ladder(gap, angle)
            finite = coherent_ladder(gap, angle, int(32/gap))
            readout = ladder_heterodyne(gap, angle, int(24/gap),
                                       int(0.5/gap), int(2/gap))
            rows.append(dict(gap=gap, angle=angle, finite=finite,
                             limit=limit, high_frequency_readout=readout))
    print(json.dumps(dict(status="known conditional controls, not novelty",
                          pair=thermal_pair(1, 0.01, np.pi/4, pairs=10),
                          ladder=rows), indent=2))


if __name__ == "__main__":
    main()
