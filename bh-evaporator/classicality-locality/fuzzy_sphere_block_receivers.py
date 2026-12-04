"""Intrinsic rank-two block Gram coordinates and their limiting canonical algebra.

Block traces, inter-block links and finite-h algebra admission are not included.
"""
import json
import numpy as np
from scipy.special import ndtr
from fuzzy_sphere_direct_records import model, symplectic, complement_coherence_bound

PAIRS = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))


def block_gram(x, indices, include_traces=False):
    values, rotation = np.linalg.eigh(x[2])
    if np.min(np.diff(values)) <= 1e-10:
        raise ValueError('Require a simple spectral axis.')
    selected = np.zeros(len(values))
    selected[list(indices)] = 1.
    p = (rotation*selected) @ rotation.conj().T
    means = np.asarray([np.trace(p @ a).real/len(indices) for a in x])
    blocks = np.asarray([p @ a @ p-mu*p for a, mu in zip(x, means)])
    differences = values[:, None]-values[None, :]
    frechet = (selected[:, None]-selected[None, :])/(differences+np.eye(len(values)))
    output, gradients = [], []
    for i, j in PAIRS:
        output.append(np.trace(blocks[i] @ blocks[j]).real/(2 if i == j else 1))
        gradient = np.zeros_like(x)
        contributions = [(i, blocks[i])] if i == j else [(i, blocks[j]), (j, blocks[i])]
        p_gradient = np.zeros_like(p)
        for k, b in contributions:
            gradient[k] += b
            p_gradient += x[k] @ b+b @ x[k]-means[k]*b
        gradient[2] += rotation @ (frechet*(rotation.conj().T @ p_gradient @ rotation)) @ rotation.conj().T
        gradients.append(gradient)
    if include_traces:
        for k in range(3):
            output.append(np.trace(p @ x[k]).real)
            gradient = np.zeros_like(x)
            gradient[k] = p-len(indices)/len(values)*np.eye(len(values))
            gradient[2] += rotation @ (frechet*(rotation.conj().T @ x[k] @ rotation)) @ rotation.conj().T
            gradients.append(gradient)
    return np.asarray(output), np.asarray(gradients)


def block_map(m, indices, include_traces=False):
    _, gradients = block_gram(m['background'], indices, include_traces)
    g = np.einsum('aijk,bikj->ab', gradients, m['basis']).real
    gram = g @ g.T
    if np.linalg.matrix_rank(gram, tol=1e-10) != len(g):
        raise ValueError('Block Gram coordinates are not regular here.')
    dual = np.linalg.solve(gram, g)
    zero = np.zeros_like(g)
    return np.block([[g, zero], [zero, dual]])


def momentum_completion(m, indices):
    """Conservative canonical superset including block momentum/frame contractions."""
    from scipy.linalg import orth
    from fuzzy_sphere_receiver_admission import spectral_projectors
    p = spectral_projectors(m['background'][2], (indices,))[0]
    blocks = [p @ a @ p-np.trace(p @ a).real/len(indices)*p for a in m['background']]
    frame = blocks+[p-len(indices)/m['n']*np.eye(m['n'])]
    momenta = []
    for i in range(3):
        for b in frame:
            gradient = np.zeros_like(m['background'])
            gradient[i] = b
            momenta.append(np.einsum('aijk,ikj->a', m['basis'], gradient).real)
    original = block_map(m, indices, True)
    qrows = original[:9, :len(m['omega'])]
    span = orth(np.vstack((qrows, momenta)).T).T
    zero = np.zeros_like(span)
    return np.block([[span, zero], [zero, span]])


def report(m, b, displacement, overlap):
    count = len(b)//2
    cov = b @ m['covariance'] @ b.T
    mean = b @ displacement
    snr2 = mean[:count] @ np.linalg.solve(cov[:count, :count], mean[:count])
    coherence = complement_coherence_bound(m['covariance'], displacement, b)
    return dict(modes=count, label_q_error=float(ndtr(-np.sqrt(max(0., snr2)))),
        cat_phase_guessing_advantage_upper_bound=float(min(.5, (coherence+overlap)/(2*(1-overlap**2)))),
        offdiagonal_trace_norm=coherence,
        canonical_error=float(np.max(abs(b @ symplectic(len(m['omega'])) @ b.T-symplectic(count)))),
        maximum_mean=float(np.max(abs(mean))))


def evaluate_blocks(m, time=1., budget=32., include_traces=False):
    omega, u = m['omega'], m['source_vector']
    amplitude = np.sqrt(budget/(2*np.sum(omega*u*u)))
    displacement = amplitude*np.concatenate((np.cos(omega*time)*u, -omega*np.sin(omega*time)*u))
    maps = [block_map(m, group, include_traces) for group in m['receivers']]
    modes = 9 if include_traces else 6
    j = symplectic(len(omega))
    cross = max(np.max(abs(a @ j @ b.T)) for i, a in enumerate(maps) for b in maps[:i]) if len(maps) > 1 else 0.
    joint = np.vstack([b[:modes] for b in maps]+[b[modes:] for b in maps])
    from scipy.linalg import orth
    qspan = orth(np.vstack([b[:modes, :len(omega)] for b in maps]).T).T
    zero = np.zeros_like(qspan)
    combined = np.block([[qspan, zero], [zero, qspan]])
    overlap = np.exp(-budget/2)
    return dict(n=m['n'], time=time, budget=budget, include_traces=include_traces,
        receivers=[report(m, b, displacement, overlap) for b in maps],
        cross_receiver_bracket=float(cross),
        joint=report(m, joint, displacement, overlap) if cross < 1e-10 else None,
        combined_access=report(m, combined, displacement, overlap),
        interpretation='Intrinsic Gram coordinates and optional block traces, with minimal cotangent lifts in the limiting algebra; noncommuting regions are not independent factors. No full regional or finite-h certificate.')


if __name__ == '__main__':
    m = model()
    print(json.dumps([evaluate_blocks(m, t, include_traces=traces) for traces in (False, True) for t in (0., 1., 1.75)], indent=2))
