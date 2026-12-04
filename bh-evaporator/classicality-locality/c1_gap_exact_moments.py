"""Exact coherent-state moments under the full occupation-quadratic K.

The receiver quadrature may be truncated in mode number. Its omitted
operator has an explicit state-vector norm bound; no Hamiltonian mode
or occupation truncation is made.
"""

import numpy as np
from scipy.stats import poisson

from c1_gap_records import pulse_profile


def coherent_moments(beta, t, count=None):
    beta = np.asarray(beta, dtype=complex)
    n = len(beta)
    count = n if count is None else min(count, n)
    if n == 0 or count < 1:
        raise ValueError("Nonempty coherent state and positive mode count required.")
    k = np.arange(1, n+1, dtype=float)
    m = abs(beta)**2
    phase_delta = np.expm1(-1j*t*k[:count]/n)
    suffix = np.cumsum(m[::-1])[::-1]-m
    prefix = np.cumsum(m[:count]*phase_delta)
    first_exponent = prefix+phase_delta*suffix[:count]
    frequency = k[:count]-k[:count]*(k[:count]-2)/(2*n)
    first = beta[:count]*np.exp(-1j*t*frequency+first_exponent)
    # Connected moments use expm1 to avoid subtracting macroscopic means.
    indices = np.arange(count)
    lo, hi = np.minimum.outer(indices, indices), np.maximum.outer(indices, indices)
    middle = prefix[hi]-prefix[lo]
    paired = (np.cumsum(m[:count]*phase_delta**2)[lo]
              + phase_delta[lo]*middle
              + phase_delta[lo]*phase_delta[hi]*suffix[hi])
    upper_normal = (np.cumsum(m[:count]*abs(phase_delta)**2)[lo]
                    + phase_delta[lo].conj()*middle
                    + phase_delta[lo].conj()*phase_delta[hi]*suffix[hi])
    normal = np.where(indices[:, None] <= indices[None, :], upper_normal,
                      upper_normal.conj())
    aa = np.outer(first, first)*np.expm1(paired-1j*t*(lo+1)/n)
    adag_a = np.outer(first.conj(), first)*np.expm1(normal)
    return first, aa, adag_a


def exact_pulse_readout(n=4096, amplitude=64., t=1.3, mode_cutoff=256):
    p = pulse_profile(n, amplitude)
    beta, weights = p["beta"], p["quadrature_weights"]
    cutoff = min(n, mode_cutoff)
    first, aa, adag_a = coherent_moments(beta, t, cutoff)
    w = weights[:cutoff]
    mean = float(2*np.real(w @ first))
    variance = float(np.dot(w, w)+2*np.real(w @ (aa+adag_a) @ w))
    # Triangle bound applies at every t since every occupation is conserved.
    tail = float(np.sum(abs(weights[cutoff:])*(
        abs(beta[cutoff:])+np.sqrt(abs(beta[cutoff:])**2+1))))
    mean_lower = max(0., mean-tail)
    sd_upper = np.sqrt(max(0., variance))+tail
    error = (sd_upper**2/(sd_upper**2+mean_lower**2)
             if mean_lower > 0 else 1.)
    ideal_first = beta*np.exp(-1j*t*p["omega"])
    return dict(n=n, amplitude=amplitude, t=t, mode_cutoff=cutoff,
                exact_mean_truncated=mean, exact_variance_truncated=variance,
                omitted_quadrature_norm_upper=tail,
                exact_mean_lower=mean_lower, exact_sd_upper=float(sd_upper),
                single_sign_error_upper=float(error),
                joint_sign_error_upper=float(min(1., 2*error)),
                ideal_mean=float(2*np.real(weights @ ideal_first)),
                ideal_variance=float(np.dot(weights, weights)))


def initial_receiver_slope(n=65536, amplitude=256.):
    p = pulse_profile(n, amplitude)
    k = np.arange(1, n+1, dtype=float)
    m = abs(p["beta"])**2
    suffix = np.cumsum(m[::-1])[::-1]-m
    bm = (np.cumsum(k*m)+k*suffix)/n
    factors = 2*p["quadrature_weights"]*p["beta"].imag
    vacuum = float(np.dot(factors, k-k*(k-2)/(2*n)))
    interaction = float(np.dot(factors, bm))
    return dict(vacuum_slope=vacuum, interaction_slope=interaction,
                exact_slope=vacuum+interaction,
                source_receiver_distance=.3)


def native_fermion_sector(beta):
    """Diagonal native observables; these cannot distinguish the two signs."""
    m = abs(np.asarray(beta))**2
    n = len(m)
    k = np.arange(1, n+1, dtype=float)
    cumulative = np.cumsum(m[::-1])[::-1]
    count = float(np.sum(poisson.sf(k-1, cumulative)))
    energy = float(np.sum(cumulative**2+cumulative
                          +2*(n-k+1)*cumulative)/(2*n*n))
    return dict(mean_excited_fermions=count, mean_excited_fraction=count/n,
                mean_excitation_energy=energy,
                rms_count_upper=float(np.sqrt(np.dot(k, m))),
                mean_highest_level_over_n=float(1+cumulative[0]/n))


def main():
    for n in (1024, 4096, 16384):
        print(exact_pulse_readout(n=n, amplitude=np.sqrt(n)))
    print("Before the low-energy continuum cone:")
    for n in (65536, 262144, 1048576):
        print(exact_pulse_readout(n=n, amplitude=np.sqrt(n), t=.2, mode_cutoff=512))


if __name__ == "__main__":
    main()
