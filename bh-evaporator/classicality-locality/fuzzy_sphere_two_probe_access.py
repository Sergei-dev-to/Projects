"""Two occupied oscillator probes with complete native quartic interactions.

Occupation sectors close only in the leading resonant effective theory.
The two orthogonal modes are not asserted to be spatially local observers.
"""
import json
from functools import lru_cache
from itertools import combinations_with_replacement
import numpy as np
from scipy.linalg import null_space
from fuzzy_sphere_occupied_vertex import occupied, effective_pair, second_quantize, pair_state
from fuzzy_sphere_occupied_access import prepared_probe, distance
from fuzzy_sphere_low_band_quantum import normal_action


def lift_pair(matrix, pairs, states):
    lookup = {state: i for i, state in enumerate(states)}
    modes = len(states[0])
    result = np.zeros((len(states), len(states)), complex)
    for column, state in enumerate(states):
        for annihilated_index, annihilated in enumerate(pairs):
            if any(state[i] < annihilated.count(i) for i in set(annihilated)):
                continue
            for created_index, created in enumerate(pairs):
                remove, add = [0]*modes, [0]*modes
                for i in annihilated:
                    remove[i] += 1
                for i in created:
                    add[i] += 1
                target, amplitude = normal_action(state, remove, add)
                if target in lookup:
                    divisor = np.sqrt((1+(annihilated[0] == annihilated[1]))*(1+(created[0] == created[1])))
                    result[lookup[target], column] += matrix[created_index, annihilated_index]*amplitude/divisor
    return result


@lru_cache(maxsize=4)
def model(n=3, ell=2):
    result = occupied(n, ell)
    blocks, high = result['blocks'], result['high']
    modes, count = len(blocks['data']['omega']), len(high)
    high_pairs = list(combinations_with_replacement(high.tolist(), 2))
    hh = effective_pair(high_pairs, blocks)
    low_high_pairs = [(i, j) for i in range(6) for j in high]
    high_states = [(0,)*modes]+[tuple(int(i == j) for i in range(modes)) for j in high]
    high_states += [pair_state(pair, modes) for pair in high_pairs]
    one_body = blocks['data']['inertia']*blocks['one_body']
    sectors = {}
    for low_count in (0, 1):
        for high_count in (0, 1, 2):
            basis = [state for state in high_states if sum(state) == high_count]
            states = []
            for source in range(6) if low_count else (None,):
                for state in basis:
                    state = list(state)
                    if source is not None:
                        state[source] = 1
                    states.append(tuple(state))
            hamiltonian = second_quantize(one_body, states)
            if high_count == 2:
                hamiltonian += lift_pair(hh['vertex'], high_pairs, states)
            if low_count and high_count:
                hamiltonian += lift_pair(result['vertex'], low_high_pairs, states)
            values, vectors = np.linalg.eigh(hamiltonian)
            sectors[low_count, high_count] = dict(states=states, hamiltonian=hamiltonian, values=values, vectors=vectors)
    return dict(result=result, sectors=sectors, high_states=high_states, high_pairs=high_pairs, hh=hh)


def fock_rotation(unitary):
    count = len(unitary)
    pairs = list(combinations_with_replacement(range(count), 2))
    matrix = np.zeros((1+count+len(pairs),)*2, complex)
    matrix[0, 0] = 1
    matrix[1:count+1, 1:count+1] = unitary
    for row, (i, j) in enumerate(pairs):
        for column, (a, b) in enumerate(pairs):
            matrix[count+1+row, count+1+column] = (unitary[i, a]*unitary[j, b]+unitary[i, b]*unitary[j, a])/np.sqrt((1+(i == j))*(1+(a == b)))
    return matrix


def reduced_modes(state, occupations, selected):
    environments = {}
    dimension = 3**len(selected)
    for source in range(len(state)):
        for column, numbers in enumerate(occupations):
            environment = (source,)+tuple(value for i, value in enumerate(numbers) if i not in selected)
            row = sum(numbers[i]*3**power for power, i in enumerate(selected))
            if environment not in environments:
                environments[environment] = np.zeros(dimension, complex)
            environments[environment][row] += state[source, column]
    return sum(np.outer(vector, vector.conj()) for vector in environments.values())


