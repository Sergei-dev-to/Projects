"""Checks of factorized coherence kernels and normalized metric claims.

Audits the stated assumptions of Patrascu, EPJC86,466 (2026), Eqs27,34,47,
and Theorem2. This is not a claim about all coherence-dependent geometries.
"""
import json
import numpy as np
from scipy.integrate import quad


def coherence_sum(size, phase_slope=0., kernel_decay=0.):
    u = np.arange(1, size+1)/size
    amplitudes = np.exp(-u*u/2)
    amplitudes /= np.linalg.norm(amplitudes)
    state = amplitudes*np.exp(1j*phase_slope*u)
    kernel = np.exp(-kernel_decay*(u[:, None]-u[None, :])**2)
    value = float(np.vdot(state, kernel @ state).real)
    baseline = np.sum(amplitudes)**2
    weights = amplitudes/amplitudes.sum()
    return dict(size=size, phase_slope=phase_slope, kernel_decay=kernel_decay, unrescaled_sum=float(value),
        leading_coherent_sum=float(baseline), ratio_after_leading_rescaling=float(value/baseline),
        scaled_deviation=float(size*size*(1-value/baseline)),
        scaled_index_variance=float(weights @ (u-weights @ u)**2))


def continuum_ratio(phase_slope=1., kernel_decay=0.):
    real = quad(lambda u: np.exp(-u*u/2)*np.cos(phase_slope*u), 0., 1.)[0]
    imaginary = quad(lambda u: np.exp(-u*u/2)*np.sin(phase_slope*u), 0., 1.)[0]
    baseline = quad(lambda u: np.exp(-u*u/2), 0., 1.)[0]
    if kernel_decay == 0:
        return (real*real+imaginary*imaginary)/baseline**2
    integral = quad(lambda u: quad(lambda v: np.exp(-(u*u+v*v)/2-kernel_decay*(u-v)**2)
                                  *np.cos(phase_slope*(u-v)), 0., 1.)[0], 0., 1.)[0]
    return integral/baseline**2


def explicit_metric_counterexample(size=2):
    u = np.arange(1, size+1)/size
    state = np.exp(-u*u/2)
    state /= np.linalg.norm(state)
    # Phi(x)=exp(x)*sqrt(G), a Hermitian realization of a positive Gaussian kernel.
    kernel = np.exp(-(u[:, None]-u[None, :])**2)
    values, vectors = np.linalg.eigh(kernel)
    phi0 = (vectors*np.sqrt(values)) @ vectors.T
    product0 = phi0 @ phi0
    coherent = float(state @ product0 @ state)
    diagonal = float(np.dot(state*state, np.diag(product0)))
    # At x=y=0 the mixed derivative equals the correlation itself.
    return dict(size=size, coherent_correlation=coherent, diagonal_correlation=diagonal,
        off_diagonal_mixed_derivative=coherent-diagonal,
        coherent_metric=-coherent/coherent, diagonal_metric=-diagonal/diagonal,
        operator_product_error=float(np.linalg.norm(product0-kernel)),
        interpretation='Explicit Hermitian operator family, h(z)=exp(-z**2) and constant phases. '
        'Nonzero off-diagonal mixed derivative does not imply different normalized metrics. '
        'One-dimensional algebraic counterexample, not a constructed AdS spacetime.')


def normalized_metric_change(diagonal_value, off_value, diagonal_mixed, off_mixed):
    """Exact local change for g[C]=-mixed(C)/Cdiag, C=D+O."""
    if diagonal_value == 0 or diagonal_value+off_value == 0:
        raise ValueError('Both coincident normalization factors must be nonzero.')
    return (off_value*np.asarray(diagonal_mixed)-diagonal_value*np.asarray(off_mixed))/(
        diagonal_value*(diagonal_value+off_value))


def hermitian_kernel_metrics(rho, phi, derivatives):
    """Raw signed Gram and normalized-feature metric at one regular point.

    Assumes a fixed positive state and a differentiable Hermitian operator
    family. The second metric is distinguishability geometry, not spacetime.
    """
    rho = np.asarray(rho, dtype=complex)
    phi = np.asarray(phi, dtype=complex)
    derivatives = np.asarray(derivatives, dtype=complex)
    matrices = [rho, phi, *derivatives]
    if any(a.shape != rho.shape or not np.allclose(a, a.conj().T) for a in matrices):
        raise ValueError('State, field and derivatives must be square Hermitian matrices.')
    if np.linalg.eigvalsh(rho).min() < -1e-12 or not np.isclose(np.trace(rho), 1.):
        raise ValueError('State must be positive and normalized.')
    norm = float(np.trace(rho @ phi @ phi).real)
    if norm <= 0:
        raise ValueError('Coincident correlation must be strictly positive.')
    gram = np.array([[np.trace(rho @ a @ b).real for b in derivatives] for a in derivatives])
    overlap = np.array([np.trace(rho @ phi @ a).real for a in derivatives])
    return dict(raw_metric=-gram/norm,
                normalized_feature_metric=gram/norm-np.outer(overlap, overlap)/norm**2)


def local_factorization_bound(rho, anchor, derivatives, scalar_slopes):
    """Bound normalized-feature geometry from first-derivative product errors.

    Closed finite space, invertible Hermitian anchor A. Residuals are
    R_mu=(d_mu Phi - slope_mu*A)A, not errors in a sampled kernel value.
    """
    metrics = hermitian_kernel_metrics(rho, anchor, derivatives)
    anchor = np.asarray(anchor, dtype=complex)
    slopes = np.asarray(scalar_slopes, dtype=float)
    if slopes.shape != (len(derivatives),):
        raise ValueError('One real scalar slope is required per derivative.')
    gap = np.linalg.svd(anchor, compute_uv=False).min()
    if gap == 0:
        raise ValueError('Use the common invariant support or an invertible anchor.')
    residuals = [(d-s*anchor) @ anchor for d, s in zip(derivatives, slopes)]
    norm = float(np.trace(np.asarray(rho) @ anchor @ anchor).real)
    error_square = sum(np.linalg.norm(r, ord=2)**2 for r in residuals)
    return dict(largest_feature_eigenvalue=float(np.linalg.eigvalsh(
        metrics['normalized_feature_metric']).max()),
        upper_bound=float(error_square/(gap*gap*norm)),
        squared_product_derivative_error=float(error_square), anchor_gap=float(gap))


if __name__ == '__main__':
    print(json.dumps(dict(metric=explicit_metric_counterexample(),
        phase_scaling=[coherence_sum(m, 1.) for m in (32, 64, 128, 256)],
        limiting_phase_ratio=continuum_ratio(),
        gaussian_kernel=coherence_sum(256, 0., 1.), gaussian_limit=continuum_ratio(0., 1.)), indent=2))
