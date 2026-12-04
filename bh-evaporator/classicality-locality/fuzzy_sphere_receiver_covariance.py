"""Leading Gaussian transport on native strained classical trajectories.

This transports a physical tangent vacuum with the canonical preparation map.
It is not a common-Hamiltonian quantum-source evolution or a decoherence proof.
"""

import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh
from scipy.special import ndtr

from fuzzy_sphere_physical_modes import (physical_modes, hermitian_basis,
    gradient, comm, inner)
from fuzzy_sphere_receiver_admission import block_smearing, shape_gradient


def batch_hessian(x, a, alpha):
    result = []
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3
        value = sum(comm(a[:, b], comm(x[b], x[i]))
                    +comm(x[b], comm(a[:, b], x[i]))
                    +comm(x[b], comm(x[b], a[:, i])) for b in range(3))
        value += 2j*alpha*(comm(a[:, j], x[k])+comm(x[j], a[:, k]))
        result.append(value)
    return np.stack(result, axis=1)


def plateau_jacobian(x, group, parameter):
    eigenvalues, u = np.linalg.eigh(x)
    n = len(eigenvalues)
    chosen = np.zeros(n)
    chosen[list(group)] = 1.
    rank = np.sum(chosen)
    shift = np.expm1(parameter)
    target = eigenvalues+shift*chosen*(eigenvalues-np.mean(eigenvalues[list(group)]))
    if np.any(np.diff(target) <= 0):
        raise ValueError('Preparation crosses a spectral-rank boundary.')
    delta = eigenvalues[:, None]-eigenvalues[None, :]
    if np.min(abs(delta+np.eye(n))) < 1e-12:
        raise ValueError('Plateau formula requires a simple spectrum.')
    divided = (target[:, None]-target[None, :])/(delta+np.eye(n))
    diagonal_map = np.eye(n)+shift*(np.diag(chosen)-np.outer(chosen, chosen)/rank)
    basis = hermitian_basis(n)
    columns = []
    for a in basis:
        rotated = u.conj().T @ a @ u
        image = divided*rotated
        np.fill_diagonal(image, diagonal_map @ np.diag(rotated))
        image = u @ image @ u.conj().T
        columns.append([np.trace(b @ image).real for b in basis])
    return np.asarray(columns).T


def coordinates(vectors, matrices):
    return np.einsum('aijk,bikj->ab', vectors, matrices).real


def prepare(n=6, kappa=1., epsilon=.03, strain=(2, 3)):
    m = physical_modes(n, kappa=kappa, alpha=kappa)
    values, rotation = np.linalg.eigh(m['physical'])
    e = m['transverse'] @ rotation
    p = e.shape[1]
    scales = np.sqrt(n*np.sqrt(values))
    q = np.column_stack((e/scales, np.zeros_like(e)))
    mom = np.column_stack((np.zeros_like(e), e*scales))
    d = plateau_jacobian(m['background'][2], strain, epsilon)
    offset = 2*(n*n-1)
    q[offset:] = d @ q[offset:]
    mom[offset:] = np.linalg.solve(d.T, mom[offset:])
    x = m['background'].copy()
    x[2] += np.expm1(epsilon)*block_smearing(x[2], strain)
    initial = np.zeros((2+4*p, 3, n, n), complex)
    initial[0] = x
    initial[2:2+2*p] = np.einsum('ab,aijk->bijk', q, m['vectors'])
    initial[2+2*p:] = np.einsum('ab,aijk->bijk', mom, m['vectors'])
    return dict(n=n, kappa=kappa, epsilon=epsilon, model=m, p=p, initial=initial)


