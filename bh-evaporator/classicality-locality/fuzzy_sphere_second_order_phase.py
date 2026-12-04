"""Native k2 phase readout at fixed fast time, through order h.

The reduced oscillator calculation is justified only for this perturbative
coefficient. It is not an exact native two-mode quantum truncation.
"""
import json
from functools import lru_cache
from math import factorial
import numpy as np
from scipy.sparse import bmat, csr_matrix, diags, eye, kron
from scipy.sparse.linalg import expm_multiply
from fuzzy_sphere_occupied_vertex import occupied
from fuzzy_sphere_occupied_access import prepared_probe


@lru_cache(maxsize=4)
def coefficients(polarization='minus'):
    result = occupied(3, 2)
    data, high = result['blocks']['data'], result['high']
    v = prepared_probe(result, polarization)[0].real
    cubic, quartic = data['tensor'], result['blocks']['tensors']['potential']
    bmatrix, cmatrix = cubic[0][np.ix_(high, high)]/2, quartic[0, 0][np.ix_(high, high)]/4
    b, c = float(v @ bmatrix @ v), float(v @ cmatrix @ v)
    # Removing the selected vacuum and adding the other probe's half quantum cancel.
    beta = float(sum(cubic[0, i, i]/(4*data['omega'][i]) for i in range(1, len(data['omega']))))
    checks = dict(radial_metric=float(np.linalg.norm(data['db'][0])+np.linalg.norm(data['db'][:, 0])),
        two_radial_one_other=float(np.linalg.norm(cubic[0, 0, 1:])),
        low_high_radial_mixing=float(np.linalg.norm(cubic[0, 1:6][:, high])),
        cubic_probe_eigen_residual=float(np.linalg.norm(bmatrix @ v-b*v)),
        quartic_probe_eigen_residual=float(np.linalg.norm(cmatrix @ v-c*v)))
    if max(checks.values()) > 1e-10:
        raise ValueError('Native tensor conditions for the coefficient reduction fail.')
    return dict(omega=float(data['omega'][0]), probe_omega=float(data['omega'][high[0]]),
        a=float(cubic[0, 0, 0]/6), b=b, c=c, beta=beta, tensor_checks=checks)


def oscillator(size, frequency):
    annihilation = diags(np.sqrt(np.arange(1, size)), 1, shape=(size, size), format='csr')
    q = (annihilation+annihilation.T)/np.sqrt(2*frequency)
    return q, diags(frequency*np.arange(size), format='csr')


def operators(polarization='minus', source_size=9, probe_size=6,
              explicit_spectator=False, source_quartic=0., quartic_scale=1., cubic_scale=1.):
    p = coefficients(polarization)
    r, hs = oscillator(source_size, p['omega'])
    q, hp = oscillator(probe_size, p['probe_omega'])
    source_i, probe_i = eye(source_size, format='csr'), eye(probe_size, format='csr')
    h0 = kron(hs, probe_i)+kron(source_i, hp)
    h1 = kron(p['a']*(r @ r @ r)+p['beta']*r, probe_i)+p['b']*kron(r, q @ q)
    h2 = p['c']*kron(r @ r, q @ q)+source_quartic*kron(r @ r @ r @ r, probe_i)
    dimensions = (source_size, probe_size)
    if explicit_spectator:
        # Keep the second prepared probe quantum mechanically, subtracting its mean from beta.
        h0 = kron(h0, probe_i)+kron(eye(source_size*probe_size), hp)
        h1 = kron(h1, probe_i)+p['b']*kron(kron(r, probe_i), q @ q-probe_i/p['probe_omega'])
        h2 = kron(h2, probe_i)+p['c']*kron(kron(r @ r, probe_i), q @ q)
        dimensions += (probe_size,)
    return tuple(csr_matrix(h) for h in (h0, cubic_scale*h1, quartic_scale*h2)), dimensions


def initial(dimensions, sign, quanta=2):
    source = np.zeros(dimensions[0], complex)
    source[0], source[quanta] = 1/np.sqrt(2), sign/np.sqrt(2)
    probe = np.zeros(dimensions[1], complex)
    probe[:2] = 1/np.sqrt(2)
    state = np.kron(source, probe)
    if len(dimensions) == 3:
        state = np.kron(state, probe)
    return state


def dyson_vectors(hamiltonians, state, time):
    h0, h1, h2 = hamiltonians
    size = len(state)
    generator = -1j*time*bmat([[h0, None, None], [h1, h0, None], [h2, h1, h0]], format='csr')
    vector = np.zeros(3*size, complex)
    vector[:size] = state
    return expm_multiply(generator, vector, traceA=generator.diagonal().sum()).reshape(3, size)


def receiver_matrix(state, dimensions):
    array = state.reshape(dimensions)
    return np.moveaxis(array, 1, 0).reshape(dimensions[1], -1)