def evaluate(n=3, ell=2, polarization='minus', time=None, omit_probe_interaction=False):
    m = model(n, ell)
    result, high = m['result'], m['result']['high']
    count, modes = len(high), len(result['blocks']['data']['omega'])
    a, chi = prepared_probe(result, polarization, 2)
    b, _ = prepared_probe(result, polarization, 0)
    if abs(np.vdot(a, b)) > 1e-10:
        raise ValueError('The two specified probe preparations must be orthogonal.')
    if time is None:
        time = np.pi/abs(chi)
    rotation = np.column_stack((a, b, null_space(np.vstack((a.conj(), b.conj())))))
    passive = fock_rotation(rotation)
    local_states = [tuple(state[i] for i in high) for state in m['high_states']]
    initial = np.zeros(len(local_states), complex)
    initial[0], initial[1:count+1] = .5, (a+b)/2
    for index, (i, j) in enumerate(combinations_with_replacement(range(count), 2)):
        initial[count+1+index] = (a[i]*b[j]+a[j]*b[i])/(2*np.sqrt(1+(i == j)))
    lookup = {state: i for i, state in enumerate(m['high_states'])}
    branches = []
    for low_count in (0, 1):
        wave = np.zeros((7, len(initial)), complex)
        for high_count in (0, 1, 2):
            sector = m['sectors'][low_count, high_count]
            vector = np.zeros(len(sector['states']), complex)
            for row, state in enumerate(sector['states']):
                if low_count and state[0] != 1:
                    continue
                high_state = (0,)*6+state[6:]
                vector[row] = initial[lookup[high_state]]
            values, vectors = sector['values'], sector['vectors']
            if omit_probe_interaction and high_count == 2:
                hamiltonian = sector['hamiltonian']-lift_pair(m['hh']['vertex'], m['high_pairs'], sector['states'])
                values, vectors = np.linalg.eigh(hamiltonian)
            evolved = vectors @ (np.exp(-1j*time*values)*(vectors.conj().T @ vector))
            for value, state in zip(evolved, sector['states']):
                source = state[:6].index(1)+1 if low_count else 0
                wave[source, lookup[(0,)*6+state[6:]]] = value
        branches.append(wave @ passive.conj())
    singles, phase_advantages = [], []
    for i in (0, 1):
        density = [reduced_modes(wave, local_states, (i,)) for wave in branches]
        singles.append(float(np.clip((1-distance(*density))/2, 0., .5)))
        cats = [reduced_modes((branches[0]+sign*branches[1])/np.sqrt(2), local_states, (i,)) for sign in (1, -1)]
        phase_advantages.append(distance(*cats)/2)
    source = branches[1] @ branches[1].conj().T
    reference = np.zeros_like(source)
    reference[1, 1] = 1
    joint = [reduced_modes(wave, local_states, (0, 1)) for wave in branches]
    return dict(n=n, ell=ell, polarization=polarization, time=float(time), omit_probe_interaction=omit_probe_interaction,
        individual_label_errors=singles, individual_phase_advantages=phase_advantages,
        joint_label_error=float(np.clip((1-distance(*joint))/2, 0., .5)),
        radial_population_loss=float(1-source[1, 1].real), source_trace_distance=distance(source, reference),
        initial_total_probe_occupation=1., initial_total_probe_energy=float(np.sqrt(ell*(ell+1))),
        maximum_norm_error=float(max(abs(np.vdot(wave, wave)-1) for wave in branches)),
        interpretation='Two orthogonal polynomial-prepared oscillator probes, all reachable band-number '
        'sectors and native quartic mutual interactions retained. Not spatially local records or a '
        'finite-time native remainder/preparation admission.')


def scan(polarization='minus', maximum_time=8., steps=161):
    rows = [evaluate(polarization=polarization, time=float(time)) for time in np.linspace(0., maximum_time, steps)]
    best = min(rows, key=lambda row: max(row['individual_label_errors']))
    admitted = [row for row in rows if row['source_trace_distance'] < .05]
    good = [row['time'] for row in rows if max(row['individual_label_errors']) < .05 and row['source_trace_distance'] < .05]
    return dict(polarization=polarization, maximum_time=maximum_time, steps=steps,
        best_individual=best,
        best_with_source_distance_below_point05=None if not admitted else min(admitted, key=lambda row: max(row['individual_label_errors'])),
        sampled_good_times=good,
        interpretation='Finite time-grid diagnostic, not a global optimum, exhaustive interval search, '
        'irreversible record or full native error guarantee.')


if __name__ == '__main__':
    print(json.dumps([evaluate(polarization=p) for p in ('plus', 'minus')], indent=2))