def receiver_gradients(x, momentum, group):
    a = block_smearing(x[2], group)
    norm = np.trace(a @ a).real
    if norm < 1e-12:
        raise ValueError('Receiver canonical normalization is singular.')
    qgrad = shape_gradient(x, group)
    pgrad_x, pgrad_mom = np.zeros_like(x), np.zeros_like(x)
    pgrad_mom[0] = a/norm
    numerator = np.trace(a @ momentum[0]).real
    auxiliary = x.copy()
    auxiliary[0] = momentum[0]
    pgrad_x[2] = shape_gradient(auxiliary, group)[2]/norm
    auxiliary[0] = 2*a
    pgrad_x[2] -= numerator*shape_gradient(auxiliary, group)[2]/norm**2
    means = [np.trace(a @ x[0]).real, numerator/norm]
    return qgrad, pgrad_x, pgrad_mom, np.asarray(means)


def diagnostics(m, state, receiver=(4, 5)):
    n, p = m['n'], m['p']
    x, momentum = state[:2]
    q, mom = state[2:2+2*p], state[2+2*p:]
    qcoords, pcoords = [coordinates(m['model']['vectors'], z) for z in (q, mom)]
    j = np.block([[np.zeros((p, p)), np.eye(p)], [-np.eye(p), np.zeros((p, p))]])
    symplectic = qcoords.T @ pcoords-pcoords.T @ qcoords
    gauss = sum(comm(q[:, i], momentum[i])+comm(x[i], mom[:, i]) for i in range(3))
    gq, gpx, gpp, means = receiver_gradients(x, momentum, receiver)
    readout = np.asarray([np.einsum('ijk,bikj->b', gq, q).real,
        (np.einsum('ijk,bikj->b', gpx, q)+np.einsum('ijk,bikj->b', gpp, mom)).real])
    covariance = readout @ readout.T/2
    canonical = readout @ j @ readout.T
    return dict(covariance=covariance.tolist(), means=means.tolist(),
        symplectic_error=float(np.max(abs(symplectic-j))),
        tangent_gauss_error=float(np.max(np.linalg.norm(gauss, axis=(1, 2)))),
        background_gauss_error=float(np.linalg.norm(sum(comm(x[i], momentum[i]) for i in range(3)))),
        receiver_bracket=float(canonical[0, 1]), symplectic_eigenvalue=float(np.sqrt(np.linalg.det(covariance))),
        minimum_axis_gap=float(np.min(np.diff(np.linalg.eigvalsh(x[2])))))


def gaussian_chart(m, state):
    """Common local canonical chart for overlap diagnostics, not global quantization."""
    x, momentum = state[:2]
    p, model = m['p'], m['model']
    vectors, e, w = model['vectors'], model['transverse'], model['gauge']
    q, mom = state[2:2+2*p], state[2+2*p:]
    qcoords, pcoords = [coordinates(vectors, z) for z in (q, mom)]
    centers = coordinates(vectors, np.asarray([x, momentum]))
    slice_error = np.linalg.norm(w.T @ centers[:, 0])
    if slice_error > 1e-7:
        raise ValueError('Background must first be brought into the common local gauge slice.')
    basis = hermitian_basis(m['n'])
    gx, gp = [coordinates(vectors, np.asarray([1j*np.asarray([comm(t, a) for a in y])
                                             for t in basis])) for y in (x, momentum)]
    connection = np.linalg.solve(w.T @ gx, w.T @ qcoords)
    reduced = np.vstack((e.T @ (qcoords-gx @ connection), e.T @ (pcoords-gp @ connection)))
    j = np.block([[np.zeros((p, p)), np.eye(p)], [-np.eye(p), np.zeros((p, p))]])
    return dict(mean=np.concatenate((e.T @ centers[:, 0], e.T @ centers[:, 1])),
                covariance=reduced @ reduced.T/2, slice_error=float(slice_error),
                canonical_error=float(np.max(abs(reduced @ j @ reduced.T-j))))


def pure_gaussian_fidelity(a, b):
    covariance = a['covariance']+b['covariance']
    delta = a['mean']-b['mean']
    sign, logdet = np.linalg.slogdet(covariance)
    if sign <= 0:
        raise ValueError('Gaussian covariance sum must be positive.')
    return float(np.exp(-.5*(logdet+delta @ np.linalg.solve(covariance, delta))))


