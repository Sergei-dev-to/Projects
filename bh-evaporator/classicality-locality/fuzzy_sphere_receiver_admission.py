"""Kinematic admission checks for projected matrix receivers.

Includes leading classical shape response, not record production or emergent
locality. Initial regional readout is a linearized Gaussian diagnostic.
"""

import json
import numpy as np
from scipy.special import ndtr

from fuzzy_sphere_isolated_branch import boundaries
from fuzzy_sphere_physical_modes import hermitian_basis, physical_modes, inner


def spectral_projectors(x, groups):
    """Project onto specified ordered-eigenvalue indices; boundaries need gaps."""
    _, vectors = np.linalg.eigh(x)
    projectors = []
    for indices in groups:
        v = vectors[:, list(indices)]
        projectors.append(v @ v.conj().T)
    return np.asarray(projectors)


def projected_brackets(projectors, restore_trace=False, normalize=True):
    """[Tr(P X^I),Tr(Q Pi_I)]/i for I different from the projector axis."""
    n = projectors.shape[-1]
    basis = hermitian_basis(n)
    coefficients = np.asarray([[np.trace(p @ t).real for t in basis]
                               for p in projectors])
    ranks = np.asarray([np.trace(p).real for p in projectors])
    if np.any(ranks <= 0):
        raise ValueError('Require nonempty projectors.')
    if restore_trace:
        coefficients = np.column_stack((coefficients, ranks/np.sqrt(n)))
    if normalize:
        coefficients /= np.sqrt(ranks[:, None])
    return coefficients @ coefficients.T


def block_smearing(x, indices):
    p = spectral_projectors(x, (indices,))[0]
    return p @ x @ p-np.trace(p @ x).real/len(indices)*p


def shape_gradient(x, indices):
    """Exact first derivative of Tr[A(X3) X1] at a simple X3 spectrum."""
    eigenvalues, u = np.linalg.eigh(x[2])
    n = len(eigenvalues)
    differences = eigenvalues[:, None]-eigenvalues[None, :]
    if np.min(abs(differences+np.eye(n))) < 1e-12:
        raise ValueError('Require a simple spectral-axis matrix.')
    a = np.zeros(n)
    a[list(indices)] = eigenvalues[list(indices)]-np.mean(eigenvalues[list(indices)])
    divided = (a[:, None]-a[None, :])/(differences+np.eye(n))
    b = u.conj().T @ x[0] @ u
    axis_gradient = divided*b
    diagonal = np.zeros(n, complex)
    diagonal[list(indices)] = np.diag(b)[list(indices)]-np.mean(np.diag(b)[list(indices)])
    np.fill_diagonal(axis_gradient, diagonal)
    result = np.zeros_like(x)
    result[0] = (u*a) @ u.conj().T
    result[2] = u @ axis_gradient @ u.conj().T
    return result


def shape_hessian(x, u, v, indices):
    """Mixed second derivative of the spectral shape observable at simple spectrum."""
    eigenvalues, rotation = np.linalg.eigh(x[2])
    n = len(eigenvalues)
    if np.min(np.diff(eigenvalues)) < 1e-12:
        raise ValueError('Require a simple spectral-axis matrix.')
    selected = np.zeros(n)
    selected[list(indices)] = 1.
    mean = np.mean(eigenvalues[list(indices)])
    def derivatives(values, slopes, a, b):
        first = np.empty((n, n))
        second = np.empty((n, n, n))
        for i in range(n):
            for j in range(n):
                first[i, j] = (slopes[i] if i == j else
                    (values[i]-values[j])/(eigenvalues[i]-eigenvalues[j]))
                for k in range(n):
                    nodes = (i, k, j)
                    distinct = set(nodes)
                    if len(distinct) == 1:
                        second[i, k, j] = 0.
                    elif len(distinct) == 2:
                        repeated = next(r for r in distinct if nodes.count(r) == 2)
                        other = next(r for r in distinct if r != repeated)
                        delta = eigenvalues[other]-eigenvalues[repeated]
                        second[i, k, j] = (values[other]-values[repeated]-slopes[repeated]*delta)/delta**2
                    else:
                        second[i, k, j] = sum(values[r]/np.prod([eigenvalues[r]-eigenvalues[s]
                            for s in nodes if s != r]) for r in nodes)
        mixed = np.einsum('ikj,ik,kj->ij', second, a, b)+np.einsum('ikj,ik,kj->ij', second, b, a)
        return first*a, first*b, mixed
    a, b = [rotation.conj().T @ y[2] @ rotation for y in (u, v)]
    pu, pv, puv = derivatives(selected, np.zeros(n), a, b)
    bu, bv, buv = derivatives(selected*eigenvalues, selected, a, b)
    mu, mv, muv = [np.trace(y)/len(indices) for y in (bu, bv, buv)]
    p = np.diag(selected)
    au, av = bu-mean*pu-mu*p, bv-mean*pv-mv*p
    auv = buv-mean*puv-mu*pv-mv*pu-muv*p
    x0, u0, v0 = [rotation.conj().T @ y[0] @ rotation for y in (x, u, v)]
    return float(np.trace(auv @ x0+au @ v0+av @ u0).real)


