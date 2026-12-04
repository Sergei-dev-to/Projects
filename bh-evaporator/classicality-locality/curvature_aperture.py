"""Vacuum curvature averaged over finite planar circular apertures.

Observable-level flat-space calculation, not a complete detector channel.
The dimensionless transfer and correlation do not depend on conventions
for the overall gravitational field normalization.
"""

import numpy as np
from scipy.integrate import quad
from scipy.special import j0, j1, jv


def disk_transform(argument):
    """Fourier transform of the normalized uniform disk: 2 J1(x)/x."""
    x = np.asarray(argument, dtype=float)
    small = abs(x) < 1e-4
    safe = np.where(small, 1., x)
    return np.where(small, 1-x*x/8+x**4/192, 2*j1(safe)/safe)


def aperture_angular_integral(omega_radius, separation_ratio=0.):
    """Integral over both propagation hemispheres for D=diag(1,-1,0)/sqrt(2).

    Separation is between disk centers along x, measured in disk radii.
    Returned cross spectrum can have either sign.
    """
    x, separation = float(omega_radius), float(separation_ratio)
    if not np.isfinite(x) or x < 0 or not np.isfinite(separation) or separation < 0:
        raise ValueError("frequency-radius and separation must be finite and nonnegative")

    def integrand(theta):
        sine, cosine = np.sin(theta), np.cos(theta)
        b = sine**4/8
        a = cosine**2+b
        phase = x*separation*sine
        azimuth = a*j0(phase)+b*jv(4, phase)
        return sine*azimuth*disk_transform(x*sine)**2

    return float(4*np.pi*quad(integrand, 0, np.pi/2, epsabs=2e-11,
                              epsrel=2e-9, limit=2000)[0])


def normalized_aperture_transfer(omega_radius):
    """Auto spectrum divided by the pointwise tidal spectrum."""
    return aperture_angular_integral(omega_radius)/(8*np.pi/5)


def spectral_correlation(omega_radius, separation_ratio):
    return (aperture_angular_integral(omega_radius, separation_ratio)
            / aperture_angular_integral(omega_radius))


def canonical_curvature_spectrum(omega, radius, gravitational_hbar=1.):
    """Cosine-integral spectral weight, c=1 and physical TT metric normalization.

    K(t,t') = integral_0^infinity d omega J(omega) cos(omega(t-t')).
    Uses S_TT=(64 pi G)^-1 integral (dot h_ij^2-grad h_ij^2).
    The Cho/Hu coefficient comparison remains unresolved; see the note.
    """
    if (not np.all(np.isfinite([omega, radius, gravitational_hbar]))
            or omega < 0 or radius <= 0 or gravitational_hbar < 0):
        raise ValueError("require nonnegative frequency/coupling and positive radius")
    return (gravitational_hbar*omega**5/(2*np.pi**2)
            * aperture_angular_integral(omega*radius))


if __name__ == "__main__":
    print("Uniform disks; normalized plus tidal projection; both propagation hemispheres")
    print("x=omega*a    J/J_point    x^2*I/(8*pi)    cross/auto (center distance=3a)")
    for x in (.01, .1, 1., 10., 100., 300.):
        integral = aperture_angular_integral(x)
        print(f"{x:10g} {integral/(8*np.pi/5):12.7f} "
              f"{x*x*integral/(8*np.pi):15.7f} {spectral_correlation(x, 3.):29.7f}")
