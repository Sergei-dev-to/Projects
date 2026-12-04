"""Local initial-state diagnostic, not an evolution error bound.

Gaussian samples outside a certified regular core are counted and excluded.
No claim that an uncut Gaussian defines a global singlet chart wavefunction.
"""

import argparse
import json
import numpy as np

from fuzzy_sphere_isolated_branch import boundaries
from fuzzy_sphere_physical_modes import hessian_action, inner, potential
from fuzzy_sphere_quantum_chart import chart, geometry, matrices, sphere_point


def preparation(n=3, alpha_scaled=3., separation=.06, branch=-1):
    c = chart(n)
    alpha = alpha_scaled*n**(-1/3)
    center = boundaries(alpha_scaled)['ground_kappa']*n**(-1/3)
    mass = n*n*(n*n-1)/4
    width = 1/np.sqrt(2*mass*np.sqrt(2*center*(3*center-2*alpha)))
    l = matrices(c, sphere_point(c, 1.))
    basis = c['matrices'][1:]
    def hessian(a):
        return np.asarray([[inner(v, hessian_action(l, w, a))
                            for w in basis] for v in basis])
    ka = hessian(0.)
    kb = hessian(1.)-ka
    kref = center**2*ka+alpha*center*kb
    values, vectors = np.linalg.eigh(kref)
    if np.min(values) <= 0:
        raise ValueError('Unstable reference vacuum.')
    omega = (vectors*np.sqrt(values)) @ vectors.T
    precision = np.zeros((len(basis)+1, len(basis)+1))
    precision[0, 0] = 1/(2*(c['radial_norm']*width)**2)
    precision[1:, 1:] = n*omega
    mean = sphere_point(c, center*(1+branch*separation))
    fp_mean = geometry(c, mean)['fp']
    return dict(chart=c, n=n, alpha=alpha, center=center, width=width,
                mean=mean, precision=precision, ka=ka, kb=kb,
                fp_mean=fp_mean, alpha_scaled=alpha_scaled)


def residual_at(p, q):
    c, n = p['chart'], p['n']
    g = geometry(c, q)
    grad = -p['precision'] @ (q-p['mean'])
    hess = np.outer(grad, grad)-p['precision']
    div = g['drift']-g['inverse_metric'] @ g['log_gradient']
    kinetic = -(np.sum((g['inverse_metric']-np.eye(len(q)))*hess)
                +div @ grad)/(2*n)
    kappa = q[0]/c['radial_norm']
    k = kappa*kappa*p['ka']+p['alpha']*kappa*p['kb']
    background = matrices(c, sphere_point(c, kappa))
    remainder = n*(potential(matrices(c, q), p['alpha'])
                   -potential(background, p['alpha'])-.5*q[1:] @ k @ q[1:])
    return np.asarray([kinetic, g['flat_measure_scalar'], remainder])


def cubic_tensor(p, kappa):
    """Third derivative of V in nonradial coordinates, with common N omitted."""
    c = p['chart']
    background = matrices(c, sphere_point(c, kappa))
    basis = c['matrices'][1:]
    tensor = np.empty((len(basis),)*3)
    # The Hessian is quadratic in X, so the central difference is exact.
    for j, v in enumerate(basis):
        for k, w in enumerate(basis):
            derivative = (hessian_action(background+v, w, p['alpha'])
                          -hessian_action(background-v, w, p['alpha']))/2
            tensor[:, j, k] = [inner(u, derivative) for u in basis]
    return tensor


def cubic_gaussian_variance(tensor, covariance):
    """E[(T_ijk A_i A_j A_k / 6)^2] by the 15 Wick pairings."""
    cross = np.einsum('ijk,abc,ia,jb,kc->', tensor, tensor,
                      covariance, covariance, covariance, optimize=True)
    trace = np.einsum('ijk,ij->k', tensor, covariance)
    return float(cross/6+trace @ covariance @ trace/4)


def cubic_leakage(p):
    """Exact polynomial Gaussian norm, not the complete native-H leakage."""
    covariance = np.linalg.inv(2*p['precision'])
    kappa = p['mean'][0]/p['chart']['radial_norm']
    tensor = cubic_tensor(p, kappa)
    slope = cubic_tensor(p, kappa+1)-tensor
    variance = cubic_gaussian_variance(tensor, covariance[1:, 1:])
    variance += (covariance[0, 0]/p['chart']['radial_norm']**2
                 *cubic_gaussian_variance(slope, covariance[1:, 1:]))
    return dict(cubic_action_norm=p['n']*np.sqrt(variance),
                potential_only_leakage_t2_coefficient=p['n']**2*variance,
                interpretation='Exact uncut flat-Gaussian polynomial norm; native kinetic terms and chart cutoff not included.')


def sample(p, count=256, seed=7103, core=.5):
    if count < 2 or not 0 < core < 1:
        raise ValueError('Require count >= 2 and core in (0,1).')
    rng = np.random.default_rng(seed)
    covariance = np.linalg.inv(2*p['precision'])
    points = rng.multivariate_normal(p['mean'], covariance, count)
    values, distances = [], []
    for q in points:
        df = np.einsum('p,pgh->gh', q-p['mean'], p['chart']['c_derivatives'])
        distance = np.linalg.norm(np.linalg.solve(p['fp_mean'], df), 2)
        distances.append(distance)
        if distance < core:
            values.append(residual_at(p, q))
    if len(values) < 2:
        raise ValueError('Insufficient samples inside regular core.')
    values = np.asarray(values)
    values = np.column_stack((values, np.sum(values, axis=1)))
    summaries = {}
    for i, name in enumerate(('metric', 'measure', 'nonlinear_potential', 'total')):
        v = values[:, i]
        summaries[name] = dict(mean=float(np.mean(v)),
            mean_standard_error=float(np.std(v, ddof=1)/np.sqrt(len(v))),
            rms=float(np.sqrt(np.mean(v*v))),
            centered_rms=float(np.std(v)))
    return dict(n=p['n'], alpha_scaled=p['alpha_scaled'], seed=seed, samples=count,
                core=core, accepted=len(values), excluded=count-len(values),
                max_sample_chart_distance=float(max(distances)),
                conditional_local_diagnostics=summaries,
                interpretation='Initial core-conditional diagnostic only; no norm or time-error bound.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=3)
    parser.add_argument('--alpha', type=float, default=3.)
    parser.add_argument('--samples', type=int, default=256)
    args = parser.parse_args()
    print(json.dumps(sample(preparation(args.n, args.alpha), args.samples), indent=2))
