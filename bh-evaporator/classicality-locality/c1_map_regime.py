"""Classical regime check for the published c=1 phase-space map.

No quantum covariance, record channel, or full nonlinear bulk map is claimed.
"""

import json
import math

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import hyp0f1


C = (2/np.pi)**.25


def profile(y, epsilon, kappa=.5):
    if not 0 < epsilon < .1 or kappa <= 0:
        raise ValueError("Require 0 < epsilon < .1 and positive kappa")
    sigma = np.sqrt(kappa*epsilon)
    z = np.asarray(y)/sigma
    g = np.exp(-z*z/2)
    a = epsilon*(z*z-1)*g
    first = epsilon/sigma*z*(3-z*z)*g
    second = epsilon/sigma**2*(z**4-6*z*z+3)*g
    return a, first, second


def boundary(y, time, epsilon, kappa=.5):
    """q,p divided by sqrt(2*mu); energy divided by mu is -(1-a)."""
    a = profile(y, epsilon, kappa)[0]
    incoming = np.exp(np.asarray(y)-time)
    outgoing = (1-a)*np.exp(time-np.asarray(y))
    return -(outgoing+incoming)/2, -(outgoing-incoming)/2


def scattering_derivative(y, epsilon, kappa=.5):
    a, first, _ = profile(y, epsilon, kappa)
    return (1-a+first)/(1-a)


def roots_on_grid(function, lower, upper, points=4001):
    grid = np.linspace(lower, upper, points)
    values = np.array([function(y) for y in grid])
    roots = list(grid[values == 0])
    for i in np.flatnonzero(values[:-1]*values[1:] < 0):
        roots.append(brentq(function, grid[i], grid[i+1], xtol=1e-14))
    return sorted(roots)


def fold_sample(epsilon, kappa=.5, time=0, depth=.35):
    sigma = np.sqrt(kappa*epsilon)
    def derivative(y):
        a, first, _ = profile(y, epsilon, kappa)
        return ((1-a+first)*np.exp(time-y)-np.exp(y-time))/2
    extrema = roots_on_grid(derivative, -12*sigma, 12*sigma)
    level = -1-depth*epsilon
    crossings = roots_on_grid(lambda y: boundary(y, time, epsilon, kappa)[0]-level,
                              -12*sigma, 12*sigma)
    return {"epsilon": epsilon, "extrema": extrema, "level": level,
            "momenta": sorted(float(boundary(y, time, epsilon, kappa)[1]) for y in crossings)}


def kernel(alpha, derivative=0):
    if derivative < 0 or int(derivative) != derivative or np.any(np.asarray(alpha) < 0):
        raise ValueError("Require nonnegative argument and integer derivative")
    return (-C)**derivative/(2*np.sqrt(np.pi)*math.factorial(derivative))*hyp0f1(derivative+1, -C*np.asarray(alpha))


def linear_bulk_kernel(alpha, xi):
    """The displayed G1 correction after eliminating mu from 2*x+c+1."""
    alpha = np.asarray(alpha, dtype=float)
    quotient = np.empty_like(alpha)
    small = alpha < 1e-4
    quotient[~small] = (C*kernel(alpha[~small])+kernel(alpha[~small], 1))/alpha[~small]
    z = alpha[small]
    quotient[small] = kernel(0)*(-C*C/2+C**3*z/6-C**4*z*z/48+C**5*z**3/720)
    d = 2*xi+2-4*np.euler_gamma+.5*np.log(np.pi/2)
    return np.exp(-2*xi)*(-C*d*kernel(alpha, 1)-quotient)


def noncontact_bound(epsilon, kappa=.5, xi=0.):
    """Absolute bound on the displayed regular part of G2, divided by mu."""
    sigma, r = np.sqrt(kappa*epsilon), np.exp(-xi)
    i0 = 4*epsilon*sigma*np.exp(-.5)
    # Full-line Gaussian integrals; |z^2-1| <= z^2+1 bounds the first.
    ialpha = (2*r*epsilon*sigma*np.sqrt(2*np.pi)*(sigma*sigma+2)*np.exp(sigma*sigma/2)
              + r*epsilon**2*sigma*np.sqrt(np.pi)*np.exp(sigma*sigma/4)
              *(.75+sigma*sigma/4+sigma**4/16))
    return float(2*r*r*kernel(0)**2*((i0*i0+C*i0*ialpha)/np.sqrt(2)
                                     +np.sqrt(np.pi)/2*C*C*i0*i0))


