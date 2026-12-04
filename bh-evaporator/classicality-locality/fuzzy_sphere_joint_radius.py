"""Quantum radius plus all nonradial quadratic multiplets of a fuzzy sphere.

This is the leading local Hamiltonian, NOT the full matrix theory: nonlinear
potential, metric and quantum-measure corrections are checked separately.
No classical source trajectory or independent meter is prescribed.
"""

import argparse
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

from fuzzy_sphere_force_kernel import mode_data
from fuzzy_sphere_isolated_branch import boundaries
from matrix_joint_singlet import occupations
from matrix_quantum_radius import kinetic


def pair_operators(states, shell, degeneracy):
    index = {state: i for i, state in enumerate(states)}
    k0 = sparse.diags([state[shell]+degeneracy/4 for state in states], format='csr')
    rows, cols, values = [], [], []
    for col, state in enumerate(states):
        target = list(state)
        target[shell] += 1
        target = tuple(target)
        if target in index:
            rows.append(index[target])
            cols.append(col)
            values.append(np.sqrt((state[shell]+1)*(state[shell]+degeneracy/2)))
    raising = sparse.csr_matrix((values, (rows, cols)), shape=(len(states), len(states)))
    return k0, raising, raising.T


def build(n=3, alpha_scaled=3., points=96, cutoff=3, separation=.06,
          width=None, lower=.65, upper=1.35):
    if n < 2 or cutoff < 1 or points < 16 or not 0 < lower < 1 < upper:
        raise ValueError('Invalid matrix size, cutoff, grid or domain.')
    alpha = alpha_scaled*n**(-1/3)
    center = boundaries(alpha_scaled)['ground_kappa']*n**(-1/3)
    mass = n*n*(n*n-1)/4
    radial_omega = np.sqrt(2*center*(3*center-2*alpha))
    width = 1/np.sqrt(2*mass*radial_omega) if width is None else width
    if width <= 0 or separation < 0:
        raise ValueError('Require positive width and nonnegative separation.')
    edges = np.linspace(lower*center, upper*center, points+2)
    grid, spacing = edges[1:-1], edges[1]-edges[0]
    mode_data(n, grid[0], alpha)
    rows = mode_data(n, center, alpha)
    states = occupations(len(rows), cutoff)
    dim = len(states)
    ident_b = sparse.eye(dim, format='csr')
    u = mass*(grid**4/2-2*alpha*grid**3/3)
    h = sparse.kron(kinetic(points, spacing, mass)+sparse.diags(u), ident_b, format='csr')
    for shell, row in enumerate(rows):
        ell, sign, degeneracy, lam = row[:4]
        omega0 = np.sqrt(lam)
        if sign == 1:
            lambdas = grid*ell*(grid*(ell-1)+2*alpha)
        else:
            lambdas = grid*(ell+1)*(grid*(ell+2)-2*alpha)
        k0, kp, km = pair_operators(states, shell, degeneracy)
        h += sparse.kron(sparse.eye(points), 2*omega0*k0, format='csr')
        h += sparse.kron(sparse.diags((lambdas-lam)/(2*omega0)), kp+km+2*k0, format='csr')
    vacuum = np.zeros(dim)
    vacuum[states.index((0,)*len(rows))] = 1
    packets = [np.exp(-(grid-center*(1+s*separation))**2/(4*width*width))
               for s in (-1, 1)]
    packets = [p/np.linalg.norm(p) for p in packets]
    initial = np.column_stack([np.kron(p, vacuum) for p in packets]).astype(complex)
    energy_shift = float(np.vdot(initial[:, 0], h @ initial[:, 0]).real)
    return dict(n=n, alpha=alpha, alpha_scaled=alpha_scaled, center=center,
                mass=mass, width=width, grid=grid, states=states, rows=rows,
                h=h.tocsr(), initial=initial, energy_shift=energy_shift,
                cutoff=cutoff, spacing=spacing)


def shell_density(amplitudes, states, shell):
    size = max(s[shell] for s in states)+1
    rest = sorted({s[:shell]+s[shell+1:] for s in states})
    index = {s: i for i, s in enumerate(rest)}
    coefficients = np.zeros((amplitudes.shape[0], len(rest), size), complex)
    for col, s in enumerate(states):
        coefficients[:, index[s[:shell]+s[shell+1:]], s[shell]] = amplitudes[:, col]
    a = coefficients.reshape(-1, size)
    return a.T @ a.conj()


def helstrom_error(rho0, rho1):
    return float(.5-.25*np.sum(abs(np.linalg.eigvalsh(rho0-rho1))))


def evaluate(model, scaled_time=.15):
    time = model['n']**(1/3)*scaled_time
    h = model['h']
    shifted = h-model['energy_shift']*sparse.eye(h.shape[0], format='csr')
    initial = model['initial']
    evolved = expm_multiply(-1j*time*shifted, initial)
    dim, grid = len(model['states']), model['grid']
    amps = [evolved[:, s].reshape(len(grid), dim) for s in (0, 1)]
    densities = [a.T @ a.conj() for a in amps]
    cutoff_mask = np.sum(model['states'], axis=1) == model['cutoff']
    diagnostics = []
    for s, a in enumerate(amps):
        radial = np.sum(abs(a)**2, axis=1)
        mean = radial @ grid
        diagnostics.append(dict(norm=float(np.sum(radial)), radius=float(mean),
            radius_variance=float(radial @ (grid-mean)**2),
            pair_edge=float(np.sum(abs(a[:, cutoff_mask])**2)),
            radial_edge=float(np.sum(radial[:4])+np.sum(radial[-4:])),
            energy_drift=float((np.vdot(evolved[:, s], h @ evolved[:, s])
                               -np.vdot(initial[:, s], h @ initial[:, s])).real)))
    shells = []
    for j, row in enumerate(model['rows']):
        r0, r1 = [shell_density(a, model['states'], j) for a in amps]
        shells.append(dict(ell=int(row[0]), sign=int(row[1]), degeneracy=int(row[2]),
                           error=helstrom_error(r0, r1),
                           pair_number_error=float(.5-.25*np.sum(abs(np.diag(r0-r1))))))
    initial_overlap = np.vdot(initial[:, 0], initial[:, 1])
    return dict(n=model['n'], alpha_scaled=model['alpha_scaled'], cutoff=model['cutoff'],
                points=len(grid), dimension=h.shape[0], scaled_time=scaled_time,
                bath_error=helstrom_error(*densities), shells=shells,
                source_input_error=float((1-np.sqrt(max(0., 1-abs(initial_overlap)**2)))/2),
                overlap_error=float(abs(np.vdot(evolved[:, 0], evolved[:, 1])-initial_overlap)),
                diagnostics=diagnostics)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--n', type=int, default=3)
    parser.add_argument('--cutoff', type=int, default=3)
    parser.add_argument('--points', type=int, default=96)
    parser.add_argument('--time', type=float, default=.15)
    args = parser.parse_args()
    print(json.dumps(evaluate(build(n=args.n, cutoff=args.cutoff, points=args.points), args.time), indent=2))
