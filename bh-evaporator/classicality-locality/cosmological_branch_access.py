"""Leading-WKB canonical-variable benchmark, not a physical detector model."""

import numpy as np
from scipy.special import gamma, hankel1, hyp2f1


def kernels(z, k=1.):
    """Expanding-branch kernels for p0=q'-hq and p1=q', h=k/z."""
    if not np.isfinite(z) or not np.isfinite(k) or z <= 0 or k <= 0:
        raise ValueError('z and k must be positive and finite')
    real = k*z*z/(1+z*z)
    return real+1j*k*z/(1+z*z), real-1j*k/(z*(1+z*z))


def conjugate_overlap(kernel):
    """Absolute overlap of normalized real-oscillator conjugate Gaussians."""
    if not np.isfinite(kernel) or kernel.real <= 0:
        raise ValueError('kernel must be finite with positive real part')
    return float(np.exp(-.25*np.log1p((kernel.imag/kernel.real)**2)))


def covariance(kernel):
    if not np.isfinite(kernel) or kernel.real <= 0:
        raise ValueError('kernel must be finite with positive real part')
    r, i = kernel.real, kernel.imag
    return np.array([[1., -i], [-i, r*r+i*i]])/(2*r)


def phase_space_density(z, power):
    """z^2 times minus log overlap; no physical volume/mode-count prefactor."""
    if not np.isfinite(z) or z < 0 or power not in (1, 3):
        raise ValueError('z must be finite and nonnegative; power must be 1 or 3')
    if z == 0:
        return 0.
    return float(z*z*np.logaddexp(0., -2*power*np.log(z))/4)


def original_band_integral(z):
    if not np.isfinite(z) or z <= 0:
        raise ValueError('z must be positive and finite')
    return float(z**3*np.log1p(z**-2)/12+(z-np.arctan(z))/6)


def massive_branch_kernel(z, nu, k=1.):
    """Physical p0 convention for a minimally coupled massive BD mode."""
    kernels(z, k)
    if not np.isfinite(nu) or not 0 < nu < 1.5:
        raise ValueError('nu must be finite and in (0, 1.5)')
    mode = hankel1(nu, z)
    real = 2*k/(np.pi*z*abs(mode)**2)
    imag = k*((1.5-nu)/z+(hankel1(nu-1, z)/mode).real)
    return real+1j*imag


def branch_interval(t, tp, separation=0., branch=1, hubble=1.):
    """Real de Sitter y from flat-patch coordinates; no lightcone prescription."""
    if branch not in (-1, 1) or not np.isfinite(hubble) or hubble <= 0:
        raise ValueError('branch must be +/-1 and H positive and finite')
    if not all(np.isfinite(x) for x in (t, tp, separation)) or separation < 0:
        raise ValueError('finite times and nonnegative finite separation required')
    a, ap = np.exp(branch*hubble*t), np.exp(branch*hubble*tp)
    eta, etap = -branch/(hubble*a), -branch/(hubble*ap)
    return float(hubble*hubble*a*ap*(separation**2-(eta-etap)**2))


def spacelike_wightman(y, nu, hubble=1.):
    """Massive BD two-point function for real spacelike y>0 in four dimensions."""
    if not np.isfinite(y) or y <= 0 or not np.isfinite(nu) or not 0 < nu < 1.5:
        raise ValueError('y must be positive and nu in (0, 1.5)')
    if not np.isfinite(hubble) or hubble <= 0:
        raise ValueError('H must be positive and finite')
    return float(hubble*hubble*gamma(1.5-nu)*gamma(1.5+nu)
                 *hyp2f1(1.5-nu, 1.5+nu, 2., 1-y/4)/(16*np.pi**2))


if __name__ == '__main__':
    for z in (10., 1., .1):
        a, b = kernels(z)
        print(f'z={z:g}: D0={conjugate_overlap(a):.9f}, '
              f'D1={conjugate_overlap(b):.9f}')
