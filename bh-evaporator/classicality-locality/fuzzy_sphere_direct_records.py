"""Direct geometric records in the common harmonic matrix limit.

Restricted canonical receiver pairs, not full regional algebras or a native
finite-h error certificate. Geometry is the chosen fuzzy-sphere background.
"""
import json
import numpy as np
from scipy.linalg import null_space
from scipy.special import ndtr
from fuzzy_sphere_physical_modes import physical_modes
from fuzzy_sphere_receiver_admission import block_smearing


def symplectic(dimension):
    return np.block([[np.zeros((dimension, dimension)), np.eye(dimension)],
                     [-np.eye(dimension), np.zeros((dimension, dimension))]])


def model(n=6, source=None, receivers=None):
    if n < 6:
        raise ValueError('Require N>=6 for three disjoint rank-two blocks.')
    source = tuple(source or (n//2-1, n//2))
    receivers = tuple(tuple(g) for g in (receivers or ((0, 1), (n-2, n-1))))
    groups = (source,)+receivers
    if any(len(g) != 2 or len(set(g)) != 2 or min(g) < 0 or max(g) >= n for g in groups):
        raise ValueError('Require valid rank-two groups.')
    if any(set(a) & set(b) for i, a in enumerate(groups) for b in groups[:i]):
        raise ValueError('Require disjoint source and receivers.')
    native = physical_modes(n)
    values, rotation = np.linalg.eigh(native['physical'])
    omega = np.sqrt(values)
    basis = np.einsum('da,dijk->aijk', native['transverse'] @ rotation, native['vectors'])
    gradients = []
    for group in groups:
        direction = np.zeros_like(native['background'])
        direction[2] = block_smearing(native['background'][2], group)
        gradients.append(np.einsum('aijk,ikj->a', basis, direction).real)
    source_vector, receiver_vectors = gradients[0], np.asarray(gradients[1:])
    covariance = np.diag(np.concatenate((1/omega, omega)))/2
    norms = np.sum(receiver_vectors**2, axis=1)
    zero = np.zeros_like(receiver_vectors)
    receiver_map = np.block([[receiver_vectors, zero], [zero, receiver_vectors/norms[:, None]]])
    return dict(n=n, omega=omega, source=source, receivers=receivers,
                source_vector=source_vector, receiver_map=receiver_map,
                covariance=covariance, background=native['background'], basis=basis)


def complement_coherence_bound(covariance, displacement, receiver_map):
    """Exact ||Tr_complement |+><-|||_1 for common-covariance pure Gaussian branches."""
    p = len(displacement)//2
    complement = null_space((symplectic(p) @ receiver_map.T).T).T
    if not len(complement):
        return 1.
    cov = complement @ covariance @ complement.T
    mean = complement @ displacement
    return float(np.exp(-.5*mean @ np.linalg.solve(cov, mean)))


def receiver_report(m, displacement, indices, root_global_overlap):
    count = len(m['receivers'])
    rows = list(indices)+[count+i for i in indices]
    b = m['receiver_map'][rows]
    covariance = b @ m['covariance'] @ b.T
    mean = b @ displacement
    qmean, qcov = mean[:len(indices)], covariance[:len(indices), :len(indices)]
    snr2 = float(qmean @ np.linalg.solve(qcov, qmean))
    coherence = complement_coherence_bound(m['covariance'], displacement, b)
    c = root_global_overlap
    # Triangle inequality for the normalized even/odd global cat states.
    phase_distance_bound = min(1., (coherence+c)/(1-c*c))
    return dict(receivers=[list(m['receivers'][i]) for i in indices],
        means=mean.tolist(), covariance=covariance.tolist(),
        label_q_error=float(ndtr(-np.sqrt(max(0., snr2)))),
        receiver_squared_fidelity=float(np.exp(-mean @ np.linalg.solve(covariance, mean))),
        offdiagonal_trace_norm=coherence,
        cat_phase_guessing_advantage_upper_bound=float(phase_distance_bound/2),
        canonical_error=float(np.max(abs(b @ symplectic(len(m['omega'])) @ b.T-symplectic(len(indices))))))


def evaluate(m, time=1., log_inverse_source_fidelity=1.):
    budget = log_inverse_source_fidelity
    if budget <= 0:
        raise ValueError('Require a positive source distinguishability budget.')
    omega, u = m['omega'], m['source_vector']
    amplitude = np.sqrt(budget/(2*np.sum(omega*u*u)))
    displacement = amplitude*np.concatenate((np.cos(omega*time)*u, -omega*np.sin(omega*time)*u))
    source_fidelity = float(np.exp(-budget))
    actual_fidelity = float(np.exp(-displacement @ np.linalg.solve(m['covariance'], displacement)))
    singles = [receiver_report(m, displacement, (i,), np.sqrt(source_fidelity)) for i in range(len(m['receivers']))]
    joint = receiver_report(m, displacement, tuple(range(len(m['receivers']))), np.sqrt(source_fidelity))
    qcov = np.asarray(joint['covariance'])[:len(singles), :len(singles)]
    correlation = qcov/np.sqrt(np.outer(np.diag(qcov), np.diag(qcov)))
    return dict(n=m['n'], time=time, log_inverse_source_fidelity=budget,
        normalized_source_displacement=amplitude, leading_source_occupation=budget/4,
        source_squared_fidelity=source_fidelity, evolved_squared_fidelity=actual_fidelity,
        singles=singles, joint=joint, q_correlation=correlation.tolist(),
        interpretation='Exact common harmonic-unitary Gaussian branches; only leading native weak-strain limit. Cat phase may already be hidden initially; restricted receivers, no emergence claim.')


if __name__ == '__main__':
    m = model()
    print(json.dumps([evaluate(m, t, budget) for budget in (1., 32.) for t in (0., 1.)], indent=2))
