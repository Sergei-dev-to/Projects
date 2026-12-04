"""Closed-surface electric dipole projection and free Maxwell vacuum noise.

Units c=hbar=epsilon0=1. This is an observable-level calculation, not a
completed causal apparatus or a black-hole scattering/noise simulation.
"""

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.special import spherical_jn


def angular_grid(order=24):
    mu, weights = leggauss(order)
    phi = 2*np.pi*np.arange(2*order)/(2*order)
    normals = np.stack(np.broadcast_arrays(np.sqrt(1-mu[:, None]**2)*np.cos(phi),
                                           np.sqrt(1-mu[:, None]**2)*np.sin(phi),
                                           mu[:, None]), axis=-1).reshape(-1, 3)
    measure = np.broadcast_to(weights[:, None]*np.pi/order, (order, 2*order)).ravel()
    return normals, measure


def shell_projection(radius, fields, normals, measure):
    """M_r=(r^3/2) integral dOmega (3 nn-I) E(r n)."""
    fields = np.asarray(fields)
    radial = np.sum(normals*fields, axis=1)
    return radius**3/2*np.sum(measure[:, None]*(3*normals*radial[:, None]-fields), axis=0)


def regular_gain(radius, omega):
    return 2*np.pi*radius**3*spherical_jn(2, abs(np.asarray(omega)*radius))


def outgoing_gain(radius, omega):
    x = np.asarray(omega)*radius
    return np.exp(1j*x)*(1-1j*x-x*x/3)


def vacuum_spectrum(radii, omega):
    """Symmetrized spectral matrix for one Cartesian dipole component."""
    radii = np.asarray(radii)
    gains = regular_gain(radii, omega)
    return abs(omega)**3/(6*np.pi)*np.outer(gains, gains)


def compact_window_transform(omega, half_duration):
    """Fourier transform of cos^4(pi t/(2 tau)), supported on |t|<tau."""
    x = np.asarray(omega)*half_duration
    with np.errstate(divide="ignore", invalid="ignore"):
        result = 3*np.pi**4*np.sinc(x/np.pi)/((x*x-np.pi**2)*(x*x-4*np.pi**2))
    near = (abs(abs(x)-np.pi) < 1e-5) | (abs(abs(x)-2*np.pi) < 1e-5)
    stable = (.75*np.sinc(x/np.pi)
              +.5*(np.sinc(x/np.pi-1)+np.sinc(x/np.pi+1))
              +.125*(np.sinc(x/np.pi-2)+np.sinc(x/np.pi+2)))
    return half_duration*np.where(near, stable, result)


def vacuum_covariance(radii, half_duration, frequency_max, epsabs=1e-10):
    """Same compact window on each shell; explicit finite-frequency control."""
    if half_duration <= 0 or frequency_max <= 0 or np.any(np.asarray(radii) <= 0):
        raise ValueError("Positive radii, duration, and frequency bound required")
    covariance = np.empty((len(radii), len(radii)))
    for i, first in enumerate(radii):
        for j in range(i+1):
            second = radii[j]
            def integrand(omega):
                return (omega**3/(6*np.pi**2)*regular_gain(first, omega)
                        *regular_gain(second, omega)*compact_window_transform(omega, half_duration)**2)
            value = quad(integrand, 0, frequency_max, epsabs=epsabs, epsrel=1e-8, limit=500)[0]
            covariance[i, j] = covariance[j, i] = value
    return covariance
