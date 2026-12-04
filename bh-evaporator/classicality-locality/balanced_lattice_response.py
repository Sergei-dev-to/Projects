"""Proper-time audit of a balanced spectrum on one fixed lattice regulator."""

import json
import math

import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import quad
from scipy.special import ive


def _asymptotic_polynomials(order=10):
    coefficients = [1.]
    for k in range(1, order+1):
        coefficients.append(coefficients[-1]*(2*k-1)**2/(16*k))
    z = Polynomial(coefficients)
    u = Polynomial([(k+0.5)*a for k, a in enumerate(coefficients)])
    v = Polynomial([(k+0.5)*(k+1.5)*a for k, a in enumerate(coefficients)])
    variance = v*z-u*u
    cancellation = u*z-variance
    return z, u, variance, cancellation


_Z, _U, _VAR, _CANCEL = _asymptotic_polynomials()


def one_mode_functional_comparison(kernel=1., base_mass_squared=1., mass_step=1.,
                                  beta=10., order=2):
    """Formal static determinant versus the stated normal-ordered Fock H.

    Derivatives are with respect to a common additive change of the kernel.
    This is not a no-go for other unitary realizations of a determinant.
    """
    if kernel < 0 or base_mass_squared <= 0 or mass_step <= 0 or beta <= 0:
        raise ValueError("Positive energies and inverse temperature required")
    formal = physical = 0.
    for n in range(order+1):
        energy = kernel+base_mass_squared+n*mass_step
        multiplicity = math.comb(order, n)
        formal += (-1)**n*multiplicity/energy
        boltzmann = math.exp(-beta*energy)
        occupation = (boltzmann/(1-boltzmann) if n % 2 == 0
                      else boltzmann/(1+boltzmann))
        physical += beta*multiplicity*occupation
    return {"formal_derivative": formal, "fock_thermal_derivative": physical}


def heat_kernels(time):
    """B(x)=integral exp(-x*t) H(t), c(x)=integral exp(-x*t) C(t).

    B uses the nonzero-cosine limiting normalization. The large-time
    polynomial form cancels the leading terms analytically, not numerically.
    """
    if time < 0:
        raise ValueError("Proper time must be nonnegative")
    if time == 0:
        return 4., 0.
    if time >= 40:
        r = 1/time
        z, u = _Z(r), _U(r)
        h = z*z*_CANCEL(r)/(8*np.pi**2*time**3)
        c = _VAR(r)*z*(z-0.5*r*u)/(48*np.pi**2*time**2)
        return float(h), float(c)
    z, b1, b2 = ive(np.arange(3), 2*time)
    u1 = 2*(z-b1)
    u2 = 6*z-8*b1+2*b2
    variance = u2*z-u1*u1
    h = 2*z*z*(u1*z-time*variance)
    c = time*time*variance*z*b1/3
    return float(h), float(c)


def _integrate(function, breakpoints=(1., 40.), tolerance=2e-11):
    requested = sorted(set(p for p in breakpoints if p > 0))
    points = [0.]
    for point in requested:
        while points[-1] > 0 and point/points[-1] > 8:
            points.append(points[-1]*8)
        points.append(point)
    points.append(np.inf)
    value = error = 0.
    for lo, hi in zip(points[:-1], points[1:]):
        if np.isinf(hi) and lo >= 1:
            piece, estimate = quad(lambda s: lo*function(lo*s), 1., np.inf,
                                   epsabs=tolerance, epsrel=tolerance, limit=200)
        else:
            piece, estimate = quad(function, lo, hi, epsabs=tolerance,
                                   epsrel=tolerance, limit=200)
        value += piece
        error += estimate
    return float(value), float(error)


def single_species(mass_squared):
    if mass_squared <= 0:
        raise ValueError("Squared mass must be positive")
    outputs = [_integrate(lambda t: math.exp(-mass_squared*t)*heat_kernels(t)[i])
               for i in (0, 1)]
    return {"zero_response": outputs[0][0], "stiffness": outputs[1][0],
            "quadrature_error": [outputs[0][1], outputs[1][1]]}


def balanced_response(spacing, base_mass_squared=1., mass_step=1., order=2):
    """Binomial signed weights, squared physical masses x+n*d.

    Return B_bal/a^4 and c_bal/a^2; spacing=0 gives their candidate limits
    from the proper-time representation, not a fit to lattice data.
    """
    if (spacing < 0 or base_mass_squared <= 0 or mass_step <= 0
            or not isinstance(order, int) or order < 2):
        raise ValueError("Nonnegative spacing and positive squared masses required")
    a2 = spacing**2
    x, delta = base_mass_squared, mass_step

    def restoring_integrand(t):
        if spacing == 0 and order > 2:
            return 0.
        spectral = delta*t if spacing == 0 else -np.expm1(-a2*delta*t)/a2
        return heat_kernels(t)[0]*np.exp(-a2*x*t)*spectral**order

    restoring, restoring_error = _integrate(
        restoring_integrand, (1., 40., 1/a2 if a2 else 40.))
    if order > 2:
        restoring *= a2**(order-2)
        restoring_error *= a2**(order-2)

    def stiffness_integrand(s):
        if s == 0:
            return delta**2/(96*np.pi**2) if spacing == 0 and order == 2 else 0.
        kernel = (1/(96*np.pi**2*s*s) if spacing == 0
                  else heat_kernels(s/a2)[1]/a2**2)
        return kernel*np.exp(-x*s)*(-np.expm1(-delta*s))**order

    stiffness, stiffness_error = _integrate(stiffness_integrand, (1., 40*a2))
    invariant = sum((-1)**n*math.comb(order, n)*(x+n*delta)*np.log(x+n*delta)
                    for n in range(order+1))
    return {"spacing": spacing, "base_mass_squared": x, "mass_step": delta,
            "order": order, "physical_zero_response": restoring,
            "physical_stiffness": stiffness,
            "continuum_stiffness": float(invariant/(96*np.pi**2)),
            "quadrature_error": [restoring_error, stiffness_error]}


if __name__ == "__main__":
    for order in (2, 3):
        for spacing in (1., 0.5, 0.25, 0.125, 0.0625, 0.015625, 0.):
            print(json.dumps(balanced_response(spacing, order=order)))
