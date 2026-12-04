"""Local Dirac-quantized singlet chart near an irreducible fuzzy sphere.

No assertion of a global gauge fixing or tensor-product observer algebra.
Coordinates are trace-orthonormal; q[0]=sqrt(sum tr L_i^2)*kappa.
"""

from functools import lru_cache
import numpy as np
from scipy.linalg import orth

from fuzzy_sphere_physical_modes import comm, hermitian_basis, inner, physical_modes


@lru_cache(maxsize=8)
def chart(n):
    model = physical_modes(n)
    e = np.column_stack((model['radial'], model['nonradial']))
    w = orth(model['gauge'])
    matrices = np.einsum('dp,dijk->pijk', e, model['vectors'])
    generators = hermitian_basis(n)
    derivatives = []
    for x in matrices:
        gx = []
        for t in generators:
            a = 1j*np.asarray([comm(t, y) for y in x])
            gx.append([inner(v, a) for v in model['vectors']])
        derivatives.append(np.asarray(gx).T)
    derivatives = np.asarray(derivatives)
    return dict(n=n, e=e, w=w, matrices=matrices,
                gauge_derivatives=derivatives,
                c_derivatives=np.einsum('dg,pdh->pgh', w, derivatives),
                b_derivatives=np.einsum('dq,pdg->pqg', e, derivatives),
                radial_norm=np.sqrt(n*(n*n-1)/4))


def geometry(c, q):
    q = np.asarray(q)
    dc, db = c['c_derivatives'], c['b_derivatives']
    fp = np.einsum('p,pgh->gh', q, dc)
    b = np.einsum('p,pag->ag', q, db)
    sign, log_mu = np.linalg.slogdet(fp)
    if sign == 0 or np.linalg.cond(fp) > 1e12:
        raise ValueError('Point outside a numerically regular gauge chart.')
    fp_inverse = np.linalg.inv(fp)
    gram_inverse = fp_inverse @ fp_inverse.T
    inverse_metric = np.eye(len(q))+b @ gram_inverse @ b.T
    log_gradient = np.asarray([np.trace(fp_inverse @ d) for d in dc])
    log_hessian = -np.asarray([[np.trace(fp_inverse @ a @ fp_inverse @ d)
                                for d in dc] for a in dc])
    divergence = np.zeros(len(q))
    for j in range(len(q)):
        dgram = dc[j].T @ fp + fp.T @ dc[j]
        derivative = (db[j] @ gram_inverse @ b.T+b @ gram_inverse @ db[j].T
                      -b @ gram_inverse @ dgram @ gram_inverse @ b.T)
        divergence += derivative[j]
    drift = divergence+inverse_metric @ log_gradient
    scalar = (np.sum(inverse_metric*log_hessian)+divergence @ log_gradient)/(4*c['n'])
    scalar += log_gradient @ inverse_metric @ log_gradient/(8*c['n'])
    return dict(fp=fp, b=b, log_mu=float(log_mu), sign=sign,
                inverse_metric=inverse_metric, metric=np.linalg.inv(inverse_metric),
                log_gradient=log_gradient, drift=drift,
                flat_measure_scalar=float(scalar))


def laplacian(c, q, gradient, hessian):
    g = geometry(c, q)
    return float(np.sum(g['inverse_metric']*hessian)+g['drift'] @ gradient)


def sphere_point(c, kappa):
    q = np.zeros(len(c['matrices']))
    q[0] = c['radial_norm']*kappa
    return q


def matrices(c, q):
    return np.einsum('p,pijk->ijk', q, c['matrices'])
