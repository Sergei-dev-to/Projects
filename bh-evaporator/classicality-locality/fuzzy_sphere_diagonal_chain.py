"""Exact diagonal-sector harmonic-chain control, not a non-geometric matrix phase."""
import json
import numpy as np
from fuzzy_sphere_direct_records import model
from fuzzy_sphere_block_receivers import report, block_map


def stiffness(n):
    links = np.arange(1, n)*(n-np.arange(1, n))
    matrix = np.zeros((n, n))
    for i, weight in enumerate(links):
        matrix[i:i+2, i:i+2] += weight*np.asarray([[1., -1.], [-1., 1.]])
    return matrix


def chain_model(n=6, source=(2, 3)):
    values, rotation = np.linalg.eigh(stiffness(n))
    omega, rotation = np.sqrt(values[1:]), rotation[:, 1:]
    u = np.zeros(n)
    u[list(source)] = np.asarray(source)-np.mean(source)
    return dict(n=n, omega=omega, rotation=rotation,
        source_vector=rotation.T @ u,
        covariance=np.diag(np.concatenate((1/omega, omega)))/2)


def receiver_map(chain, indices, include_trace=True):
    n = chain['n']
    difference = np.zeros(n)
    difference[list(indices)] = np.asarray(indices)-np.mean(indices)
    vectors = [difference]
    if include_trace:
        center = np.full(n, -len(indices)/n)
        center[list(indices)] += 1.
        vectors.append(center)
    g = np.asarray(vectors) @ chain['rotation']
    dual = np.linalg.solve(g @ g.T, g)
    zero = np.zeros_like(g)
    return np.block([[g, zero], [zero, dual]])


def displacement(m, time, budget):
    omega, u = m['omega'], m['source_vector']
    amplitude = np.sqrt(budget/(2*np.sum(omega*u*u)))
    return amplitude*np.concatenate((np.cos(omega*time)*u, -omega*np.sin(omega*time)*u))


def compare(n=6, time=1., budget=32.):
    native = model(n)
    chain = chain_model(n, native['source'])
    embedding = np.diagonal(native['basis'][:, 2], axis1=1, axis2=2).real
    residual = native['omega'][:, None]**2*embedding-embedding @ stiffness(n)
    pairs = []
    for group in native['receivers']:
        full = report(native, block_map(native, group, True), displacement(native, time, budget), np.exp(-budget/2))
        reduced = report(chain, receiver_map(chain, group), displacement(chain, time, budget), np.exp(-budget/2))
        pairs.append(dict(group=list(group), matrix=full, chain=reduced))
    return dict(n=n, time=time, budget=budget,
        invariant_sector_residual=float(np.linalg.norm(residual)),
        trace_projector_error=float(np.linalg.norm(embedding.T @ embedding-(np.eye(n)-np.ones((n, n))/n))),
        receivers=pairs,
        interpretation='Exact leading diagonal-sector equivalence with a center-of-mass-constrained weighted chain. Not full nonlinear dynamics, loss of locality, or a native non-geometric phase.')


if __name__ == '__main__':
    print(json.dumps(compare(), indent=2))