def phase_coefficient(time=1., polarization='minus', quanta=2, **options):
    hamiltonians, dimensions = operators(polarization, **options)
    if quanta < 2 or dimensions[0] < quanta+7 or dimensions[1] < 6:
        raise ValueError('Require k>=2 and enough states for both cubic actions: source>=k+7, probe>=6.')
    densities, first = [], []
    for sign in (1, -1):
        waves = dyson_vectors(hamiltonians, initial(dimensions, sign, quanta), time)
        u, v, w = [receiver_matrix(wave, dimensions) for wave in waves]
        densities.append(w @ u.conj().T+u @ w.conj().T+v @ v.conj().T)
        first.append(v @ u.conj().T+u @ v.conj().T)
    difference = densities[0]-densities[1]
    return dict(fast_time=float(time), polarization=polarization, source_quanta=quanta,
        phase_distance_coefficient=float(np.sum(abs(np.linalg.eigvalsh(difference)))/2),
        number_readout_phase_coefficient=float(np.sum(abs(difference.diagonal()))/2),
        first_order_residual=float(np.linalg.norm(first[0]-first[1])),
        second_order_trace_residual=float(abs(np.trace(difference))),
        coefficients=coefficients(polarization), explicit_spectator=options.get('explicit_spectator', False),
        interpretation='Formal fixed-fast-time individual-probe D_phase=h*coefficient+O(h**1.5). '
        'Includes direct quartic, ordered double-cubic and first-order density cross terms. '
        'Not a finite-h native bound or a slow recording-time expansion.'), difference


def averaged_phase(start=0., stop=20., points=128, polarization='minus'):
    if stop <= start:
        raise ValueError('Require a positive averaging window.')
    nodes, weights = np.polynomial.legendre.leggauss(points)
    times = (start+stop)/2+(stop-start)*nodes/2
    density = sum(weight*phase_coefficient(time=float(time), polarization=polarization)[1]/2
                  for time, weight in zip(times, weights))
    return dict(start=start, stop=stop, points=points,
        averaged_phase_distance_coefficient=float(np.sum(abs(np.linalg.eigvalsh(density)))/2),
        averaged_number_readout_coefficient=float(np.sum(abs(density.diagonal()))/2),
        trace_residual=float(abs(np.trace(density))),
        interpretation='Uniform unknown readout time: average density difference BEFORE trace norm. '
        'Fixed-fast-window coefficient of h, not a slow-time or h-dependent-window limit.'), density


def classical_moment_control(time=1., polarization='minus', source_size=24):
    """Four positive-weight coherent states match each cat's first two moments."""
    hamiltonians, dimensions = operators(polarization, source_size=source_size)
    probe = np.zeros(dimensions[1], complex)
    probe[:2] = 1/np.sqrt(2)
    densities, diagnostics = [], []
    annihilation = diags(np.sqrt(np.arange(1, source_size)), 1, shape=(source_size, source_size), format='csr')
    for sign in (1, -1):
        x, y = np.sqrt((1+sign/np.sqrt(2))/2), np.sqrt((1-sign/np.sqrt(2))/2)
        density = np.zeros((dimensions[1],)*2, complex)
        source_density = np.zeros((source_size,)*2, complex)
        for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            alpha = sx*x+1j*sy*y
            source = np.array([np.exp(-abs(alpha)**2/2)*alpha**k/np.sqrt(float(factorial(k)))
                               for k in range(source_size)])
            source_density += np.outer(source, source.conj())/4
            waves = dyson_vectors(hamiltonians, np.kron(source, probe), time)
            u, v, w = [receiver_matrix(wave, dimensions) for wave in waves]
            density += (w @ u.conj().T+u @ w.conj().T+v @ v.conj().T)/4
        densities.append(density)
        diagnostics.append(dict(trace=float(np.trace(source_density).real),
            annihilation_mean_abs=float(abs(np.trace(annihilation @ source_density))),
            mean_number=float(np.trace(annihilation.T @ annihilation @ source_density).real),
            anomalous_second_moment=float(np.trace(annihilation @ annihilation @ source_density).real)))
    difference = densities[0]-densities[1]
    _, cat_difference = phase_coefficient(time=time, polarization=polarization)
    return dict(fast_time=time, source_size=source_size, mixture_weights=[.25]*4,
        source_moments=diagnostics, density_difference_from_cat=float(np.linalg.norm(difference-cat_difference)),
        phase_distance_coefficient=float(np.sum(abs(np.linalg.eigvalsh(difference)))/2),
        interpretation='Positive mixtures of four coherent states reproduce the cat contrast through order h. '
        'The input ensembles are not orthogonal or equal-resource discrimination substitutes; this is a '
        'moment-sensitivity control, not equivalence of the full states or all later dynamics.'), difference


def finite_h_check(h=1e-4, time=1., polarization='minus'):
    hamiltonians, dimensions = operators(polarization)
    total = hamiltonians[0]+np.sqrt(h)*hamiltonians[1]+h*hamiltonians[2]
    generator = -1j*time*total
    densities = []
    for sign in (1, -1):
        wave = expm_multiply(generator, initial(dimensions, sign), traceA=generator.diagonal().sum())
        matrix = receiver_matrix(wave, dimensions)
        densities.append(matrix @ matrix.conj().T)
    distance = np.sum(abs(np.linalg.eigvalsh(densities[0]-densities[1])))/2
    return dict(h=h, fast_time=time, reduced_polynomial_distance=float(distance), distance_over_h=float(distance/h),
        interpretation='Internal derivative check in the reduced finite polynomial model, not full native finite-h evolution.')


if __name__ == '__main__':
    print(json.dumps([phase_coefficient(time=t)[0] for t in (.5, 1., 2.)], indent=2))
