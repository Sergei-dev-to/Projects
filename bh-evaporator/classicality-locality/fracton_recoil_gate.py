"""Open-chain correlated hops: a recoil closure diagnostic, not gravity."""

from functools import reduce

import numpy as np
from scipy import sparse


def tensor(operators):
    return reduce(lambda a, b: sparse.kron(a, b, format="csr"), operators)


def model(count, sites=3):
    if count < 1 or sites < 3 or sites % 2 != 1:
        raise ValueError("Require count >= 1 and odd sites >= 3")
    identity = sparse.eye(sites, format="csr")
    shift = sparse.diags(np.ones(sites-1), -1, format="csr")
    position = sparse.diags(np.arange(sites)-sites//2, dtype=float, format="csr")
    dimension = sites**(count+1)
    h = sparse.csr_matrix((dimension, dimension))
    dipole = h.copy()
    for j in range(count+1):
        factors = [identity]*(count+1)
        factors[j] = position
        dipole += tensor(factors)
        if j:
            factors = [identity]*(count+1)
            factors[0], factors[j] = shift, shift.T
            hop = tensor(factors)
            h -= hop+hop.T
    probe = tensor([position]+[identity]*count)
    return h, dipole, probe


def initial_states(count, sites=3):
    """Same complete position distribution; correlated state is dipole twirled."""
    source = np.zeros(sites)
    source[sites//2] = 1
    uniform = np.ones(sites**count)/np.sqrt(sites**count)
    psi = np.kron(source, uniform)
    _, dipole, _ = model(count, sites)
    charges = dipole.diagonal()
    rho = np.outer(psi, psi)
    rho *= charges[:, None] == charges[None, :]
    diagonal = np.diag(psi*psi)
    return rho, diagonal


def short_time_variance(rho, h, position):
    """Coefficient of t^2 in <X^2(t)> for the centered initial probe."""
    x2 = position @ position
    comm = h @ x2-x2 @ h
    double = h @ comm-comm @ h
    return float(-.5*np.trace(rho @ double).real)


def analytic_coefficients(count, sites=3):
    edge = (sites-1)/sites
    return 2*(count*edge+count*(count-1)*edge**2), 2*count*edge


if __name__ == "__main__":
    for count in (1, 2, 3, 4):
        h, _, x = model(count)
        coherent, diagonal = initial_states(count)
        print(count, short_time_variance(coherent, h, x),
              short_time_variance(diagonal, h, x))
