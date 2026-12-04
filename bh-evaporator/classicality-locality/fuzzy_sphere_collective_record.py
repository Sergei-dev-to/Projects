"""Occupation hierarchy test with all native leading resonant quartic terms.

The source has fixed total low-band number, not fixed radial occupation.
Global oscillator factors and the sphere background remain assumptions.
"""
import json
from functools import lru_cache
from itertools import combinations_with_replacement
import numpy as np
from scipy.linalg import null_space
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from fuzzy_sphere_low_band_quantum import occupations
from fuzzy_sphere_occupied_vertex import occupied, effective_pair
from fuzzy_sphere_occupied_access import prepared_probe, distance
from fuzzy_sphere_two_probe_access import fock_rotation, reduced_modes


def sparse_lift(matrix, patterns, states):
    """Lift a normalized one- or two-boson matrix without dense joint storage."""
    lookup = {state: i for i, state in enumerate(states)}
    rows, columns, values = [], [], []
    for column, state in enumerate(states):
        for a, removed in enumerate(patterns):
            base, amplitude = list(state), 1.
            for i in removed:
                amplitude *= np.sqrt(base[i])
                base[i] -= 1
                if base[i] < 0:
                    break
            if amplitude == 0 or min(base) < 0:
                continue
            for c, added in enumerate(patterns):
                coefficient = matrix[c, a]
                if coefficient == 0:
                    continue
                target, factor = base.copy(), amplitude
                for i in added:
                    target[i] += 1
                    factor *= np.sqrt(target[i])
                row = lookup.get(tuple(target))
                if row is not None:
                    divisor = 1.
                    if len(removed) == 2:
                        divisor = np.sqrt((1+(removed[0] == removed[1]))*(1+(added[0] == added[1])))
                    rows.append(row)
                    columns.append(column)
                    values.append(coefficient*factor/divisor)
    return coo_matrix((values, (rows, columns)), shape=(len(states),)*2, dtype=complex).tocsr()


@lru_cache(maxsize=4)
def vertices(n=3, ell=2):
    result = occupied(n, ell)
    high, blocks = result['high'], result['blocks']
    low_pairs = list(combinations_with_replacement(range(6), 2))
    high_pairs = list(combinations_with_replacement(high.tolist(), 2))
    return dict(result=result, low_pairs=low_pairs, high_pairs=high_pairs,
        mixed_pairs=[(i, j) for i in range(6) for j in high],
        low=effective_pair(low_pairs, blocks)['vertex'],
        high=effective_pair(high_pairs, blocks)['vertex'])


@lru_cache(maxsize=24)
def sector(low_count, high_count, n=3, ell=2):
    v = vertices(n, ell)
    result, high = v['result'], v['result']['high']
    data = result['blocks']['data']
    modes = len(data['omega'])
    low_states, high_states = occupations(6, low_count), occupations(len(high), high_count)
    states = []
    for low in low_states:
        for upper in high_states:
            state = list(low)+(modes-6)*[0]
            for i, value in zip(high, upper):
                state[i] = value
            states.append(tuple(state))
    hamiltonian = sparse_lift(data['inertia']*result['blocks']['one_body'], [(i,) for i in range(modes)], states)
    if low_count >= 2:
        hamiltonian += sparse_lift(v['low'], v['low_pairs'], states)
    if high_count >= 2:
        hamiltonian += sparse_lift(v['high'], v['high_pairs'], states)
    if low_count and high_count:
        hamiltonian += sparse_lift(result['vertex'], v['mixed_pairs'], states)
    return dict(states=states, low_states=low_states, high_states=high_states, hamiltonian=hamiltonian)


def evolve(hamiltonian, initial, time):
    generator = -1j*time*hamiltonian
    return expm_multiply(generator, initial, traceA=generator.diagonal().sum())


