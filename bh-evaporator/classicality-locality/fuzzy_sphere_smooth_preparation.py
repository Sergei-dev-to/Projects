"""Smooth gauge-equivariant strain flows and their Cartesian Jacobians.

The complete flow defines a unitary pullback on wavefunctions; this module
does not evolve a quantum state under the matrix Hamiltonian.
"""

import numpy as np
from scipy.integrate import solve_ivp


def smooth_step(z):
    z = np.asarray(z, float)
    value = np.zeros_like(z)
    derivative = np.zeros_like(z)
    value[z >= 1] = 1.
    mask = (z > 0) & (z < 1)
    x = z[mask]
    from scipy.special import expit
    with np.errstate(over='ignore'):
        log_ratio = 1/x-1/(1-x)
    y = expit(-log_ratio)
    value[mask] = y
    derivative[mask] = np.exp(-np.logaddexp(0., log_ratio)-np.logaddexp(0., -log_ratio)
        +np.logaddexp(-2*np.log(x), -2*np.log1p(-x)))
    return value, derivative


def window(eigenvalues, bounds=(-1., 1.), ramp=.25):
    lo, hi = bounds
    if not 0 < ramp < (hi-lo)/2:
        raise ValueError('Require a nonempty plateau and positive ramps.')
    left, dl = smooth_step((np.asarray(eigenvalues)-lo)/ramp)
    right, dr = smooth_step((hi-np.asarray(eigenvalues))/ramp)
    return left*right, (dl*right-left*dr)/ramp


def eigen_velocity(eigenvalues, bounds=(-1., 1.), ramp=.25):
    values = np.asarray(eigenvalues, float)
    f, fp = window(values, bounds, ramp)
    total = np.sum(f)
    if total <= .25:
        return np.zeros_like(values), 0.
    chi, chip = smooth_step((total-.25)/.25)
    chip = chip/.25
    mean = f @ values/total
    a = chi*f*(values-mean)
    b = fp*(values-mean)+f
    diagonal = chip*fp*f*(values-mean)+chi*b*(1-f/total)
    divergence = np.sum(diagonal)
    for i in range(len(values)):
        for j in range(i):
            delta = values[i]-values[j]
            if abs(delta) < 1e-10:
                quotient = chi*(b[i]+b[j])/2
            else:
                quotient = (a[i]-a[j])/delta
            divergence += 2*quotient
    return a, float(divergence)


def smearing(x, bounds=(-1., 1.), ramp=.25):
    values, u = np.linalg.eigh(x)
    a, _ = eigen_velocity(values, bounds, ramp)
    return (u*a) @ u.conj().T


def flow(x, parameter, bounds=(-1., 1.), ramp=.25, rtol=1e-10):
    values, u = np.linalg.eigh(x)
    if parameter == 0:
        return x.copy(), 0.
    def rhs(t, state):
        a, divergence = eigen_velocity(state[:-1], bounds, ramp)
        return np.concatenate((a, [divergence]))
    sol = solve_ivp(rhs, (0., parameter), np.concatenate((values, [0.])),
                    rtol=rtol, atol=rtol*.01)
    if not sol.success:
        raise RuntimeError(sol.message)
    endpoint = sol.y[:, -1]
    return (u*endpoint[:-1]) @ u.conj().T, float(endpoint[-1])


def pullback_value(wavefunction, x, parameter, bounds=(-1., 1.), ramp=.25):
    """Evaluate U(parameter) psi at x; spectator matrices can be closure arguments."""
    previous, log_jacobian = flow(x, -parameter, bounds, ramp)
    return np.exp(log_jacobian/2)*wavefunction(previous)
