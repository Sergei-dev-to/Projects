"""Complete leading native one-low/one-high resonant interaction.

Uses all physical virtual cubic modes and both potential/kinetic quartics.
Effective blocks and normal-mode probes are not a native regional-record
admission or a common-emergence result.
"""
import json
from functools import lru_cache
from itertools import combinations_with_replacement, permutations
import numpy as np
from fuzzy_sphere_low_band_quantum import native_data, cubic_action, normal_action
from fuzzy_sphere_receiver_covariance import batch_hessian
from fuzzy_sphere_radial_floquet import coefficient


def quartic_tensors(data):
    basis, omega = data['basis'], data['omega']
    p = len(basis)
    single = [batch_hessian(direction, basis, 0.) for direction in basis]
    tensor = np.empty((p,)*4)
    for c, d in combinations_with_replacement(range(p), 2):
        cross = batch_hessian(basis[c]+basis[d], basis, 0.)-single[c]-single[d]
        projected = np.einsum('aijk,bikj->ab', basis, cross).real
        tensor[:, :, c, d] = tensor[:, :, d, c] = projected
    metric = np.einsum('aig,gh,bjh->abij', data['db'], data['gauge_gram'], data['db'])
    qq = np.einsum('abjj,j->ab', tensor, 1/(4*omega))
    qq += np.einsum('abjj,j->ab', metric, omega/2)
    pp = np.einsum('jjab,j->ab', metric, 1/(2*omega))
    root = np.sqrt(np.outer(omega, omega))
    one_body = qq/(2*root)+pp*root/2
    one_body[abs(omega[:, None]-omega[None, :]) > 1e-8] = 0.
    return dict(potential=tensor, metric=metric, one_body=one_body)


def pair_state(pair, modes):
    state = [0]*modes
    for i in pair:
        state[i] += 1
    return tuple(state)


def bare_pair_matrix(pairs, data, tensors):
    result = np.zeros((len(pairs), len(pairs)), complex)
    omega = data['omega']
    orders = tuple(permutations(range(4)))
    for row, created in enumerate(pairs):
        for column, annihilated in enumerate(pairs):
            indices = created+annihilated
            w = omega[list(indices)]
            q = 1/np.sqrt(2*w)
            p = 1j*np.array([1, 1, -1, -1])*np.sqrt(w/2)
            derivative = tensors['potential'][indices]*np.prod(q)
            for order in orders:
                a, b, i, j = order
                derivative += .5*q[a]*q[b]*p[i]*p[j]*tensors['metric'][tuple(indices[k] for k in order)]
            normalization = np.sqrt((1+(created[0] == created[1]))*(1+(annihilated[0] == annihilated[1])))
            result[row, column] = derivative/normalization
    return result


def second_quantize(matrix, states):
    modes = len(matrix)
    lookup = {state: i for i, state in enumerate(states)}
    result = np.zeros((len(states), len(states)), complex)
    for column, state in enumerate(states):
        for j in range(modes):
            if state[j] == 0:
                continue
            for i in range(modes):
                annihilations, creations = [0]*modes, [0]*modes
                annihilations[j], creations[i] = 1, 1
                target, amplitude = normal_action(state, annihilations, creations)
                if target in lookup:
                    result[lookup[target], column] += matrix[i, j]*amplitude
    return result


def virtual_block(states, data):
    energies = np.asarray(states) @ data['omega']
    if np.ptp(energies) > 1e-8:
        raise ValueError('Require one degenerate reference energy sector.')
    columns = [cubic_action(state, data) for state in states]
    targets = sorted(set().union(*(set(column) for column in columns)))
    matrix = np.asarray([[column.get(target, 0.) for column in columns] for target in targets])
    detuning = energies[0]-np.asarray(targets) @ data['omega']
    if np.min(abs(detuning)) < 1e-9:
        raise ValueError('Unexpected resonant cubic denominator.')
    return (matrix.T/detuning) @ matrix


@lru_cache(maxsize=4)
def building_blocks(n=3):
    data = native_data(n)
    tensors = quartic_tensors(data)
    p = len(data['omega'])
    vacuum = virtual_block([(0,)*p], data)[0, 0]
    one_body = tensors['one_body'].astype(complex)
    for ell in range(1, n):
        selected = np.flatnonzero(abs(data['omega']**2-ell*(ell+1)) < 1e-8)
        states = [tuple(int(i == j) for i in range(p)) for j in selected]
        correction = virtual_block(states, data)-vacuum*np.eye(len(states))
        one_body[np.ix_(selected, selected)] += correction
    return dict(data=data, tensors=tensors, vacuum=vacuum, one_body=one_body)


def effective_pair(pairs, blocks):
    data, tensors = blocks['data'], blocks['tensors']
    states = [pair_state(pair, len(data['omega'])) for pair in pairs]
    effective = bare_pair_matrix(pairs, data, tensors)+second_quantize(tensors['one_body'], states)
    effective += virtual_block(states, data)-blocks['vacuum']*np.eye(len(states))
    vertex = effective-second_quantize(blocks['one_body'], states)
    return dict(effective=data['inertia']*effective, vertex=data['inertia']*vertex, states=states)


@lru_cache(maxsize=4)
def occupied(n=3, ell=2):
    blocks = building_blocks(n)
    data = blocks['data']
    high = np.flatnonzero(abs(data['omega']**2-ell*(ell+1)) < 1e-8)
    if ell < 2 or len(high) == 0:
        raise ValueError('Require a represented high angular band.')
    pairs = [(i, j) for i in range(6) for j in high]
    result = effective_pair(pairs, blocks)
    return dict(**result, high=high, blocks=blocks)


def report(n=3, ell=2):
    result = occupied(n, ell)
    count = len(result['high'])
    vertex = result['vertex']
    radial = vertex[:count, :count]
    backaction = vertex[count:, :count]
    return dict(n=n, ell=ell, dimension=len(vertex),
        radial_phase_eigenvalues=np.linalg.eigvalsh(radial).tolist(),
        predicted_phase_coefficients={p: float(np.sqrt(2)*coefficient(ell, p)/3) for p in ('plus', 'minus')},
        radial_to_shape_singular_values=np.linalg.svd(backaction, compute_uv=False).tolist(),
        hermiticity_error=float(np.linalg.norm(vertex-vertex.conj().T)),
        interpretation='Complete leading native two-body vertex with consistent vacuum/one-body subtraction. '
        'Occupied mode probe, not regional records or a finite-time native bound.')


if __name__ == '__main__':
    print(json.dumps(report(), indent=2))
