"""All-physical leading cubic corrector about the unstrained harmonic sphere.

This is not the complete corrected native wavefunction or residual budget.
"""
import json
from itertools import combinations_with_replacement
from math import factorial
import numpy as np
from fuzzy_sphere_physical_modes import physical_modes
from fuzzy_sphere_receiver_covariance import batch_hessian


def full_cubic(n):
    model = physical_modes(n)
    values, rotation = np.linalg.eigh(model['physical'])
    if np.min(values) <= 0:
        raise ValueError('Require a stable harmonic reference.')
    modes = model['transverse'] @ rotation
    basis = np.einsum('da,dijk->aijk', modes, model['vectors'])
    tensor = np.empty((len(values),)*3)
    for j, direction in enumerate(basis):
        derivative = (batch_hessian(model['background']+direction, basis, 1.)
                      -batch_hessian(model['background']-direction, basis, 1.))/2
        tensor[:, j, :] = np.einsum('aijk,bikj->ab', basis, derivative).real
    return dict(n=n, omega=np.sqrt(values), tensor=tensor, basis=basis,
                background=model['background'], radial_mode=modes.T @ model['radial'])


def radial_tadpole_amplitude(n):
    """Derivative of physical zero-point energy, in the normalized radial mode."""
    derivative = .5*sum((4*l**3+6*l*l-1)/np.sqrt(l*(l+1)) for l in range(1, n))
    radial_norm = np.sqrt(n*(n*n-1)/4)
    return derivative/(radial_norm*np.sqrt(2*np.sqrt(2)))


def radial_recentering(n, time, h):
    """Leading common quantum-force shift in Y,P; original initial centers unchanged."""
    omega = np.sqrt(2)
    force = np.sqrt(2*omega)*radial_tadpole_amplitude(n)
    position = -h*force*(1-np.cos(omega*time))/omega**2
    momentum = -h*force*np.sin(omega*time)/omega
    return dict(position=float(position), momentum=float(momentum),
                radius_parameter_shift=float(position/np.sqrt(n*(n*n-1)/4)))


def cubic_vacuum_action(tensor, omega):
    """Normalized one/three-quantum Fock amplitudes of T_ijk q_i q_j q_k/6."""
    omega = np.asarray(omega)
    denominator = 6*np.sqrt(8*np.einsum('i,j,k->ijk', omega, omega, omega))
    normal = tensor/denominator
    indices = [(i,) for i in range(len(omega))]
    amplitudes = list(3*np.einsum('iij->j', normal))
    for triple in combinations_with_replacement(range(len(omega)), 3):
        counts = np.unique(triple, return_counts=True)[1]
        multiplier = 6/np.sqrt(np.prod([factorial(int(c)) for c in counts]))
        amplitudes.append(multiplier*normal[triple])
        indices.append(triple)
    return dict(indices=indices, amplitudes=np.asarray(amplitudes),
                frequencies=np.asarray([sum(omega[i] for i in index) for index in indices]))


def amplitudes_at(action, time):
    return action['amplitudes']*np.expm1(-1j*time*action['frequencies'])/action['frequencies']


def summarize(n=3, times=(0., .2, .6, 1., 2.6)):
    data = full_cubic(n)
    action = cubic_vacuum_action(data['tensor'], data['omega'])
    p = len(data['omega'])
    c3 = float(np.linalg.norm(action['amplitudes']))
    return dict(n=n, physical_modes=p, represented_fock_states=len(action['indices']),
        tensor_symmetry_error=float(max(np.max(abs(data['tensor']-data['tensor'].transpose(order)))
                                        for order in ((1, 0, 2), (0, 2, 1)))),
        cubic_vacuum_action_norm=c3,
        single_excitation_action_norm=float(np.linalg.norm(action['amplitudes'][:p])),
        nonradial_single_action_norm=float(np.linalg.norm(action['amplitudes'][:p]-
            data['radial_mode']*radial_tadpole_amplitude(n))),
        triple_excitation_action_norm=float(np.linalg.norm(action['amplitudes'][p:])),
        samples=[dict(time=float(t), corrector_norm=float(np.linalg.norm(amplitudes_at(action, t))),
                      triple_corrector_norm=float(np.linalg.norm(amplitudes_at(action, t)[p:])),
                      short_time_norm_bound=abs(t)*c3) for t in times],
        interpretation='Leading all-physical potential cubic corrector only; no complete native residual or even-effect error bound.')


if __name__ == '__main__':
    print(json.dumps([summarize(n) for n in (2, 3, 6)], indent=2))
