"""Exact inverted-oscillator channels and an incoming-pulse leakage bound.

Both reference channels have the same filled sea. This is a specified
fermionic completion, not a claimed nonperturbative bosonic-string vacuum.
"""

import numpy as np
from scipy.special import expit, loggamma

from c1_incoming_state import spectrum


def amplitudes(energy):
    """Reflection and transmission for E/hbar, in a fixed Mellin convention."""
    energy = np.asarray(energy, dtype=float)
    common_phase = loggamma(.5-1j*energy).imag
    reflection = np.sqrt(expit(-2*np.pi*energy))*np.exp(1j*(common_phase-np.pi/4))
    transmission = np.sqrt(expit(2*np.pi*energy))*np.exp(1j*(common_phase+np.pi/4))
    return reflection, transmission


def scattering_matrix(energy):
    reflection, transmission = amplitudes(energy)
    return np.array([[reflection, transmission], [transmission, reflection]])


def circle_leakage(nu, mu_over_hbar, sigma, length=160., points=65536):
    """Numerical energy-grid control; FFT noise is not a nonperturbative signal."""
    if mu_over_hbar <= 0 or sigma <= 0:
        raise ValueError("Positive sea depth and pulse width required.")
    result = spectrum(nu, length=length, points=points)
    c = result["coefficients"]
    indices = np.arange(1, points//2)
    particles = np.cumsum(abs(c[-indices][::-1])**2)[::-1]
    holes = np.cumsum(abs(c[indices][::-1])**2)[::-1]
    frequency = 2*np.pi/(length*sigma)
    particle_energy = -mu_over_hbar+frequency*(indices-.5)
    hole_energy = -mu_over_hbar-frequency*(indices-.5)
    leak = np.sum(expit(2*np.pi*particle_energy)*particles
                  + expit(2*np.pi*hole_energy)*holes)
    return dict(transmitted_excitations=float(leak),
                total_excitations=float(np.sum(particles+holes)),
                high_particle_count=float(np.sum(particles[particle_energy > -mu_over_hbar/2])))


def line_leakage_bound(nu, mu_over_hbar, sigma):
    """Analytic continuum bound using the exact scattering probability.

    Separate energies at -mu/2 and control the high-energy Fourier tail
    by integral |U''|^2. No numerical tail is used in this bound.
    """
    if not np.all(np.isfinite([nu, mu_over_hbar, sigma])):
        raise ValueError("Finite parameters required.")
    if mu_over_hbar <= 0 or sigma <= 0:
        raise ValueError("Positive sea depth and pulse width required.")
    total_bound = nu**2*np.sqrt(3)/(4*np.sqrt(2*np.pi))
    derivative_norm = (15*np.sqrt(np.pi)*nu**2/8
                       + 153*np.sqrt(np.pi/2)*nu**4/256)
    threshold = mu_over_hbar*sigma/2
    tail_bound = 27*derivative_norm/(512*np.pi*threshold**3)
    low_bound = expit(-np.pi*mu_over_hbar)*total_bound
    leak_bound = min(total_bound, low_bound+tail_bound)
    vacuum_probability = np.exp(-nu**2/(4*np.pi))
    return dict(total_bound=total_bound, high_tail_bound=tail_bound,
                low_energy_bound=low_bound, leakage_bound=leak_bound,
                right_trace_distance_upper=min(1., np.sqrt(leak_bound)),
                right_error_lower=max(0., (1-np.sqrt(leak_bound))/2),
                left_error_upper=min(.5, (vacuum_probability+leak_bound)/2),
                global_vacuum_probability=vacuum_probability)


def main():
    for nu, eps, kappa in ((20., .01, .5), (20., .01, 2.)):
        sigma = np.sqrt(kappa*eps)
        depth = nu/(eps*sigma)
        print("pulse", dict(nu=nu, epsilon=eps, kappa=kappa,
                            sigma=sigma, mu_over_hbar=depth))
        print(line_leakage_bound(nu, depth, sigma))
    for depth in (.5, 1., 2., 4.):
        print("finite-depth control", depth,
              circle_leakage(1., depth, 1.),
              line_leakage_bound(1., depth, 1.)["leakage_bound"])


if __name__ == "__main__":
    main()