def shape_response(n=6, source=(0, 1), receiver=(4, 5), kappa=1., times=(0., .1, .3),
                   derivative_step=None):
    """Classical-sphere quadratic impulse response, not a quantum record channel."""
    m = physical_modes(n, kappa=kappa, alpha=kappa)
    x = m['background']
    def observable(y):
        return float(np.trace(block_smearing(y[2], receiver) @ y[0]).real)
    if derivative_step is None:
        derivative = shape_gradient(x, receiver)
        gradient = np.asarray([inner(v, derivative) for v in m['vectors']])
    else:
        gradient = np.asarray([(observable(x+derivative_step*v)-observable(x-derivative_step*v))
                               /(2*derivative_step) for v in m['vectors']])
    displacement = np.zeros_like(x)
    displacement[0] = block_smearing(x[2], source)
    source_vector = np.asarray([inner(v, displacement) for v in m['vectors']])
    obs = m['transverse'].T @ gradient
    src = m['transverse'].T @ source_vector
    values, vectors = np.linalg.eigh(m['physical'])
    weights = (obs @ vectors)*(src @ vectors)
    response = [float(weights @ np.cos(np.sqrt(np.maximum(0., values))*t)) for t in times]
    moments = [float(weights @ values**j) for j in range(5)]
    return dict(n=n, source=list(source), receiver=list(receiver), kappa=kappa,
                times=list(times), response=response, moments=moments,
                equal_time_bracket=float(gradient @ source_vector),
                gradient_gauge_residual=float(np.linalg.norm(m['gauge'].T @ gradient)),
                interpretation='Leading physical quadratic response of shape operators; not record production.')


def initial_cap_readout(n=3, alpha_scaled=3., separation=.06,
                       source_separation_widths=None):
    alpha = alpha_scaled*n**(-1/3)
    center = boundaries(alpha_scaled)['ground_kappa']*n**(-1/3)
    m = physical_modes(n, center, alpha)
    radial_norm = np.sqrt(n*(n*n-1)/4)
    mass = n*radial_norm**2
    width = 1/np.sqrt(2*mass*np.sqrt(2*center*(3*center-2*alpha)))
    if source_separation_widths is not None:
        separation = source_separation_widths*width/center
    if separation < 0:
        raise ValueError('Require nonnegative separation.')
    k = m['nonradial'].T @ m['hessian'] @ m['nonradial']
    values, vectors = np.linalg.eigh(k)
    covariance = (vectors/(2*n*np.sqrt(values))) @ vectors.T
    count = n//2
    groups = [range(count), range(n-count, n)]
    projectors = spectral_projectors(m['background'][2], groups)
    results = []
    for p in projectors:
        # For Tr[P(X3) X3], projector-derivative terms vanish at a gapped diagonal point.
        probe = np.zeros_like(m['background'])
        probe[2] = p
        gradient = np.asarray([inner(v, probe) for v in m['vectors']])
        nonradial = gradient @ m['nonradial']
        slope = float(gradient @ m['radial']*radial_norm)
        source_variance = slope*slope*width*width
        bath_variance = float(nonradial @ covariance @ nonradial)
        variance = source_variance+bath_variance
        half_difference = abs(slope*center*separation)
        results.append(dict(rank=count, radius_slope=slope,
            source_variance=source_variance, bath_variance=bath_variance,
            source_variance_fraction=source_variance/variance,
            gaussian_readout_error=float(ndtr(-half_difference/np.sqrt(variance)))))
    d = center*separation/width
    return dict(n=n, alpha_scaled=alpha_scaled, scaled_time=0., caps=results,
                relative_separation=separation, source_separation_widths=d,
                source_input_error=float((1-np.sqrt(-np.expm1(-d*d)))/2),
                interpretation='Linearized initial spectral-cap readout, not acquired bath records.')


if __name__ == '__main__':
    print(json.dumps([initial_cap_readout(n) for n in (2, 3, 4, 6)], indent=2))
