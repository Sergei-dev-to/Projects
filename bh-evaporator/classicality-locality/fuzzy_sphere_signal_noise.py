"""Leading native-vacuum noise versus classical mixed transmission.

This is an admission estimate, not a quantum channel or an information bound.
The overlap calibration keeps only the leading Gaussian displacement term.
"""

import json
import numpy as np
from scipy.special import ndtr

from fuzzy_sphere_physical_modes import physical_modes, inner
from fuzzy_sphere_mixed_response import setup, variational
from fuzzy_sphere_receiver_admission import shape_gradient


def vacuum_data(kappa=1., overlap_squared=np.exp(-1)):
    if not 0 < overlap_squared < 1:
        raise ValueError('Require squared overlap strictly between zero and one.')
    m = setup(kappa=kappa)
    n = m['n']
    p = physical_modes(n, kappa=kappa, alpha=kappa)
    values, eigenvectors = np.linalg.eigh(p['physical'])
    def coefficients(a):
        return eigenvectors.T @ p['transverse'].T @ np.asarray([inner(v, a) for v in p['vectors']])
    u, v, g = [coefficients(a) for a in (m['u'], m['v'], shape_gradient(m['x'], m['receiver']))]
    source_precision = n*np.sum(u*u*np.sqrt(values))
    emitter_precision = n*np.sum(v*v*np.sqrt(values))
    receiver_variance = np.sum(g*g/np.sqrt(values))/(2*n)
    logarithm = -np.log(overlap_squared)
    return dict(kappa=kappa, source_precision=float(source_precision),
                emitter_precision=float(emitter_precision), receiver_variance=float(receiver_variance),
                epsilon=float(np.sqrt(logarithm/(2*source_precision))),
                quantum_scaled_eta=float(np.sqrt(logarithm/(2*emitter_precision))),
                leading_squared_source_overlap=overlap_squared)


def estimate(vacuum, base_response, scaled_time, emitter_parameter=None):
    eta = vacuum['quantum_scaled_eta'] if emitter_parameter is None else emitter_parameter
    response = vacuum['kappa']**2*base_response
    snr = abs(vacuum['epsilon']*eta*response)/np.sqrt(vacuum['receiver_variance'])
    return dict(kappa=vacuum['kappa'], scaled_time=scaled_time,
                physical_time=scaled_time/vacuum['kappa'], epsilon=vacuum['epsilon'], eta=float(eta),
                incremental_mean_snr=float(snr), gaussian_error_estimate=float(ndtr(-snr)),
                interpretation='Leading incremental mean readout only; not optimal distinguishability or a validated quantum error bound.')


if __name__ == '__main__':
    times = np.linspace(0., 4., 41)
    result = variational(setup(), times=times)
    best = int(np.argmax(np.abs(result['mixed'])))
    response = result['mixed'][best]
    print(json.dumps(dict(sampled_best_time=float(times[best]), base_response=response,
        estimates=[estimate(vacuum_data(k), response, float(times[best])) for k in (1., 4., 8.)],
        fixed_emitter=[estimate(vacuum_data(k), response, float(times[best]), .03) for k in (1., 4., 8.)]), indent=2))
