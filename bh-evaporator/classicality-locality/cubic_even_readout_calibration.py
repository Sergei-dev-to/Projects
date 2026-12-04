"""Common-unitary calibration of conditional Gaussian even-readout errors.

Two anharmonic oscillators, not a matrix-gravity or classicality model.
"""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh
from scipy.special import gammaln, roots_hermite


def operators(cutoff):
    a = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
    q = (a+a.T)/np.sqrt(2)
    eye = np.eye(cutoff)
    return np.kron(q, eye), np.kron(eye, q)


def coherent(cutoff, position):
    alpha = position/np.sqrt(2)
    indices = np.arange(cutoff)
    state = np.exp(-alpha**2/2-gammaln(indices+1)/2)*alpha**indices
    return state/np.linalg.norm(state)


def gaussian(parameter, sign, time=1., displacement=.7, beta=.3, width2=.25):
    """Classical centers and the full two-mode tangent vacuum covariance."""
    lam = parameter
    initial = np.concatenate(([sign*displacement, 0., 0., 0.], np.eye(4).ravel()))
    def rhs(t, state):
        q, p = state[:2], state[2:4]
        x, y = q
        radius2 = q @ q
        grad = q+lam*np.asarray([y*y, 2*x*y])+2*lam**2*radius2*q
        hess = np.eye(2)+lam*np.asarray([[0., 2*y], [2*y, 2*x]])
        hess += 2*lam**2*(radius2*np.eye(2)+2*np.outer(q, q))
        generator = np.block([[np.zeros((2, 2)), np.eye(2)], [-hess, np.zeros((2, 2))]])
        return np.concatenate((p, -grad, (generator @ state[4:].reshape(4, 4)).ravel()))
    solution = solve_ivp(rhs, (0., time), initial, rtol=1e-11, atol=1e-13, method='DOP853')
    if not solution.success:
        raise RuntimeError(solution.message)
    final = solution.y[:, -1]
    tangent = final[4:].reshape(4, 4)
    variance = np.sum(tangent[1]**2)/2
    return dict(probability=float(np.sqrt(width2/(width2+variance))), variance=float(variance))


def readout_probabilities(states, cutoff, parameter, beta, width2, order=80):
    # Project the continuum effect, not a function of a truncated position matrix.
    nodes, weights = roots_hermite(order)
    polynomials = np.ones((order, cutoff))
    polynomials[:, 1] = np.sqrt(2)*nodes
    for n in range(1, cutoff-1):
        polynomials[:, n+1] = (np.sqrt(2/(n+1))*nodes*polynomials[:, n]
                               -np.sqrt(n/(n+1))*polynomials[:, n-1])
    transform = np.sqrt(weights/np.sqrt(np.pi))[:, None]*polynomials
    observable = nodes[None, :]+parameter*beta*nodes[None, :]**2
    effect = np.exp(-observable**2/(2*width2))
    return np.asarray([np.sum(effect*abs(transform @ state.reshape(cutoff, cutoff) @ transform.T)**2)
                       for state in states.T])


def compare(parameter=.04, cutoff=18, time=1., displacement=.7, beta=.3, width2=.25, quadrature_order=80):
    """Exact evolution in a convergent finite Fock basis versus tangent Gaussians."""
    lam = parameter
    x, y = operators(cutoff)
    radius2 = x @ x+y @ y
    levels = np.arange(cutoff)
    hamiltonian = np.diag((levels[:, None]+levels[None, :]+1.).ravel())
    hamiltonian += lam*x @ y @ y+.5*lam**2*radius2 @ radius2
    energies, eigenvectors = eigh(hamiltonian)
    initial = np.asarray([np.kron(coherent(cutoff, s*displacement), np.eye(cutoff)[0]) for s in (-1, 1)]).T
    final = eigenvectors @ (np.exp(-1j*time*energies)[:, None]*(eigenvectors.T @ initial))
    probabilities = readout_probabilities(final, cutoff, lam, beta, width2, quadrature_order)
    gaussian_probabilities = np.asarray([gaussian(lam, s, time, displacement, beta, width2)['probability'] for s in (-1, 1)])
    weights = abs(final.reshape(cutoff, cutoff, 2))**2
    edge = np.zeros((cutoff, cutoff), dtype=bool)
    edge[-3:, :] = True
    edge[:, -3:] = True
    return dict(parameter=lam, cutoff=cutoff, beta=beta,
        exact_probabilities=probabilities.tolist(), gaussian_probabilities=gaussian_probabilities.tolist(),
        branch_errors=(probabilities-gaussian_probabilities).tolist(),
        exact_contrast=float(probabilities[1]-probabilities[0]),
        gaussian_contrast=float(gaussian_probabilities[1]-gaussian_probabilities[0]),
        contrast_error=float(np.diff(probabilities-gaussian_probabilities)[0]),
        global_fidelity_initial=float(abs(np.vdot(initial[:, 0], initial[:, 1]))**2),
        global_fidelity_final=float(abs(np.vdot(final[:, 0], final[:, 1]))**2),
        maximum_edge_probability=float(np.max(weights[edge].sum(axis=0))),
        maximum_norm_error=float(np.max(abs(np.sum(abs(final)**2, axis=0)-1))))


if __name__ == '__main__':
    print(json.dumps([compare(lam) for lam in (.08, .04, .02)], indent=2))