def evaluate(quanta=2, n=3, ell=2, polarization='minus', time=None):
    if not isinstance(quanta, int) or quanta < 1:
        raise ValueError('Require a positive integer source occupation contrast.')
    result = vertices(n, ell)['result']
    count = len(result['high'])
    a, chi = prepared_probe(result, polarization, 2)
    b, _ = prepared_probe(result, polarization, 0)
    if abs(np.vdot(a, b)) > 1e-10:
        raise ValueError('Require orthogonal prepared probes.')
    if time is None:
        time = np.pi/(quanta*abs(chi))
    rotation = np.column_stack((a, b, null_space(np.vstack((a.conj(), b.conj())))))
    passive = fock_rotation(rotation)
    high_states = sum((occupations(count, k) for k in range(3)), [])
    lookup = {state: i for i, state in enumerate(high_states)}
    initial = np.zeros(len(high_states), complex)
    initial[0], initial[1:count+1] = .5, (a+b)/2
    for index, (i, j) in enumerate(combinations_with_replacement(range(count), 2)):
        initial[count+1+index] = (a[i]*b[j]+a[j]*b[i])/(2*np.sqrt(1+(i == j)))
    low_states = occupations(6, quanta)
    branches = []
    for low_count in (0, quanta):
        wave = np.zeros((1+len(low_states), len(high_states)), complex)
        for high_count in range(3):
            block = sector(low_count, high_count, n, ell)
            columns = [lookup[state] for state in block['high_states']]
            vector = np.zeros((len(block['low_states']), len(columns)), complex)
            vector[0] = initial[columns]
            moved = evolve(block['hamiltonian'], vector.ravel(), time).reshape(vector.shape)
            rows = list(range(1, 1+len(low_states))) if low_count else [0]
            wave[np.ix_(rows, columns)] = moved
        branches.append(wave @ passive.conj())
    singles, phases = [], []
    for i in (0, 1):
        densities = [reduced_modes(wave, high_states, (i,)) for wave in branches]
        singles.append(float(np.clip((1-distance(*densities))/2, 0., .5)))
        cats = [reduced_modes((branches[0]+sign*branches[1])/np.sqrt(2), high_states, (i,)) for sign in (1, -1)]
        phases.append(distance(*cats)/2)
    joint = [reduced_modes(wave, high_states, (0, 1)) for wave in branches]
    source = branches[1] @ branches[1].conj().T
    reference = np.zeros_like(source)
    reference[1, 1] = 1.
    free_initial = np.zeros(len(low_states), complex)
    free_initial[0] = 1.
    free = evolve(sector(quanta, 0, n, ell)['hamiltonian'], free_initial, time)
    free_reference = np.zeros_like(source)
    free_reference[1:, 1:] = np.outer(free, free.conj())
    radial_mean = sum(state[0]*source[i+1, i+1].real for i, state in enumerate(low_states))
    return dict(source_quanta=quanta, n=n, ell=ell, polarization=polarization, time=float(time),
        individual_label_errors=singles, individual_phase_advantages=phases,
        joint_label_error=float(np.clip((1-distance(*joint))/2, 0., .5)),
        source_trace_distance=distance(source, reference),
        source_distance_from_free=distance(source, free_reference),
        all_radial_state_loss=float(np.clip(1-source[1, 1].real, 0., 1.)),
        relative_radial_occupation_loss=float(np.clip(1-radial_mean/quanta, 0., 1.)),
        source_initial_harmonic_energy=float(np.sqrt(2)*quanta),
        initial_total_probe_occupation=1., initial_total_probe_energy=float(np.sqrt(ell*(ell+1))),
        largest_sector_dimension=len(sector(quanta, 2, n, ell)['states']),
        maximum_norm_error=float(max(abs(np.vdot(wave, wave)-1) for wave in branches)),
        interpretation='Complete native leading resonant quartic operator, including source self-interaction. '
        'Collective source resources change. No native dressing/remainder bound or emergent observers/background.')


if __name__ == '__main__':
    print(json.dumps([evaluate(quanta=k) for k in (1, 2, 3)], indent=2))
