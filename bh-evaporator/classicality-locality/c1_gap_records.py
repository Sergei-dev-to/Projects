"""Controlled spatial pulse records in the exact hard-box gap Hamiltonian.

Spatial operators are the Mandal-Mohan lattice bosons, not string-target
operators. State-distance bounds use the full occupation interaction.
"""

import numpy as np
from scipy.fft import dst
from scipy.special import ndtr


def gap_energies(occupations):
    raw = np.asarray(occupations)
    if (raw.ndim != 1 or len(raw) == 0 or not np.all(np.isfinite(raw))
            or np.any(raw < 0) or np.any(raw != np.floor(raw))):
        raise ValueError("Nonnegative occupation vector required.")
    r = raw.astype(np.int64)
    n = len(r)
    k = np.arange(1, n+1)
    cumulative = np.cumsum(r[::-1])[::-1]
    levels = (cumulative+n-k+1)[::-1]
    exact = np.sum(levels**2-k**2)/2
    leading = n*np.dot(k, r)
    correction = np.sum(cumulative**2-2*(k-1)*cumulative)/2
    return dict(levels=levels, exact=exact, leading=leading,
                correction=correction)


def difference_moments(means, linear_difference):
    """Mean and variance of D=a.n+n^T min(i,j)n/(2N), n_i Poisson."""
    m = np.asarray(means, dtype=float)
    a = np.asarray(linear_difference, dtype=float)
    if m.ndim != 1 or len(m) == 0 or a.shape != m.shape or np.any(m < 0):
        raise ValueError("Matching vectors and nonnegative means required.")
    n = len(m)
    k = np.arange(1, n+1, dtype=float)
    suffix = np.cumsum(m[::-1])[::-1]-m
    bm = (np.cumsum(k*m)+k*suffix)/n
    diagonal = k/n
    expectation = np.dot(a, m)+(np.dot(m, bm)+np.dot(diagonal, m))/2
    variance = (np.dot(m, (a+bm+diagonal/2)**2)
                + np.sum(k*k*m*(m+2*suffix))/(2*n*n))
    return float(expectation), float(variance)


def bump(x, center, radius):
    z = (np.asarray(x)-center)/radius
    result = np.zeros_like(z)
    interior = abs(z) < 1
    result[interior] = np.exp(-1/(1-z[interior]**2))
    return result


def pulse_profile(n, amplitude):
    if n < 64 or amplitude < 0:
        raise ValueError("Resolved lattice and nonnegative amplitude required.")
    dx = np.pi/(n+1)
    x = dx*np.arange(1, n+1)
    k = np.arange(1, n+1, dtype=float)
    omega = 2/dx*np.sin(k*dx/2)
    source = bump(x, np.pi/2, .2)
    receiver = bump(x, np.pi/2-.65, .15)
    source /= dx*np.sum(source)
    receiver /= dx*np.sum(receiver)
    source_modes = dst(source, type=1, norm="ortho")
    receiver_modes = dst(receiver, type=1, norm="ortho")
    right = bump(x, np.pi/2+.65, .15)
    right /= dx*np.sum(right)
    right_modes = dst(right, type=1, norm="ortho")
    return dict(dx=dx, omega=omega, source=source, receiver=receiver,
                right=right, source_modes=source_modes,
                receiver_modes=receiver_modes, right_modes=right_modes,
                beta=1j*amplitude*np.sqrt(dx/(2*omega))*source_modes,
                quadrature_weights=np.sqrt(dx/(2*omega))*receiver_modes)


def pulse_records(n=65536, amplitude=6., time_interval=(1.1, 1.5),
                  time_samples=401, mode_cutoff=2048):
    if (time_samples < 2 or time_interval[0] < 0
            or time_interval[1] < time_interval[0] or mode_cutoff < 1):
        raise ValueError("Ordered nonnegative time interval required.")
    profile = pulse_profile(n, amplitude)
    dx, omega = profile["dx"], profile["omega"]
    source, receiver, right = (profile[s] for s in ("source", "receiver", "right"))
    source_modes, receiver_modes, right_modes = (
        profile[s] for s in ("source_modes", "receiver_modes", "right_modes"))
    k = np.arange(1, n+1, dtype=float)
    means = amplitude**2*dx*source_modes**2/(2*omega)
    linear = k-omega-k*(k-1)/(2*n)
    difference_mean, difference_variance = difference_moments(means, linear)
    state_distance = min(1., time_interval[1]*np.sqrt(difference_variance))
    weights = amplitude*dx*receiver_modes*source_modes/omega
    times = np.linspace(*time_interval, time_samples)
    cutoff = min(n, mode_cutoff)
    sampled_means = np.sin(times[:, None]*omega[None, :cutoff]) @ weights[:cutoff]
    tail_bound = np.sum(abs(weights[cutoff:]))
    lipschitz = np.sum(abs(weights*omega))
    interpolation_bound = lipschitz*(times[1]-times[0])/2
    mean_lower = max(0., np.min(sampled_means)-tail_bound-interpolation_bound)
    variance = dx*np.sum(receiver_modes**2/omega)/2
    ideal_error_upper = float(ndtr(-mean_lower/np.sqrt(variance)))
    return dict(n=n, amplitude=amplitude, mean_gap_quanta=float(np.sum(means)),
                mean_weighted_quanta=float(np.dot(k, means)),
                hamiltonian_difference_mean=difference_mean,
                hamiltonian_difference_variance=difference_variance,
                state_distance_upper=float(state_distance),
                receiver_mean_lower=float(mean_lower), receiver_variance=float(variance),
                mean_tail_bound=float(tail_bound), mean_interpolation_bound=float(interpolation_bound),
                ideal_error_upper=ideal_error_upper,
                single_error_upper=float(min(1., ideal_error_upper+state_distance)),
                joint_error_upper=float(min(1., 2*ideal_error_upper+state_distance)),
                receiver_reflection_error=float(np.max(abs(right-receiver[::-1]))),
                receiver_mean_asymmetry_bound=float(amplitude*dx*np.sum(
                    abs((receiver_modes-right_modes)*source_modes)/omega)),
                support_overlap=bool(np.any((source != 0) & (receiver != 0))))


def main():
    for n in (4096, 16384, 65536, 262144):
        print(pulse_records(n=n))


if __name__ == "__main__":
    main()
