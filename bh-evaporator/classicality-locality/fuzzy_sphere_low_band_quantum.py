"""Leading degenerate quantum block, with all native virtual cubic modes.

H=H2+sqrt(h) H3+h H4+... in trace-orthonormal coordinates. The two-quantum
ell-one block is effective perturbation theory, not an invariant full space.
Identity energy shifts are irrelevant here and are not fully retained.
"""
import json
from collections import defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb, factorial, sqrt
import numpy as np
import sympy as sp
from scipy.linalg import expm
from fuzzy_sphere_full_low_band import calculate, symmetric_basis
from fuzzy_sphere_physical_modes import physical_modes
from fuzzy_sphere_receiver_covariance import batch_hessian
from fuzzy_sphere_quantum_chart import chart, geometry, sphere_point


def occupations(modes=6, count=2):
    states = []
    for indices in combinations_with_replacement(range(modes), count):
        state = [0]*modes
        for index in indices:
            state[index] += 1
        states.append(tuple(state))
    return states


def normal_action(state, annihilations, creations):
    state, value = list(state), 1.
    for i, (a, c) in enumerate(zip(annihilations, creations)):
        if a > state[i]:
            return None, 0.
        value *= sqrt(factorial(state[i])/factorial(state[i]-a))
        state[i] -= a
        value *= sqrt(factorial(state[i]+c)/factorial(state[i]))
        state[i] += c
    return tuple(state), value


def weyl_matrix(expression, z, bars, states):
    lookup = {state: i for i, state in enumerate(states)}
    matrix = np.zeros((len(states), len(states)), complex)
    for powers, coefficient in sp.Poly(expression, *z, *bars).terms():
        p, q = powers[:len(z)], powers[len(z):]
        if sum(p) != sum(q):
            continue
        for contractions in product(*(range(min(a, b)+1) for a, b in zip(p, q))):
            factor = complex(coefficient)
            for a, b, k in zip(p, q, contractions):
                factor *= comb(a, k)*comb(b, k)*factorial(k)/2**k
            annihilations = [a-k for a, k in zip(p, contractions)]
            creations = [b-k for b, k in zip(q, contractions)]
            for column, state in enumerate(states):
                target, amplitude = normal_action(state, annihilations, creations)
                if target in lookup:
                    matrix[lookup[target], column] += factor*amplitude
    return matrix


def native_data(n):
    native = physical_modes(n)
    eigenvalues, rotation = np.linalg.eigh(native['physical'])
    high = eigenvalues > 2.000001
    high_basis = np.einsum('da,dijk->aijk', native['transverse'] @ rotation[:, high], native['vectors'])
    inertia = np.trace(native['background'][0] @ native['background'][0]).real
    symmetric = np.asarray(symmetric_basis(), float)
    low_basis = np.einsum('aij,jkl->aikl', symmetric, native['background'])/sqrt(inertia)
    basis = np.concatenate((low_basis, high_basis))
    omega = np.sqrt(np.concatenate((np.full(6, 2.), eigenvalues[high])))
    tensor = np.zeros((len(basis),)*3)
    for i, direction in enumerate(basis):
        derivative = (batch_hessian(native['background']+direction, basis, 1.)
                      -batch_hessian(native['background']-direction, basis, 1.))/2
        tensor[:, i, :] = np.einsum('aijk,bikj->ab', basis, derivative).real
    c = chart(n)
    transform = np.einsum('aijk,bikj->ab', c['matrices'], basis).real
    db = np.einsum('ca,di,cdg->aig', transform, transform, c['b_derivatives'])
    inverse = np.linalg.inv(geometry(c, sphere_point(c, 1.))['fp'])
    return dict(n=n, inertia=inertia, basis=basis, omega=omega, tensor=tensor,
                db=db, gauge_gram=inverse @ inverse.T, background=native['background'])


def cubic_action(state, data):
    omega, tensor = data['omega'], data['tensor']
    output = defaultdict(float)
    for triple in combinations_with_replacement(range(len(omega)), 3):
        counts = {i: triple.count(i) for i in set(triple)}
        coefficient = tensor[triple]/np.prod([factorial(count) for count in counts.values()])
        if coefficient == 0:
            continue
        terms = {state: coefficient}
        for i in triple:
            updated = defaultdict(float)
            for current, value in terms.items():
                raised = list(current)
                raised[i] += 1
                updated[tuple(raised)] += value*sqrt((current[i]+1)/(2*omega[i]))
                if current[i]:
                    lowered = list(current)
                    lowered[i] -= 1
                    updated[tuple(lowered)] += value*sqrt(current[i]/(2*omega[i]))
            terms = updated
        for target, value in terms.items():
            output[target] += value
    return output


def cubic_effective(states, data):
    columns = [cubic_action(state+(0,)*(len(data['omega'])-6), data) for state in states]
    targets = sorted(set().union(*(set(column) for column in columns)))
    matrix = np.asarray([[column.get(target, 0.) for column in columns] for target in targets])
    detuning = 2*sqrt(2)-np.asarray(targets) @ data['omega']
    if np.min(abs(detuning)) < 1e-10:
        raise ValueError('Unexpected cubic resonance in the virtual block.')
    return (matrix.T/detuning) @ matrix, dict(virtual_states=len(targets), minimum_detuning=float(np.min(abs(detuning))))


