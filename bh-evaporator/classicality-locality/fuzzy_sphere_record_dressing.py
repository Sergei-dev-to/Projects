"""First-order native cubic dressing diagnostic for occupied record inputs.

A perturbative coefficient is not a finite-h or long-time remainder bound.
"""
import json
from itertools import combinations_with_replacement
import numpy as np
from fuzzy_sphere_low_band_quantum import cubic_action
from fuzzy_sphere_occupied_vertex import occupied
from fuzzy_sphere_occupied_access import prepared_probe


def probe_input(quanta, result, polarization='minus'):
    high = result['high']
    modes = len(result['blocks']['data']['omega'])
    a, _ = prepared_probe(result, polarization, 2)
    b, _ = prepared_probe(result, polarization, 0)
    if abs(np.vdot(a, b)) > 1e-10:
        raise ValueError('Require orthogonal prepared probes.')
    base = [quanta]+[0]*(modes-1)
    state = {tuple(base): .5+0j}
    for i, index in enumerate(high):
        target = base.copy()
        target[index] += 1
        state[tuple(target)] = (a[i]+b[i])/2
    for i, j in combinations_with_replacement(range(len(high)), 2):
        target = base.copy()
        target[high[i]] += 1
        target[high[j]] += 1
        state[tuple(target)] = (a[i]*b[j]+a[j]*b[i])/(2*np.sqrt(1+(i == j)))
    return state


def cubic_generator_action(state, data, time=None):
    """S3 action, or first Dyson coefficient in the H2 interaction picture."""
    output = {}
    minimum_detuning = float('inf')
    for source, amplitude in state.items():
        if amplitude == 0:
            continue
        energy = np.dot(source, data['omega'])
        for target, coefficient in cubic_action(source, data).items():
            detuning = energy-np.dot(target, data['omega'])
            if abs(detuning) < 1e-9:
                raise ValueError('Unexpected resonant cubic denominator.')
            minimum_detuning = min(minimum_detuning, abs(detuning))
            factor = 1. if time is None else np.expm1(-1j*detuning*time)
            output[target] = output.get(target, 0j)+amplitude*coefficient*factor/detuning
    return output, minimum_detuning


def mode_product(vectors, numbers):
    """Normalized occupation state of mutually orthogonal oscillator modes."""
    state = {(0,)*len(vectors[0]): 1.+0j}
    for vector, count in zip(vectors, numbers):
        for step in range(1, count+1):
            output = {}
            for source, amplitude in state.items():
                for i, coefficient in enumerate(vector):
                    if coefficient == 0:
                        continue
                    target = list(source)
                    target[i] += 1
                    key = tuple(target)
                    output[key] = output.get(key, 0j)+amplitude*coefficient*np.sqrt(target[i]/step)
            state = output
    return state


def single_phase_speeds(cross, result, polarization):
    vectors = []
    for axis in (2, 0):
        vector = np.zeros(len(result['blocks']['data']['omega'])-6, complex)
        vector[result['high']-6] = prepared_probe(result, polarization, axis)[0]
        vectors.append(vector)
    speeds = []
    for selected in (0, 1):
        derivative = np.zeros((4, 4), complex)
        for environment in (0, 1):
            projected = np.zeros(4, complex)
            for count in range(4):
                numbers = [0, 0]
                numbers[selected], numbers[1-selected] = count, environment
                basis = mode_product(vectors, numbers)
                projected[count] = sum(amplitude.conjugate()*cross.get(key, 0j) for key, amplitude in basis.items())
            initial = np.array([.5, .5, 0., 0.])
            derivative += np.outer(projected, initial)+np.outer(initial, projected.conj())
        speeds.append(float(np.sum(abs(np.linalg.eigvalsh(derivative)))/2))
    return speeds


def fast_phase(quanta=1, time=1., polarization='minus', n=3, ell=2):
    """Whole high-band phase distance coefficient at fixed fast time, h -> 0."""
    if not isinstance(quanta, int) or quanta < 1:
        raise ValueError('Require a positive integer source occupation contrast.')
    result = occupied(n, ell)
    data = result['blocks']['data']
    inputs = [probe_input(k, result, polarization) for k in (0, quanta)]
    outputs = [cubic_generator_action(state, data, time)[0] for state in inputs]
    probe = {key[6:]: value for key, value in inputs[0].items()}
    cross = {}
    for output, target_count in zip(outputs, (quanta, 0)):
        target_low = (target_count, 0, 0, 0, 0, 0)
        for key, value in output.items():
            if key[:6] == target_low:
                high = key[6:]
                cross[high] = cross.get(high, 0j)+value
    overlap = sum(value.conjugate()*cross.get(key, 0j) for key, value in probe.items())
    norm = sum(abs(value)**2 for value in cross.values())
    # The reduced first variation is |c><p|+|p><c|, with Re<p|c>=0.
    speed = np.sqrt(max(0., norm-abs(overlap)**2))
    singles = single_phase_speeds(cross, result, polarization)
    return dict(source_quanta=quanta, fast_time=float(time), polarization=polarization,
        whole_high_phase_distance_coefficient=float(speed),
        whole_high_phase_advantage_coefficient=float(speed/2),
        individual_phase_distance_coefficients=singles,
        first_variation_trace_error=float(abs(2*overlap.real)),
        interpretation='For fixed fast time, D_phase=sqrt(h)*coefficient+O(h). '
        'Complete initial cubic Dyson action, with joint and individual prepared-oscillator access. '
        'Not regional locality, a finite-h bound, or a long recording-time expansion.')


def evaluate(quanta=2, polarization='minus', n=3, ell=2):
    if not isinstance(quanta, int) or quanta < 0:
        raise ValueError('Require a nonnegative integer source occupation.')
    result = occupied(n, ell)
    state = probe_input(quanta, result, polarization)
    moved, detuning = cubic_generator_action(state, result['blocks']['data'])
    norm = sum(abs(value)**2 for value in moved.values())
    mean = sum(value.conjugate()*moved.get(key, 0j) for key, value in state.items())
    variance = max(0., norm-abs(mean)**2)
    return dict(source_quanta=quanta, polarization=polarization, n=n, ell=ell,
        input_norm=float(sum(abs(value)**2 for value in state.values())),
        cubic_generator_norm=float(np.sqrt(norm)), projective_speed_coefficient=float(np.sqrt(variance)),
        minimum_nonzero_cubic_detuning=float(detuning), enumerated_output_states=len(moved),
        leading_only_h_for_point01_state_change=None if norm == 0 else float(.01**2/norm),
        interpretation='H=H2+sqrt(h)H3+hH4+... . The initial dressing displacement has leading '
        'coefficient sqrt(h)*norm(S3 psi). Listed h is a leading-order resource diagnostic, '
        'NOT an inequality at finite h, an endpoint observable correction or a long-time error certificate.')


if __name__ == '__main__':
    print(json.dumps([evaluate(quanta=k) for k in range(4)], indent=2))
