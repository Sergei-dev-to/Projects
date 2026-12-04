"""Finite-N fluctuation checks for flux-only three-matrix quantum mechanics.

The potential omits the common action factor N; kinetic normalization omits
the same factor. No BMN mass term and no ghost coordinates are included.
"""

import json
import numpy as np
from scipy.linalg import null_space
from scipy.integrate import quad
from scipy.optimize import brentq

from bmn_orbit_source_gate import su2_generators


def comm(a, b):
    return a @ b - b @ a


def hermitian_basis(n):
    basis = []
    for k in range(1, n):
        a = np.zeros((n, n), complex)
        a[np.arange(k), np.arange(k)] = 1
        a[k, k] = -k
        basis.append(a / np.sqrt(k * (k + 1)))
    for i in range(n):
        for j in range(i):
            a = np.zeros((n, n), complex)
            a[i, j] = a[j, i] = 1 / np.sqrt(2)
            basis.append(a)
            a = np.zeros((n, n), complex)
            a[i, j], a[j, i] = 1j / np.sqrt(2), -1j / np.sqrt(2)
            basis.append(a)
    return np.asarray(basis)


def inner(a, b):
    return float(np.sum(a * np.swapaxes(b, -1, -2)).real)


def potential(x, alpha):
    quartic = -sum(np.trace(comm(a, b) @ comm(a, b)).real
                   for a in x for b in x) / 4
    cubic = (2j * alpha * np.trace(x[0] @ comm(x[1], x[2]))).real
    return float(quartic + cubic)


def gradient(x, alpha):
    result = []
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        result.append(sum(comm(x[b], comm(x[b], x[i])) for b in range(3))
                      + 2j * alpha * comm(x[j], x[k]))
    return np.asarray(result)


def hessian_action(x, a, alpha):
    result = []
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        value = sum(comm(a[b], comm(x[b], x[i]))
                    + comm(x[b], comm(a[b], x[i]))
                    + comm(x[b], comm(x[b], a[i])) for b in range(3))
        value += 2j * alpha * (comm(a[j], x[k]) + comm(x[j], a[k]))
        result.append(value)
    return np.asarray(result)


def sphere_hessian_action(l, a, kappa, alpha):
    divergence = sum(comm(l[j], a[j]) for j in range(3))
    result = []
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        laplace = sum(comm(b, comm(b, a[i])) for b in l)
        result.append(kappa**2 * (laplace - comm(l[i], divergence))
                      + 2j * kappa * (alpha - kappa)
                      * (comm(l[j], a[k]) - comm(l[k], a[j])))
    return np.asarray(result)


def reduced_kinetic(x, velocity):
    """Classical Gauss reduction at an irreducible point, common N omitted."""
    basis = hermitian_basis(x.shape[-1])
    gauge = [1j*np.asarray([comm(t, y) for y in x]) for t in basis]
    inertia = np.asarray([[inner(a, b) for b in gauge] for a in gauge])
    source = np.asarray([inner(a, velocity) for a in gauge])
    connection = np.linalg.solve(inertia, source)
    horizontal = velocity-sum(c*a for c, a in zip(connection, gauge))
    return dict(kinetic=inner(horizontal, horizontal)/2,
                unreduced=inner(velocity, velocity)/2,
                correction=float(source @ connection)/2,
                gauss_residual=np.asarray([inner(a, horizontal) for a in gauge]))


def physical_modes(n, kappa=1., alpha=1.):
    if n < 2 or kappa <= 0:
        raise ValueError('Require n >= 2 and kappa > 0.')
    l = np.asarray(su2_generators(n))
    x = kappa * l
    b = hermitian_basis(n)
    d = len(b)
    vectors = np.zeros((3*d, 3, n, n), complex)
    for i in range(3):
        vectors[i*d:(i+1)*d, i] = b
    coordinates = lambda a: np.asarray([inner(v, a) for v in vectors])
    gauge = np.column_stack([coordinates(1j * np.asarray([comm(t, y) for y in x]))
                             for t in b])
    transverse = null_space(gauge.T)
    hessian = np.column_stack([coordinates(hessian_action(x, a, alpha))
                               for a in vectors])
    physical = transverse.T @ hessian @ transverse
    radial = coordinates(l)
    radial /= np.linalg.norm(radial)
    nonradial = transverse @ null_space((radial @ transverse)[None, :])
    expected = []
    for ell in range(1, n):
        expected.extend([kappa*ell*(kappa*(ell-1)+2*alpha)] * (2*ell+3))
        expected.extend([kappa*(ell+1)*(kappa*(ell+2)-2*alpha)] * (2*ell-1))
    return dict(hessian=hessian, gauge=gauge, transverse=transverse,
                physical=physical, radial=radial, nonradial=nonradial,
                eigenvalues=np.linalg.eigvalsh(physical),
                expected=np.sort(expected), vectors=vectors, background=x)


def diagnostic(n, kappa, alpha=1.):
    m = physical_modes(n, kappa, alpha)
    h, q = m['hessian'], m['nonradial']
    return dict(n=n, kappa=kappa, alpha=alpha,
                physical_count=len(m['eigenvalues']),
                max_spectrum_error=float(np.max(abs(m['eigenvalues']-m['expected']))),
                radial_curvature=float(m['radial'] @ h @ m['radial']),
                minimum_nonradial_curvature=float(np.linalg.eigvalsh(q.T @ h @ q)[0]))


def thermal_force(kappa, temperature):
    """First two kappa derivatives of T*Phi(kappa/T), in scaled variables."""
    if kappa <= 0 or temperature < 0:
        raise ValueError('Require positive kappa and nonnegative temperature.')
    if temperature == 0:
        return 2/3, 0.
    def first(u):
        z = kappa*u/(2*temperature)
        return 2*u*u/np.tanh(z) if u else 0.
    def second(u):
        z = kappa*u/(2*temperature)
        if z > 350 or u == 0:
            return 0.
        return -u**3/(temperature*np.sinh(z)**2)
    return (quad(first, 0, 1, epsabs=1e-11)[0],
            quad(second, 0, 1, epsabs=1e-11)[0])


def thermal_spinodal(temperature):
    """Local minimum loss of the published leading-large-N free energy.

    This is an equilibrium diagnostic, not a finite-N phase transition or
    a real-time channel. All returned scales are tilded paper variables.
    """
    def equation(kappa):
        force, curvature = thermal_force(kappa, temperature)
        return kappa*kappa/2 - 2*force/kappa + curvature
    scale = max(1., temperature**.25)
    kappa = brentq(equation, .01*scale, 10*scale, xtol=1e-13)
    force, curvature = thermal_force(kappa, temperature)
    alpha = kappa + 2*force/kappa**2
    return dict(temperature=temperature, kappa=kappa, alpha=alpha,
                ratio=kappa/alpha,
                effective_curvature=1.5*kappa*kappa-alpha*kappa+curvature,
                bare_radial_curvature=2*kappa*(3*kappa-2*alpha),
                minimum_nonradial_curvature=2*kappa*alpha)


if __name__ == '__main__':
    print(json.dumps([diagnostic(n, k) for n in (2, 3, 4)
                      for k in (1., 2/3, .6)], indent=2))
