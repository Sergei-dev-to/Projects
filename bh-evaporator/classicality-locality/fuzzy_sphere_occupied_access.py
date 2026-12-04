"""One occupied native mode probe: label, phase and source disturbance.

Leading resonant effective dynamics, not native slow-time error admission
or multiple spatially independent classical records.
"""
import json
import numpy as np
from scipy.linalg import expm
from fuzzy_sphere_occupied_vertex import occupied, second_quantize


def distance(a, b):
    return float(np.sum(abs(np.linalg.eigvalsh(a-b)))/2)


def prepared_probe(result, polarization='minus', axis_index=2):
    if polarization not in ('plus', 'minus'):
        raise ValueError('Require a plus or minus probe polarization.')
    high, blocks = result['high'], result['blocks']
    count = len(high)
    values, vectors = np.linalg.eigh(result['vertex'][:count, :count])
    phase_coefficient = values[-1] if polarization == 'plus' else values[0]
    selected = abs(values-phase_coefficient) < 1e-8
    # A fixed relational preparation, not an arbitrary degenerate eigenvector:
    # project grad Tr(X3^3)/3 into the requested band and polarization.
    data = blocks['data']
    direction = np.zeros_like(data['background'])
    axis = data['background'][axis_index]
    n = data['n']
    direction[axis_index] = axis @ axis-np.trace(axis @ axis)/n*np.eye(n)
    vector = np.einsum('aijk,ikj->a', data['basis'][high], direction).real
    probe = vectors[:, selected] @ (vectors[:, selected].conj().T @ vector)
    if np.linalg.norm(probe) < 1e-10:
        raise ValueError('This polynomial preparation has no component in the requested band/polarization.')
    probe /= np.linalg.norm(probe)
    return probe, float(phase_coefficient)


def evaluate(n=3, ell=2, polarization='minus', time=None, phase_only=False):
    result = occupied(n, ell)
    high, blocks = result['high'], result['blocks']
    count = len(high)
    probe, phase_coefficient = prepared_probe(result, polarization)
    if time is None:
        time = np.pi/abs(phase_coefficient)
    one_body = blocks['data']['inertia']*blocks['one_body']
    low, upper = one_body[:6, :6], one_body[np.ix_(high, high)]
    interaction = result['effective']
    if phase_only:
        interaction = second_quantize(one_body, result['states'])
        interaction[:count, :count] += result['vertex'][:count, :count]
    initial = np.zeros((6, count), complex)
    initial[0] = probe
    joint = (expm(-1j*time*interaction) @ initial.reshape(-1)).reshape(6, count)
    # The first source row denotes vacuum; the next six denote its l1 modes.
    zero, one = np.zeros((7, count+1), complex), np.zeros((7, count+1), complex)
    zero[0, 0], zero[0, 1:] = 1/np.sqrt(2), expm(-1j*time*upper) @ probe/np.sqrt(2)
    one[1:, 0] = expm(-1j*time*low)[:, 0]/np.sqrt(2)
    one[1:, 1:] = joint/np.sqrt(2)
    receiver = lambda state: state.T @ state.conj()
    rho0, rho1 = receiver(zero), receiver(one)
    source = one @ one.conj().T
    reference = np.zeros_like(source)
    reference[1, 1] = 1
    cats = [receiver((zero+sign*one)/np.sqrt(2)) for sign in (1, -1)]

    def selected_mode(density):
        probability = np.vdot(probe, density[1:, 1:] @ probe)
        coherence = density[0, 1:] @ probe
        return np.asarray([[np.trace(density)-probability, coherence], [coherence.conjugate(), probability]])

    label = distance(rho0, rho1)
    return dict(n=n, ell=ell, polarization=polarization, time=float(time), phase_only=phase_only,
        phase_coefficient=float(phase_coefficient), label_error=float(np.clip((1-label)/2, 0., .5)),
        selected_mode_label_error=float(np.clip((1-distance(selected_mode(rho0), selected_mode(rho1)))/2, 0., .5)),
        phase_guessing_advantage=distance(*cats)/2,
        radial_population_loss=float(np.clip(1-source[1, 1].real, 0., 1.)), source_trace_distance=distance(source, reference),
        initial_probe_occupation=.5, initial_probe_energy=float(np.sqrt(ell*(ell+1))/2),
        branch_overlap=float(abs(np.vdot(zero, one))),
        maximum_norm_error=float(max(abs(np.vdot(state, state)-1) for state in (zero, one))),
        interpretation='Vacuum-versus-one-radial-quantum source, identical vacuum/one-probe superposition. '
        'Whole-band and selected-oscillator readouts are reported separately. Polynomial-gradient '
        'preparation projected to polarization. Leading native effective dynamics; no spatial redundancy or '
        'finite-h preparation/observable dressing and remainder bound.')


if __name__ == '__main__':
    print(json.dumps([evaluate(polarization=p, phase_only=control)
                      for p in ('plus', 'minus') for control in (False, True)], indent=2))
