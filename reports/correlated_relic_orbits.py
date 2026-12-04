"""Self-gravitating equilibrium density noise and orbital kicks in a periodic cube.

Units are SI internally. A fixed-N, stationary Gibbs state of the softened
gravitating Hamiltonian is evaluated on the dilute homogeneous branch by
linear collisionless Maxwellian response (random-phase approximation).
Test bodies respond to gravity smoothed on the measurement scale R.
Mass contrast X uses w=exp[-r^2/(2R^2)] summed over periodic images.
"""
from math import exp, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import dawsn


G = 6.67430e-11
PC = 3.08567758149e16
SOLAR = 1.98847e30
YEAR = 31557600.
M = 2.176434e-8
SPEED = 200e3
AGE = 1e10*YEAR


def static_spectral_check(eta):
    # Integral of S_0(k,omega)/|epsilon(k,omega)|^2 in x=omega/(sqrt(2)ks).
    def density(x):
        real = 1-eta+2*eta*x*dawsn(x)
        imag = eta*sqrt(pi)*x*exp(-x*x)
        return exp(-x*x)/(sqrt(pi)*(real*real+imag*imag))
    result = 2*quad(density, 0, 12, epsabs=1e-10)[0]
    np.testing.assert_allclose(result, 1/(1-eta), rtol=1e-10)


def patch(density, length_pc=40., radius_pc=1., softening_pc=.1, tail=8):
    rho = density*SOLAR/PC**3
    size, radius, softening = (x*PC for x in (length_pc,radius_pc,softening_pc))
    k0 = 2*pi/size
    jeans_k = sqrt(4*pi*G*rho)/SPEED
    # Compress the signed 3D lattice by squared radius; retain kR up to tail.
    nmax = int(np.ceil(tail/(k0*radius)))
    squares = np.arange(-nmax,nmax+1)**2
    n2, mult = np.unique((squares[:,None,None]+squares[None,:,None]+squares).ravel(),
                         return_counts=True)
    use = (n2>0) & (np.sqrt(n2)*k0*radius<=tail)
    k, mult = k0*np.sqrt(n2[use]), mult[use]
    gravity_filter = np.exp(-.5*(k*softening)**2)
    eta = gravity_filter*(jeans_k/k)**2
    if np.max(eta) >= 1:
        raise ValueError("unstable homogeneous mode")
    weights = mult*np.exp(-(k*radius)**2)
    power = M*rho/size**3 * weights/(1-eta)
    tau = sqrt(pi/2)/(k*SPEED*(1-eta))
    mass_rms = (2*pi)**1.5*radius**3*sqrt(np.sum(power))
    mass_gain = sqrt(np.sum(weights/(1-eta))/np.sum(weights))
    tau_mass = np.sum(power*tau)/np.sum(power)
    force_var = (4*pi*G*gravity_filter/k)**2*power
    # Stationary power spectrum is largest at zero frequency. Parseval gives
    # the 2*T*tau bound along any prescribed test trajectory, mode by mode.
    # Cauchy-Schwarz also bounds the impulse variance by T^2 times force variance.
    kick = sqrt(np.sum(force_var*np.minimum(AGE**2,2*AGE*tau)))
    return mass_rms, mass_gain, tau_mass/YEAR, kick, max(eta)


def near_threshold(fraction, density=.01):
    # Separate formal stable-branch stress test: one fundamental cosine mode.
    rho = density*SOLAR/PC**3
    size = fraction*SPEED*sqrt(pi/(G*rho))
    k = 2*pi/size
    d = 1-fraction**2
    amplitude = sqrt(2*M*rho/size**3/d)
    mass_positive_half_wave = amplitude*size**3/pi
    tau = sqrt(pi/2)/(k*SPEED*d)
    kick = 4*pi*G*amplitude/k * min(AGE,sqrt(2*AGE*tau))
    return size/PC, mass_positive_half_wave, tau/YEAR, kick


if __name__ == "__main__":
    for eta in (0., .3, .9, .99):
        static_spectral_check(eta)
    for density in (.01,1.):
        result = patch(density)
        np.testing.assert_allclose(result,patch(density,tail=7),rtol=1e-10)
        print(f"rho={density}: rms kg, amplitude gain, tau yr, 10 Gyr kick bound m/s, eta_max")
        print(result)
    # The ballistic, infinite-box Gaussian mass correlation has integral
    # sqrt(2) R/s. The absence of low modes gives a small finite-box correction.
    assert abs(patch(.01)[2]*YEAR/(sqrt(2)*PC/SPEED)-1)<.04
    wavelength = 1e4*PC
    threshold_density = pi*SPEED**2/(G*wavelength**2)*PC**3/SOLAR
    print("10 kpc mode at lower density: wavelength pc, excess kg, tau yr, kick bound m/s")
    print(near_threshold(sqrt(.01/threshold_density)))
    print("10 kpc homogeneous stability threshold in solar masses/pc^3:", threshold_density)
    print("99% Jeans wavelength: box pc, excess kg, tau yr, 10 Gyr kick bound m/s")
    print(near_threshold(.99))
