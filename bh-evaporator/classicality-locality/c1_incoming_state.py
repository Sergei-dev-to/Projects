"""Incoming chiral-sea phase pulse; not a bulk target-field dictionary.

The infinite chiral sea occupies Fourier modes n >= 0. Particle and hole
counts use its off-diagonal blocks, not a finite filled band with two edges.
"""

import numpy as np
from scipy.linalg import hankel


def phase(z, nu):
    z = np.asarray(z)
    return nu * z * np.exp(-z*z/2)


def phase_derivative(z, nu):
    z = np.asarray(z)
    return nu * (1-z*z) * np.exp(-z*z/2)


def spectrum(nu, length=80., points=32768):
    if not np.isfinite(nu) or length < 20 or points < 256 or points % 2:
        raise ValueError("Use finite nu, length >= 20, and an even grid >= 256.")
    z = (np.arange(points)-points//2)*length/points
    phi = phase(z, nu)
    # Centering removes a harmless translation phase from the coefficients.
    coefficients = np.fft.fft(np.fft.ifftshift(np.expm1(1j*phi)))/points
    phase_coefficients = np.fft.fft(np.fft.ifftshift(phi))/points
    modes = np.rint(np.fft.fftfreq(points)*points).astype(int)
    power = np.abs(coefficients)**2
    positive, negative = modes > 0, modes < 0
    particles = float(np.sum(-modes[negative]*power[negative]))
    holes = float(np.sum(modes[positive]*power[positive]))
    vacuum_exponent = float(np.sum(modes[positive]
                                   * np.abs(phase_coefficients[positive])**2))
    frequency = 2*np.pi/length
    energy = float(frequency/2*np.sum(modes**2*power))
    energy_variance = float(frequency**2*np.sum(modes[positive]**3
                                      * np.abs(phase_coefficients[positive])**2))
    return dict(coefficients=coefficients, phase_coefficients=phase_coefficients,
                modes=modes, energy=energy, energy_variance=energy_variance,
                particles=particles, holes=holes,
                semiclassical=abs(nu)*np.exp(-.5)/np.pi,
                vacuum_exponent=vacuum_exponent)


def particle_probabilities(result, cutoff=160):
    coefficients = result["coefficients"]
    if cutoff < 1 or 2*cutoff >= len(coefficients)//2:
        raise ValueError("The crossing-block cutoff must stay below the FFT edge.")
    crossing = hankel(coefficients[-np.arange(1, cutoff+1)],
                      coefficients[-np.arange(cutoff, 2*cutoff)])
    probabilities = np.linalg.eigvalsh(crossing @ crossing.conj().T)
    if probabilities.min() < -1e-11 or probabilities.max() > 1+1e-10:
        raise ArithmeticError("Crossing block is not a contraction.")
    return np.clip(probabilities, 0, 1)


def excess_kernel(z1, z2, nu, edge=0.):
    """Sea-subtracted projector kernel away from coincidence, with its limit.

    Positive-momentum occupation gives C0(s)=i*exp(i*edge*s)/(2*pi*s).
    This is a continuum chiral-sea prescription, not lattice on-site density.
    """
    separation = z1-z2
    if separation == 0:
        return -phase_derivative(z1, nu)/(2*np.pi)
    return (1j*np.exp(1j*edge*separation)
            * np.expm1(1j*(phase(z1, nu)-phase(z2, nu)))
            / (2*np.pi*separation))


def main():
    print("nu, particles, holes, classical_each, vacuum_exponent")
    for nu in (.1, 1., 5., 10., 20., 50., 100.):
        result = spectrum(nu, length=160., points=65536)
        print(nu, *(result[key] for key in
                     ("particles", "holes", "semiclassical", "vacuum_exponent")),
              sep=", ")
    result = spectrum(20., length=160., points=65536)
    print("nu=20 energy in hbar/sigma", result["energy"],
          "variance in (hbar/sigma)^2", result["energy_variance"],
          "fractional standard deviation",
          np.sqrt(result["energy_variance"])/result["energy"])
    for nu in (1., 5., 10.):
        result = spectrum(nu, length=40.)
        probabilities = particle_probabilities(result, cutoff=160)
        print("crossing", nu, "mean", probabilities.sum(), "variance",
              np.sum(probabilities*(1-probabilities)), "log_P_vacuum",
              np.log1p(-probabilities).sum(), "boson_prediction",
              -result["vacuum_exponent"])


if __name__ == "__main__":
    main()