def evolve(m, scaled_times=(0., .2, .6, 1., 2.6), receiver=(4, 5), rtol=2e-8, include_gaussians=False):
    n, p = m['n'], m['p']
    shape = m['initial'].shape
    def rhs(t, y):
        state = y.reshape(shape)
        x, momentum = state[:2]
        q, mom = state[2:2+2*p], state[2+2*p:]
        result = np.empty_like(state)
        result[0] = momentum/n
        result[1] = -n*gradient(x, m['kappa'])
        result[2:2+2*p] = mom/n
        result[2+2*p:] = -n*batch_hessian(x, q, m['kappa'])
        return result.reshape(-1)
    times = np.asarray(scaled_times)/m['kappa']
    if max(times) == 0:
        states = [m['initial']]
    else:
        sol = solve_ivp(rhs, (0., max(times)), m['initial'].reshape(-1), t_eval=times,
                        rtol=rtol, atol=rtol*.01, method='DOP853')
        if not sol.success:
            raise RuntimeError(sol.message)
        states = sol.y.T.reshape((-1,)+shape)
    result = dict(n=n, kappa=m['kappa'], epsilon=m['epsilon'],
                samples=[dict(scaled_time=float(t), **diagnostics(m, s, receiver))
                         for t, s in zip(scaled_times, states)],
                interpretation='Leading conditional tangent Gaussian; no common quantum-source evolution or record claim.')
    if include_gaussians:
        result['gaussians'] = [gaussian_chart(m, s) for s in states]
    return result


def variance_error(variance0, variance1):
    small, large = sorted((float(variance0), float(variance1)))
    if small <= 0:
        raise ValueError('Require positive variances.')
    if large/small-1 < 1e-12:
        return .5
    boundary2 = np.log(large/small)/(1/small-1/large)
    return float(.5-ndtr(np.sqrt(boundary2/small))+ndtr(np.sqrt(boundary2/large)))


def smooth_window_error(variance0, variance1):
    """Best Gaussian-window binary effect exp(-q^2/(2 width^2))."""
    small, large = sorted((float(variance0), float(variance1)))
    if small <= 0:
        raise ValueError('Require positive variances.')
    if large/small-1 < 1e-12:
        return .5
    root = np.cbrt(large/small)
    width2 = small*root**2/(root+1)
    probabilities = np.sqrt(width2/(width2+np.asarray([small, large])))
    return float(.5-abs(probabilities[0]-probabilities[1])/2)


def compare(first, second):
    if len(first['samples']) != len(second['samples']):
        raise ValueError('Require matching time samples.')
    out = []
    for a, b in zip(first['samples'], second['samples']):
        if a['scaled_time'] != b['scaled_time'] or np.max(abs(np.asarray(a['means']))) > 1e-8 or np.max(abs(np.asarray(b['means']))) > 1e-8:
            raise ValueError('Variance-only comparison requires matching times and zero means.')
        v0, v1 = np.asarray(a['covariance']), np.asarray(b['covariance'])
        ratios = eigvalsh(v1, v0)
        out.append(dict(scaled_time=a['scaled_time'], q_error=variance_error(v0[0, 0], v1[0, 0]),
            best_quadrature_error=min(variance_error(1., r) for r in ratios),
            best_smooth_window_error=min(smooth_window_error(1., r) for r in ratios),
            generalized_variance_ratios=ratios.tolist()))
    if 'gaussians' in first and 'gaussians' in second:
        for item, a, b in zip(out, first['gaussians'], second['gaussians']):
            item['approximate_global_fidelity'] = pure_gaussian_fidelity(a, b)
            item['chart_canonical_error'] = max(a['canonical_error'], b['canonical_error'])
    return out


if __name__ == '__main__':
    a, b = [evolve(prepare(epsilon=s*.03)) for s in (-1, 1)]
    print(json.dumps(dict(first=a, second=b, comparison=compare(a, b)), indent=2))
