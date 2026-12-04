"""Native records in the one-particle extended quantum breakdown model.

The chain and ready state are supplied. No emergent-spacetime claim.
Spin raising has unit matrix element; kappa equals 2J in 2401.16480v1.
Site zero's uncoupled spin is omitted. Bits label destination sites 1..M-1.
"""

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import expm_multiply


def hamiltonian(length, kappa=1., hopping=0.):
    if not isinstance(length, int) or length < 2:
        raise ValueError('length must be an integer >= 2')
    spin_dim = 1 << (length-1)
    rows, columns, values = [], [], []
    for position in range(length-1):
        bit = 1 << position
        for mask in range(spin_dim):
            source = position*spin_dim+mask
            if hopping:
                target = (position+1)*spin_dim+mask
                rows.extend((target, source))
                columns.extend((source, target))
                values.extend((-hopping, -hopping))
            if not mask & bit:
                target = (position+1)*spin_dim+(mask | bit)
                rows.extend((target, source))
                columns.extend((source, target))
                values.extend((kappa, kappa))
    shape = (length*spin_dim,)*2
    return coo_matrix((values, (rows, columns)), shape=shape).tocsr()


def evolve(length, time, kappa=1., hopping=0., ready_mask=0):
    spin_dim = 1 << (length-1)
    if not isinstance(ready_mask, int) or not 0 <= ready_mask < spin_dim:
        raise ValueError('ready mask outside spin space')
    seed = np.zeros(length*spin_dim, dtype=complex)
    seed[ready_mask] = 1
    return expm_multiply(-1j*time*hamiltonian(length, kappa, hopping), seed)


def trail_state(length, time, kappa=1.):
    """Independent M-dimensional reduction, embedded in the full space."""
    chain = diags([np.full(length-1, kappa)]*2, [-1, 1], shape=(length, length))
    seed = np.zeros(length, dtype=complex)
    seed[0] = 1
    amplitudes = expm_multiply(-1j*time*chain, seed)
    result = np.zeros(length*(1 << (length-1)), dtype=complex)
    for position, amplitude in enumerate(amplitudes):
        result[position*(1 << (length-1))+(1 << position)-1] = amplitude
    return result


def position_probabilities(state, length):
    return np.sum(abs(np.asarray(state).reshape(length, -1))**2, axis=1)


def gauss_diagonals(length):
    """G_j=n_j+e_(j+1)-e_j, with e_0=e_M=0, in the full Q=1 sector."""
    spin_dim = 1 << (length-1)
    positions = np.repeat(np.arange(length), spin_dim)
    masks = np.tile(np.arange(spin_dim), length)
    charges = np.zeros((length, length*spin_dim), dtype=int)
    for site in range(length):
        charges[site] = positions == site
        if site < length-1:
            charges[site] += (masks >> site) & 1
        if site:
            charges[site] -= (masks >> (site-1)) & 1
    return charges


def spin_density(state, length, sites):
    sites = tuple(sites)
    if not sites or len(set(sites)) != len(sites) or any(s < 1 or s >= length for s in sites):
        raise ValueError('distinct destination spin sites required')
    tensor = np.asarray(state).reshape((length,)+(2,)*(length-1))
    keep = [length-site for site in sites]
    rest = [axis for axis in range(length) if axis not in keep]
    amplitudes = tensor.transpose(keep+rest).reshape(1 << len(sites), -1)
    return amplitudes @ amplitudes.conj().T


def discrimination_error(active, passive=None):
    """Equal-prior Helstrom error; default passive state is all spins down."""
    active = np.asarray(active)
    if passive is None:
        passive = np.zeros_like(active)
        passive[0, 0] = 1
    distance = np.sum(abs(np.linalg.eigvalsh(active-passive)))/2
    return float((1-distance)/2)


def mixed_ready_spin_states(length, time, up_probability, kappa=1., hopping=0.):
    """Exact classical mixture, for small-system verification only."""
    if not 0 <= up_probability <= 1:
        raise ValueError('probability outside [0,1]')
    result = np.zeros((length-1, 2, 2), dtype=complex)
    for mask in range(1 << (length-1)):
        ones = mask.bit_count()
        weight = up_probability**ones*(1-up_probability)**(length-1-ones)
        if not weight:
            continue
        state = evolve(length, time, kappa, hopping, mask)
        for site in range(1, length):
            result[site-1] += weight*spin_density(state, length, [site])
    return result


def readiness_error_floor(site, up_probability):
    if site < 1 or not 0 <= up_probability <= 1:
        raise ValueError('positive site and probability in [0,1] required')
    return (1-(1-up_probability)**site)/2


def record_summary(length, time, kappa=1., hopping=0., error_target=.05):
    state = evolve(length, time, kappa, hopping)
    position = position_probabilities(state, length)
    tails = np.cumsum(position[::-1])[::-1][1:]
    densities = [spin_density(state, length, [site]) for site in range(1, length)]
    errors = np.array([discrimination_error(rho) for rho in densities])
    return {'length': length, 'time': time, 'hopping': hopping,
            'mean_position': float(np.arange(length) @ position),
            'tail_probabilities': tails.tolist(),
            'spin_up': [float(rho[1, 1].real) for rho in densities],
            'errors': errors.tolist(),
            'readable_sites': int(np.sum(errors <= error_target))}
