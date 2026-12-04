"""Full-counting native detection in Lian's 1-to-3 fermion breakdown model.

Physical locality is supplied. Results at finitely sampled times are not
uniform persistence or thermodynamic-limit claims.
"""

import argparse
from itertools import combinations
import json
from math import comb

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply


def sector_basis(modes, sites, charge=None):
    if modes < 3 or sites < 2:
        raise ValueError('at least three modes and two sites required')
    if charge is None:
        charge = 3**(sites-1)
    masks = [[sum(1 << bit for bit in subset) for subset in combinations(range(modes), count)]
             for count in range(modes+1)]

    def visit(site, remainder, state):
        if site == sites:
            if remainder == 0:
                yield state
            return
        weight = 3**(sites-site-1)
        remaining_capacity = modes*(weight-1)//2
        for count in range(min(modes, remainder//weight)+1):
            rest = remainder-count*weight
            if rest > remaining_capacity:
                continue
            for local in masks[count]:
                yield from visit(site+1, rest, state | (local << (modes*site)))

    return tuple(sorted(visit(0, charge, 0)))


def occupations(basis, modes, sites):
    local_mask = (1 << modes)-1
    return np.array([[(state >> (modes*site) & local_mask).bit_count()
                      for site in range(sites)] for state in basis], dtype=int)


def gaussian_couplings(modes, sites, seed, strength=1.):
    rng = np.random.default_rng(seed)
    shape = (sites-1, comb(modes, 3), modes)
    return strength*(rng.normal(size=shape)+1j*rng.normal(size=shape))/np.sqrt(2*comb(modes, 3))


def convert(state, source, destinations):
    """Apply c_i^dagger c_j^dagger c_k^dagger c_source, i<j<k."""
    if not state & (1 << source) or any(state & (1 << bit) for bit in destinations):
        return None
    sign = 1-2*((state & ((1 << source)-1)).bit_count() % 2)
    target = state ^ (1 << source)
    for bit in reversed(destinations):
        sign *= 1-2*((target & ((1 << bit)-1)).bit_count() % 2)
        target |= 1 << bit
    return target, sign


def hamiltonian(modes, sites, couplings, chemical_potential=0., basis=None):
    if basis is None:
        basis = sector_basis(modes, sites)
    couplings = np.asarray(couplings)
    triples = tuple(combinations(range(modes), 3))
    if couplings.shape != (sites-1, len(triples), modes):
        raise ValueError('incorrect coupling tensor shape')
    lookup = {state: index for index, state in enumerate(basis)}
    rows, cols, values = [], [], []
    for column, state in enumerate(basis):
        rows.append(column)
        cols.append(column)
        values.append(chemical_potential*state.bit_count())
        for edge in range(sites-1):
            for triple_index, triple in enumerate(triples):
                destinations = tuple(modes*(edge+1)+bit for bit in triple)
                if any(state & (1 << bit) for bit in destinations):
                    continue
                for mode in range(modes):
                    result = convert(state, modes*edge+mode, destinations)
                    if result is None:
                        continue
                    target, sign = result
                    row = lookup[target]
                    value = sign*couplings[edge, triple_index, mode]
                    rows.extend((row, column))
                    cols.extend((column, row))
                    values.extend((value, value.conjugate()))
    return coo_matrix((values, (rows, cols)), shape=(len(basis),)*2).tocsr()


def injection_isometry(basis, modes):
    lookup = {state: index for index, state in enumerate(basis)}
    isometry = np.zeros((len(basis), modes), dtype=complex)
    for mode in range(modes):
        isometry[lookup[1 << mode], mode] = 1
    return isometry


def empty_response(isometry, occupation, fragment):
    """Input-space effect for the fragment's empty outcome."""
    selected = np.all(occupation[:, tuple(fragment)] == 0, axis=1)
    rows = isometry[selected]
    return rows.conj().T @ rows


def reference_fragment_state(isometry, basis, modes, site):
    """Normalized Choi marginal for one physical layer, ordered reference x layer."""
    input_dim = isometry.shape[1]
    mask = (1 << modes)-1
    local = np.array([(state >> (modes*site)) & mask for state in basis])
    outside = [state & ~(mask << (modes*site)) for state in basis]
    labels = {value: index for index, value in enumerate(sorted(set(outside)))}
    amplitudes = np.zeros((input_dim, 1 << modes, len(labels)), dtype=complex)
    for row, complement in enumerate(outside):
        amplitudes[:, local[row], labels[complement]] = isometry[row]/np.sqrt(input_dim)
    matrix = amplitudes.reshape(input_dim*(1 << modes), -1)
    return matrix @ matrix.conj().T


def entropy_bits(density):
    eigenvalues = np.linalg.eigvalsh(density)
    positive = eigenvalues[eigenvalues > 1e-14]
    return float(-np.sum(positive*np.log2(positive)))


def reference_information(density, input_dim):
    local_dim = density.shape[0]//input_dim
    tensor = density.reshape(input_dim, local_dim, input_dim, local_dim)
    reference = np.trace(tensor, axis1=1, axis2=3)
    fragment = np.trace(tensor, axis1=0, axis2=2)
    return entropy_bits(reference)+entropy_bits(fragment)-entropy_bits(density)


def sample_dynamics(modes, sites, seed=11, chemical_potential=.2, stop=60., samples=121):
    basis = sector_basis(modes, sites)
    coupling = gaussian_couplings(modes, sites, seed)
    matrix = hamiltonian(modes, sites, coupling, chemical_potential, basis)
    initial = injection_isometry(basis, modes)
    times = np.linspace(0, stop, samples)
    states = expm_multiply(-1j*matrix, initial, start=0, stop=stop, num=samples)
    occupation = occupations(basis, modes, sites)
    effects = np.array([[empty_response(state, occupation, [site])
                         for site in range(1, sites)] for state in states])
    mean_occupations = np.array([abs(state[:, 0])**2 @ occupation for state in states])
    return {'times': times, 'states': states, 'effects': effects, 'occupation': occupation,
            'mean_occupations': mean_occupations, 'couplings': coupling,
            'basis': basis, 'hamiltonian': matrix}


def summarize(data, error_target=.05):
    states, effects = data['states'], data['effects']
    modes = states.shape[-1]
    late = slice(len(states)//2, None)
    average = np.mean(effects[late], axis=0)
    best, worst = np.linalg.eigvalsh(average)[:, [0, -1]].T/2
    fixed = average[:, 0, 0].real/2
    sampled_worst = np.linalg.eigvalsh(effects)[..., -1]/2
    joint_empty = np.any(data['occupation'][:, 1:] == 0, axis=1)
    joint_effect = np.mean([state[joint_empty].conj().T @ state[joint_empty]
                           for state in states[late]], axis=0)
    norms = [np.linalg.norm(state.conj().T @ state-np.eye(modes), 2) for state in states]
    coupling = data['couplings']
    return {'dimension': len(data['basis']), 'sampled_interval': data['times'][[0, -1]].tolist(),
            'late_interval': data['times'][[len(states)//2, -1]].tolist(),
            'samples': len(states), 'isometry_error': float(max(norms)),
            'realized_edge_strengths': np.sqrt(np.sum(abs(coupling)**2, axis=(1, 2))/modes).tolist(),
            'first_conversion_singular_values': np.linalg.svd(coupling[0], compute_uv=False).tolist(),
            'late_fixed_input_errors': fixed.tolist(), 'late_best_input_errors': best.tolist(),
            'late_worst_input_errors': worst.tolist(),
            'late_haar_mean_errors': (np.trace(average, axis1=1, axis2=2).real/(2*modes)).tolist(),
            'late_fixed_mean_occupations': np.mean(data['mean_occupations'][late], axis=0).tolist(),
            'max_readable_sites_at_one_sample_all_inputs': int(np.max(np.sum(sampled_worst <= error_target, axis=1))),
            'late_worst_joint_failure': float(np.linalg.eigvalsh(joint_effect)[-1]),
            'late_fixed_joint_failure': float(joint_effect[0, 0].real)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--modes', type=int, default=4)
    parser.add_argument('--sites', type=int, default=4)
    parser.add_argument('--seed', type=int, default=11)
    parser.add_argument('--mu', type=float, default=.2)
    parser.add_argument('--stop', type=float, default=60.)
    parser.add_argument('--samples', type=int, default=121)
    args = parser.parse_args()
    result = summarize(sample_dynamics(args.modes, args.sites, args.seed, args.mu, args.stop, args.samples))
    print(json.dumps({'parameters': vars(args), 'result': result}, indent=2))