def mapped_pulse(epsilon, kappa=.5, xi=0., time=0.):
    """Eq.4.7 leading asymptotic kernel contribution divided by mu.

    x=.5*log(mu/2)+xi. Integrates the signed phase-space strip, not edges.
    Remainder bound refers ONLY to the amplitude Taylor expansion of this
    contribution. It does not bound omitted bulk kernels or quantum loops.
    """
    sigma = np.sqrt(kappa*epsilon)
    nodes, weights = np.polynomial.legendre.leggauss(16)
    nodes, weights = (nodes+1)/2, weights/2
    r = np.exp(-xi)
    reference = kernel(2*r*np.cosh(time))
    def integrands(z):
        y = sigma*z
        a = profile(y, epsilon, kappa)[0]
        aa = 2*r*np.cosh(y-time)
        bb = r*np.exp(time-y)
        # Zero total signed area permits subtracting the constant kernel.
        exact = a*np.dot(weights, kernel(aa-bb*a*nodes)-reference)
        linear = a*(kernel(aa)-reference)
        quadratic = -.5*bb*a*a*kernel(aa, 1)
        bound = C*C/(24*np.sqrt(np.pi))*bb*bb*abs(a)**3
        bulk = a*np.dot(weights, linear_bulk_kernel(aa-bb*a*nodes, xi)
                                -linear_bulk_kernel(2*r*np.cosh(time), xi))
        return np.array([exact, linear, quadratic, bound, bulk])*sigma
    values = np.array([quad(lambda z: integrands(z)[i], -12, 12,
                            points=[-1, 0, 1], epsabs=1e-15, epsrel=2e-10)[0] for i in range(5)])
    leading = r*kernel(2*r, 1)*(2*kappa*np.sqrt(2*np.pi)-3*np.sqrt(np.pi)/8)
    return {"epsilon": epsilon, "exact_kernel": float(values[0]),
            "linear": float(values[1]), "quadratic": float(values[2]),
            "taylor_error": float(abs(values[0]-values[1]-values[2])),
            "taylor_bound": float(values[3]),
            "linear_bulk_correction": float(values[4]),
            "scaled_kernel": float(values[0]/(epsilon**2*sigma)),
            "t0_scaled_limit": float(leading)}


def slice_sampler(epsilon, kappa=.5, max_depth=20.):
    """Full contour slices at Q=-1-epsilon*depth, and caustic depths."""
    extrema = fold_sample(epsilon, kappa)["extrema"]
    if any(boundary(y, 0, epsilon, kappa)[0] > -1+1e-12 for y in extrema):
        raise ValueError("This slice integral requires the contour to stay at Q <= -1")
    ymax = max(12*np.sqrt(kappa*epsilon), np.arccosh(1+max_depth*epsilon)+.5)
    segments = list(zip([-ymax]+extrema, extrema+[ymax]))
    def moments(depth):
        q = -1-epsilon*depth
        momenta = []
        for lo, hi in segments:
            f_lo = boundary(lo, 0, epsilon, kappa)[0]-q
            f_hi = boundary(hi, 0, epsilon, kappa)[0]-q
            if f_lo*f_hi > 0:
                continue
            y = brentq(lambda y: boundary(y, 0, epsilon, kappa)[0]-q, lo, hi, xtol=1e-14)
            momenta.append(float(boundary(y, 0, epsilon, kappa)[1]))
        p = np.sort(momenta)
        if len(p) % 2:
            raise ValueError("Incomplete Fermi contour")
        n0 = np.sum(p[1::2]-p[::2])-2*np.sqrt(q*q-1)
        n1 = np.sum(p[1::2]**2-p[::2]**2)/2
        return q, n0, n1
    critical = [(-boundary(y, 0, epsilon, kappa)[0]-1)/epsilon for y in extrema]
    points = sorted(d for d in critical if 0 < d < max_depth)
    return moments, points


def contact_correction(epsilon, kappa=.5, xi=0., max_depth=20.):
    """Classical G2 contact term only, divided by mu, at t=0.

    Uses the full multi-edge density, not a two-edge replacement. The
    rest of G2 and quantum ordering/contractions are NOT included.
    """
    moments, points = slice_sampler(epsilon, kappa, max_depth)
    r = np.exp(-xi)
    def integrand(d):
        q, n0, n1 = moments(d)
        return epsilon*r/2*kernel(-2*r*q, 1)*(n0*n0+n1*n1/(q*q))
    result, error = quad(integrand, 0, max_depth, points=points,
                         epsabs=1e-13, epsrel=1e-7, limit=200)
    return float(result), float(error)


if __name__ == "__main__":
    runs = []
    for e in (.02, .01, .005):
        run = mapped_pulse(e, xi=3.)
        run["contact"], run["contact_quadrature_error"] = contact_correction(e, xi=3.)
        run["noncontact_bound"] = noncontact_bound(e, xi=3.)
        runs.append(run)
    print(json.dumps({"fold": fold_sample(.01),
                      "xi": 3., "target": runs,
                      "unfolded_control": [{"epsilon": e,
                         "contact": contact_correction(e, kappa=2, xi=3)[0],
                         "leading": mapped_pulse(e, kappa=2, xi=3)["exact_kernel"]}
                         for e in (.005, .0025, .00125)]}, indent=2))
