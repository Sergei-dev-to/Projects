"""Native classical mixed strain/signal response, not quantum records.

All preparations evolve under the same matrix Hamiltonian. The unstrained
sphere is classical and stationary; the strain is not held fixed in time.
"""

import json
import numpy as np
from scipy.integrate import solve_ivp

from fuzzy_sphere_physical_modes import (physical_modes, gradient, hessian_action,
    inner, potential, comm)
from fuzzy_sphere_receiver_admission import block_smearing, shape_gradient, shape_hessian


def setup(n=6, strain=(2, 3), emitter=(0, 1), receiver=(4, 5), kappa=1.):
    groups = [tuple(g) for g in (strain, emitter, receiver)]
    if any(len(g) < 2 or len(set(g)) != len(g) or min(g) < 0 or max(g) >= n for g in groups):
        raise ValueError('Require valid groups of at least two distinct indices.')
    if any(set(groups[i]) & set(groups[j]) for i in range(3) for j in range(i)):
        raise ValueError('Require disjoint strain, emitter and receiver groups.')
    x = physical_modes(n, kappa=kappa, alpha=kappa)['background']
    u, v = np.zeros_like(x), np.zeros_like(x)
    u[2] = block_smearing(x[2], strain)
    v[0] = block_smearing(x[2], emitter)
    return dict(n=n, x=x, alpha=kappa, strain=groups[0], emitter=groups[1],
                receiver=groups[2], u=u, v=v)


def observable(x, receiver):
    return float(np.trace(block_smearing(x[2], receiver) @ x[0]).real)


def initial_position(m, epsilon, eta):
    # This is the exact local eigenvalue-dilation flow while ordering is unchanged.
    x = m['x'].copy()
    x[2] += np.expm1(epsilon)*m['u'][2]
    x[0] += eta*block_smearing(x[2], m['emitter'])
    return x


def trajectory(m, epsilon=0., eta=0., times=(0., .1, .2, .4, .6), rtol=1e-10):
    n = m['n']
    initial = np.asarray([initial_position(m, epsilon, eta), np.zeros_like(m['x'])])
    def rhs(t, y):
        x, velocity = y.reshape(2, 3, n, n)
        return np.asarray([velocity, -gradient(x, m['alpha'])]).reshape(-1)
    sol = solve_ivp(rhs, (0., max(times)), initial.reshape(-1), t_eval=times,
                    rtol=rtol, atol=rtol*.01)
    if not sol.success:
        raise RuntimeError(sol.message)
    states = sol.y.T.reshape(-1, 2, 3, n, n)
    energies, gauss, gaps = [], [], []
    for x, velocity in states:
        energies.append(inner(velocity, velocity)/2+potential(x, m['alpha']))
        gauss.append(np.linalg.norm(sum(comm(a, b) for a, b in zip(x, velocity))))
        gaps.append(np.min(np.diff(np.linalg.eigvalsh(x[2]))))
    return dict(readout=np.asarray([observable(x, m['receiver']) for x in states[:, 0]]),
                max_energy_drift=float(max(abs(np.asarray(energies)-energies[0]))),
                max_gauss_residual=float(max(gauss)), minimum_axis_gap=float(min(gaps)))


def finite_mixed(m, epsilon=.002, eta=.002, times=(0., .1, .2, .4, .6), rtol=1e-10):
    results = {(a, b): trajectory(m, a*epsilon, b*eta, times, rtol)
               for a in (-1, 1) for b in (-1, 1)}
    mixed = sum(a*b*r['readout'] for (a, b), r in results.items())/(4*epsilon*eta)
    return dict(times=list(times), mixed=mixed.tolist(),
                max_energy_drift=max(r['max_energy_drift'] for r in results.values()),
                max_gauss_residual=max(r['max_gauss_residual'] for r in results.values()),
                minimum_axis_gap=min(r['minimum_axis_gap'] for r in results.values()))


def variational(m, times=(0., .1, .2, .4, .6), readout_step=None, rtol=1e-10):
    n, x, alpha = m['n'], m['x'], m['alpha']
    initial = np.zeros((6, 3, n, n), complex)
    initial[0], initial[1] = m['u'], m['v']
    def rhs(t, state):
        u, v, w, udot, vdot, wdot = state.reshape(6, 3, n, n)
        # Hessian dependence on X is quadratic, making this central difference exact.
        force_mixed = (hessian_action(x+u, v, alpha)-hessian_action(x-u, v, alpha))/2
        return np.asarray([udot, vdot, wdot, -hessian_action(x, u, alpha),
            -hessian_action(x, v, alpha), -hessian_action(x, w, alpha)-force_mixed]).reshape(-1)
    sol = solve_ivp(rhs, (0., max(times)), initial.reshape(-1), t_eval=times,
                    rtol=rtol, atol=rtol*.01)
    if not sol.success:
        raise RuntimeError(sol.message)
    derivative = shape_gradient(x, m['receiver'])
    dynamic, readout = [], []
    for u, v, w, *_ in sol.y.T.reshape(-1, 6, 3, n, n):
        dynamic.append(inner(derivative, w))
        if readout_step is None:
            readout.append(shape_hessian(x, u, v, m['receiver']))
        else:
            mixed_derivative = (shape_gradient(x+readout_step*u, m['receiver'])
                                -shape_gradient(x-readout_step*u, m['receiver']))/(2*readout_step)
            readout.append(inner(mixed_derivative, v))
    return dict(times=list(times), mixed=(np.asarray(dynamic)+readout).tolist(),
                dynamical_term=dynamic, nonlinear_readout_term=readout,
                interpretation='Second variational classical response; no quantum or novelty claim.')


def taylor(m, order=8):
    x, alpha = m['x'], m['alpha']
    zero = np.zeros_like(x)
    u, v, w = [m['u']], [m['v']], [zero]
    for j in range(1, order//2+1):
        denominator = (2*j)*(2*j-1)
        forcing = sum((hessian_action(x+u[a], v[j-1-a], alpha)
                       -hessian_action(x-u[a], v[j-1-a], alpha))/2 for a in range(j))
        w.append((-hessian_action(x, w[-1], alpha)-forcing)/denominator)
        u.append(-hessian_action(x, u[-1], alpha)/denominator)
        v.append(-hessian_action(x, v[-1], alpha)/denominator)
    derivative = shape_gradient(x, m['receiver'])
    results = []
    for j in range(order//2+1):
        dynamic = inner(derivative, w[j])
        readout = sum(shape_hessian(x, u[a], v[j-a], m['receiver']) for a in range(j+1))
        results.append(dict(power=2*j, dynamical=dynamic, readout=readout, total=dynamic+readout))
    return results


if __name__ == '__main__':
    m = setup()
    print(json.dumps(dict(variational=variational(m), finite_mixed=finite_mixed(m)), indent=2))
