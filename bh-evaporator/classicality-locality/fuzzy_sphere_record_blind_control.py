"""Record-identical harmonic control with different spectator propagation.

The added number-conserving operator changes native kinetic/potential form;
this is an underdetermination control, not another native matrix phase.
"""
import json
import numpy as np
from fuzzy_sphere_direct_records import model
from fuzzy_sphere_receiver_admission import shape_gradient


def control(m, strength=2.):
    omega = m['omega']
    embedding = np.diagonal(m['basis'][:, 2], axis1=1, axis2=2).real
    active = embedding @ embedding.T
    spectator = np.eye(len(omega))-active
    gradients = [shape_gradient(m['background'], group) for group in m['receivers']]
    emitter, receiver = [np.einsum('aijk,ikj->a', m['basis'], g).real for g in gradients]
    left = spectator @ (np.sqrt(omega)*emitter)
    right = spectator @ (receiver/np.sqrt(omega))
    v = left/np.linalg.norm(left)+right/np.linalg.norm(right)
    v /= np.linalg.norm(v)
    delta = strength*np.outer(v, v)
    return dict(active=active, delta=delta, h=np.diag(omega)+delta,
                emitter=emitter, receiver=receiver)


def propagator(h, time):
    values, rotation = np.linalg.eigh(h)
    return (rotation*np.exp(-1j*time*values)) @ rotation.T


def compare(time=.2, strength=2., budget=32.):
    m = model()
    c = control(m, strength)
    omega, u = m['omega'], m['source_vector']
    amplitude = np.sqrt(budget/(2*np.sum(omega*u*u)))
    coherent = amplitude*np.sqrt(omega/2)*u
    baseline = np.diag(np.exp(-1j*omega*time))
    changed = propagator(c['h'], time)
    response = lambda evolution: float((c['receiver']/np.sqrt(omega)) @ evolution.real @ (np.sqrt(omega)*c['emitter']))
    return dict(n=m['n'], time=time, strength=strength,
        active_modes=int(round(np.trace(c['active']))),
        spectator_modes=len(omega)-int(round(np.trace(c['active']))),
        active_annihilation_error=float(np.linalg.norm(c['delta'] @ c['active'])),
        active_invariance_error=float(np.linalg.norm(np.diag(omega) @ c['active']-c['active'] @ np.diag(omega))),
        evolved_coherent_difference=float(np.linalg.norm((changed-baseline) @ coherent)),
        baseline_transverse_response=response(baseline), changed_transverse_response=response(changed),
        minimum_frequency=float(np.linalg.eigvalsh(c['h'])[0]),
        interpretation='Both Hamiltonians preserve the same vacuum and both full coherent branch states, hence cats and all unperturbed records. Spectator probe response differs. Not native fixed-kinetic dynamics.')


if __name__ == '__main__':
    print(json.dumps([compare(t) for t in (.2, .6, 1.)], indent=2))