def high_vacuum_quadratic(data):
    """Partial high-mode Wigner-vacuum expectation of the native quartic symbol."""
    basis, db, gram, omega = (data[key] for key in ('basis', 'db', 'gauge_gram', 'omega'))
    qq, pp = np.zeros((6, 6)), np.zeros((6, 6))
    for j in range(6, len(basis)):
        action = batch_hessian(basis[j], basis[:6], 0.)
        qq += np.einsum('aijk,bikj->ab', basis[:6], action).real/(2*omega[j])
        pp += db[j, :6] @ gram @ db[j, :6].T/(2*omega[j])
        qq += omega[j]/2*(db[:6, j] @ gram @ db[:6, j].T)
    return qq, pp


@lru_cache(maxsize=4)
def evaluate(n=2):
    data, symbolic, states = native_data(n), calculate(), occupations()
    z, bars = symbolic['z'], symbolic['bars']
    quartic = weyl_matrix(symbolic['bare_quartic']/data['inertia'], z, bars, states)
    qq, pp = high_vacuum_quadratic(data)
    one_body = qq/(2*sqrt(2))+sqrt(2)*pp/2
    quadratic = sum(one_body[i, j]*bars[i]*z[j] for i in range(6) for j in range(6))
    # Constants from the high vacuum and ordering can be dropped on this block.
    quartic += weyl_matrix(quadratic, z, bars, states)
    cubic, diagnostics = cubic_effective(states, data)
    effective = data['inertia']*(quartic+cubic)
    radial = np.zeros(len(states))
    radial[states.index((2, 0, 0, 0, 0, 0))] = 1
    pair = np.zeros(len(states))
    for i in range(1, 6):
        state = [0]*6
        state[i] = 2
        pair[states.index(tuple(state))] = 1/sqrt(5)
    scalar_basis = np.column_stack((radial, pair))
    scalar_block = scalar_basis.T @ effective @ scalar_basis
    scalar_block -= np.trace(scalar_block)/2*np.eye(2)
    leakage = np.linalg.norm(effective @ scalar_basis-scalar_basis @ (scalar_basis.T @ effective @ scalar_basis))
    return dict(n=n, states=states, effective=effective, scalar_block=scalar_block,
        scalar_leakage=float(leakage), hermiticity_error=float(np.linalg.norm(effective-effective.conj().T)),
        data=data, **diagnostics)


def report(n=2):
    result = evaluate(n)
    block = result['scalar_block'].real
    gap, coupling = block[1, 1]-block[0, 0], block[0, 1]
    conversion = float(4*coupling**2/(gap**2+4*coupling**2))
    return dict(n=n, scaled_scalar_block=block.tolist(), gap=float(gap), coupling=float(coupling),
        maximum_effective_conversion=conversion,
        best_collective_shape_error=(1-conversion)/2,
        best_single_shape_error=.5-conversion/10,
        collective_phase_advantage_at_maximum=sqrt(conversion)/2,
        single_phase_advantage_at_maximum=sqrt(conversion/5)/2,
        scalar_leakage=result['scalar_leakage'], hermiticity_error=result['hermiticity_error'],
        virtual_states=result['virtual_states'], minimum_detuning=result['minimum_detuning'],
        interpretation='Leading native degenerate two-quantum scalar block, scaled by N*Tr(L_i^2) '
        'relative to physical energy correction. Identity terms removed. All virtual physical cubic '
        'modes and high-vacuum quartic contractions included. Access formulas concern the effective '
        'vacuum-versus-two-radial-quanta protocol, not native finite-time bounds or regional records.')


def vacuum_access(n=2, time=None):
    """Density-matrix verification for the leading scalar-block protocol.

    Source labels are vacuum and two radial quanta; all five shape modes
    start in their common vacuum. Time is in units of the restored inertia.
    """
    block = evaluate(n)['scalar_block']
    gap = (block[1, 1]-block[0, 0]).real
    coupling = abs(block[0, 1])
    if time is None:
        time = np.pi/np.sqrt(gap*gap+4*coupling*coupling)
    a, b = expm(-1j*time*block)[:, 0]
    # Rows: zero/two radial quanta. Columns: shape vacuum/five pair states.
    zero, two = np.zeros((2, 6), complex), np.zeros((2, 6), complex)
    zero[0, 0], two[1, 0], two[0, 1:] = 1., a, b/sqrt(5)
    shape = lambda state: state.T @ state.conj()
    labels = [shape(state) for state in (zero, two)]
    phases = [shape((zero+sign*two)/sqrt(2)) for sign in (1, -1)]

    def single(density):
        return np.asarray([[np.trace(density)-density[1, 1], density[0, 1]],
                           [density[1, 0], density[1, 1]]])

    distance = lambda pair: float(np.sum(abs(np.linalg.eigvalsh(pair[0]-pair[1])))/2)
    return dict(time=float(time), conversion=float(abs(b)**2),
        collective_label_distance=distance(labels), collective_phase_distance=distance(phases),
        single_label_distance=distance([single(state) for state in labels]),
        single_phase_distance=distance([single(state) for state in phases]),
        interpretation='Exact access in the leading scalar effective block. Mode factors are not '
        'spatial regions; native preparation/observable dressing and finite-time remainder are unbounded.')


if __name__ == '__main__':
    print(json.dumps([report(n) for n in (2, 3)], indent=2))
