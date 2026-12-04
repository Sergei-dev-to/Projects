"""Unitary linear-bath/receiver control for the far-zone multipole EFT.

Not a retarded Maxwell worldtube calculation. The counterterm changes the
static response, not the bath noise; final meter momenta include backaction.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.fft import next_fast_len
from scipy.signal import fftconvolve
from scipy.special import erfc


def pulse(times, start, stop, ramp):
    if not start+2*ramp <= stop or ramp <= 0:
        raise ValueError("Positive ramps fitting inside pulse required")
    result = np.zeros_like(times)
    plateau = (times >= start+ramp) & (times <= stop-ramp)
    result[plateau] = 1
    rising = (times > start) & (times < start+ramp)
    falling = (times > stop-ramp) & (times < stop)
    result[rising] = (1-np.cos(np.pi*(times[rising]-start)/ramp))/2
    result[falling] = (1-np.cos(np.pi*(stop-times[falling])/ramp))/2
    return result


def drude_spectrum(omega, beta=1.0, strength=1.0, cutoff=1.0):
    omega = np.asarray(omega, dtype=float)
    if min(beta, strength, cutoff) <= 0:
        raise ValueError("Positive inverse temperature, strength, and cutoff required")
    thermal = np.full_like(omega, 2/beta)
    nonzero = omega != 0
    thermal[nonzero] = omega[nonzero]/np.tanh(beta*omega[nonzero]/2)
    return strength*cutoff**2*thermal/(cutoff**2+omega**2)


def drude_kernels(ports, dt, beta=1.0, strength=1.0, cutoff=1.0, counterterm=0.0,
                  padding=4):
    """R_ij=int port_i chi_ret port_j; N_ij=int port_i sym_noise port_j.

    The retarded convolution is exact for piecewise constant cells. The
    noise integral uses a padded Fourier grid and the exact cell sinc.
    """
    ports = np.asarray(ports, dtype=float)
    if ports.ndim != 2 or dt <= 0 or padding < 2:
        raise ValueError("Expected port-by-time array, positive dt and padding>=2")
    length = ports.shape[1]
    decay = np.exp(-cutoff*dt)
    kernel = strength*(1-decay)**2*np.exp(-cutoff*dt*np.arange(length))
    kernel[1:] = kernel[:-1].copy()
    kernel[0] = strength*(cutoff*dt-1+decay)
    convolved = np.array([fftconvolve(row, kernel)[:length] for row in ports])
    response = ports@convolved.T-counterterm*dt*(ports@ports.T)
    count = next_fast_len(padding*length)
    omega = 2*np.pi*np.fft.fftfreq(count, dt)
    modes = np.fft.fft(ports, n=count, axis=1)*np.sinc(omega*dt/(2*np.pi))
    noise = ((modes*drude_spectrum(omega, beta, strength, cutoff))
             @modes.conj().T).real*dt/count
    return response, noise


def meter_statistics(response, noise, position_variance=0.5, momentum_variance=0.5,
                     undo_local_shear=True):
    response, noise = np.asarray(response), np.asarray(noise)
    if response.shape != noise.shape or response.ndim != 2 or response.shape[0] < 2:
        raise ValueError("Matching square port matrices, source port first, required")
    if min(position_variance, momentum_variance) <= 0 or position_variance*momentum_variance < .25:
        raise ValueError("Meter variances must satisfy the uncertainty relation")
    meters = len(response)-1
    shear = response[1:, 1:].copy()
    if undo_local_shear:
        shear -= np.diag(np.diag(shear))
    mean = -response[1:, 0]
    covariance = (position_variance*np.eye(meters)+noise[1:, 1:]
                  +momentum_variance*shear@shear.T)
    error = .5*erfc(abs(mean)/np.sqrt(2*np.diag(covariance)))
    baseline = 2*noise[0, 0]
    added = 2*momentum_variance*np.sum(response[0, 1:]**2)
    distance = 4*mean@np.linalg.solve(covariance, mean)
    quantum_distance = 4*mean@np.linalg.solve(position_variance*np.eye(meters)+noise[1:, 1:], mean)
    phase_space = np.block([[covariance, -momentum_variance*shear],
                           [-momentum_variance*shear.T, momentum_variance*np.eye(meters)]])
    symplectic = np.block([[np.zeros((meters, meters)), np.eye(meters)],
                          [-np.eye(meters), np.zeros((meters, meters))]])
    return dict(mean=mean.tolist(), covariance=covariance.tolist(), errors=error.tolist(),
                baseline_decoherence=float(baseline), added_decoherence=float(added),
                total_decoherence=float(baseline+added), pooled_distance_squared=float(distance),
                quantum_displacement_metric=float(quantum_distance),
                helstrom_error_lower_bound=float(.5*(1-np.sqrt(-np.expm1(-quantum_distance/4)))),
                covariance_min_uncertainty=float(np.linalg.eigvalsh(phase_space+.5j*symplectic).min()))


def zero_static_readout_bound(beta, strength, ramp):
    """Upper bound on squared SNR for any linear readout of this response.

    Two cosine ramps of duration ramp, arbitrary intervening holding time.
    Fidelity extends it to arbitrary final measurements on these Gaussian
    meters, not to nonlinear couplings or unrestricted bulk field access.
    """
    if min(beta, strength, ramp) <= 0:
        raise ValueError("Positive inverse temperature, strength and ramp required")
    distance_squared = strength*beta*np.pi**2/(2*ramp)
    return dict(distance_squared=distance_squared,
                minimum_gaussian_error=float(.5*erfc(np.sqrt(distance_squared/8))),
                minimum_quantum_error=float(.5*(1-np.sqrt(-np.expm1(-distance_squared/4)))))


def protocol(holding, dt=.05, ramp=4.0, budget=.02):
    if holding < 4*ramp:
        raise ValueError("Holding time must fit two separated receivers")
    stop = holding+2*ramp
    times = (np.arange(int(np.ceil(stop/dt)))+.5)*dt
    source = pulse(times, 0, stop, ramp)
    middle = ramp+holding/2
    first = pulse(times, ramp, middle, ramp)
    second = pulse(times, middle, ramp+holding, ramp)
    receivers = [row*np.sqrt(budget/(dt*(row@row))) for row in (first, second)]
    return times, np.array([source, *receivers])


def scan():
    rows = []
    for holding in (32., 64., 128., 256.):
        for dt in (.1, .05):
            _, ports = protocol(holding, dt)
            for counterterm in (0., 1.):
                response, noise = drude_kernels(ports, dt, counterterm=counterterm)
                statistics = meter_statistics(response, noise)
                rows.append(dict(holding=holding, dt=dt, counterterm=counterterm,
                                 static_response=1-counterterm, response=response.tolist(),
                                 noise=noise.tolist(), **statistics))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("receiver_response_results.json"))
    args = parser.parse_args()
    rows = scan()
    args.output.write_text(json.dumps({"status": "unitary linear EFT control, not bulk detectors",
                                     "rows": rows}, indent=2), encoding="ascii")
    print(f"Wrote {len(rows)} channel checks to {args.output}")
