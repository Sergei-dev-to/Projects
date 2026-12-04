"""Restricted BMB logarithmic-potential and constituent-population gate.

This is a local large-N effective-action calculation, not a microscopic
real-time simulation, RG completion, or public-record construction.
"""

import numpy as np
from scipy.integrate import quad


def bubble(momentum, mass):
    if mass <= 0 or momentum < 0:
        raise ValueError("Require positive mass and nonnegative Euclidean momentum")
    if momentum == 0:
        return 1/(8*np.pi*mass)
    return np.arctan(momentum/(2*mass))/(4*np.pi*momentum)


def bubble_parameter_integral(momentum, mass):
    return quad(lambda x: 1/np.sqrt(mass**2+x*(1-x)*momentum**2),
                0, 1, epsabs=1e-12, epsrel=1e-12)[0]/(8*np.pi)


def beta_rescaled(coupling, count):
    return 2*coupling**2*(12-np.pi**2*coupling)/count


def beta_derivative(coupling, count):
    return (48*coupling-6*np.pi**2*coupling**2)/count


def rg_reduced_slope(mass, coupling, count, momenta=(), populations=()):
    """Leading-log potential N*M^3*(1-x(M))/(24*pi), plus fixed matter."""
    vacuum = count*(3*(1-coupling)-beta_rescaled(coupling, count))/(24*np.pi)
    return vacuum+slope_over_mass_squared(mass, 0., 0., momenta, populations)


def rg_reduced_slope_derivative(mass, coupling, count, momenta=(), populations=()):
    vacuum = -count*beta_rescaled(coupling, count)*(3+beta_derivative(coupling, count))/(24*np.pi*mass)
    return vacuum+reduced_slope_derivative(mass, 0., momenta, populations)


def log_coefficient(coupling):
    return coupling**2*(np.pi**2*coupling-12)/(12*np.pi)


def collective_kinetic(mass, count):
    """Coefficient Z in (Z/2)*(partial delta M)^2 from scalar determinant."""
    return count/(48*np.pi*mass)


def ring_integral(coupling):
    """Convergent subtracted ring integral, only 0<=coupling<=1.

    Subtract the first three logarithm terms before integration. A tail
    series avoids catastrophic cancellation at large loop momentum.
    """
    if not 0 <= coupling <= 1:
        raise ValueError("No continuation beyond the verified real convergence domain")

    def integrand(z):
        if z == 0:
            return 0.
        u = coupling*np.arctan(z)/z
        if u < .1:
            power, tail = u**4, 0.
            for n in range(4, 24):
                tail -= power/n
                power *= u
        else:
            tail = np.log1p(-u)+u+u*u/2+u**3/3
        return z*z*tail

    return quad(integrand, 0, 1, epsabs=2e-11, epsrel=2e-11)[0]+quad(
        integrand, 1, np.inf, epsabs=2e-11, epsrel=2e-11)[0]


def slope_over_mass_squared(mass, c0, c1, momenta=(), populations=(), reference=1.):
    p, n = np.asarray(momenta), np.asarray(populations)
    if p.shape != n.shape or np.any(n < 0) or mass <= 0 or reference <= 0:
        raise ValueError("Require matched nonnegative occupations and positive scales")
    energy = np.sqrt(p*p+mass*mass)
    return 3*c0+c1+3*c1*np.log(mass/reference)+np.sum(n/(mass*energy))


def reduced_slope_derivative(mass, c1, momenta=(), populations=()):
    p, n = np.asarray(momenta), np.asarray(populations)
    energy = np.sqrt(p*p+mass*mass)
    return 3*c1/mass-np.sum(n*(p*p+2*mass*mass)/(mass*mass*energy**3))


if __name__ == "__main__":
    c1 = log_coefficient(1.)
    coefficient = -3*c1*48*np.pi
    print(f"c1 at BMB coupling: {c1:.12f}")
    print(f"Negative pole mass-squared magnitude N*gamma^2/M^2: {coefficient:.12f}")
    print(f"gamma/M at N=10000: {np.sqrt(coefficient/10000):.12f}")
    print(f"Ring integral f(1): {ring_integral(1.):.12f}")
    print("For c1<0 and positive fixed populations, every nonzero stationary mass is a maximum.")
