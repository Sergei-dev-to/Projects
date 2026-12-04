"""Circle-orbit CTM saddles and their unreduced deformation algebra.

These are constraint-consistent saddle data, not a selected physical state
or a unitary matter model. Auxiliary orbit samples are not memories.
"""

from itertools import combinations_with_replacement, permutations

import numpy as np


def circle_saddle(cutoff=2, smoothing=.5, cosmological=4.):
    if not isinstance(cutoff, int) or cutoff < 1:
        raise ValueError("cutoff must be a positive integer")
    if smoothing < 0 or not np.isfinite(smoothing):
        raise ValueError("smoothing must be finite and nonnegative")
    if cosmological <= 0 or not np.isfinite(cosmological):
        raise ValueError("cosmological must be finite and positive")
    dimension = 2*cutoff+1
    replica_count = (dimension+2)*(dimension+3)//4
    angles = np.arange(replica_count)*2*np.pi/replica_count
    weights = np.exp(-smoothing*(np.arange(1, cutoff+1)/cutoff)**2)
    normalization = np.sqrt(1+2*weights @ weights)
    orbit = np.empty((replica_count, dimension))
    orbit[:, 0] = 1/normalization
    for mode, weight in enumerate(weights, 1):
        orbit[:, 2*mode-1] = np.sqrt(2)*weight*np.cos(mode*angles)/normalization
        orbit[:, 2*mode] = np.sqrt(2)*weight*np.sin(mode*angles)/normalization
    eigenvalue = np.sqrt(cosmological)
    s = 1/normalization
    b = eigenvalue/(2*s)
    a = eigenvalue*(3*s*s-1)/(2*s**3)
    momentum = np.zeros((dimension,)*3)
    momentum[0, 0, 0] = a
    for i in range(1, dimension):
        momentum[0, i, i] = momentum[i, 0, i] = momentum[i, i, 0] = b
    coordinate = np.einsum("ia,ib,ic->abc", orbit, orbit, orbit)/replica_count
    return {"Q": coordinate, "P": momentum, "orbit": orbit, "angles": angles,
            "Lambda": cosmological, "eigenvalue": eigenvalue, "a": a, "b": b,
            "replicas_exact": (dimension+2)*(dimension+3) % 4 == 0}


def deformation(momentum, u, v, cosmological):
    au = np.einsum("abc,a->bc", momentum, u)
    av = np.einsum("abc,a->bc", momentum, v)
    return au @ av-av @ au+2*cosmological*(np.outer(u, v)-np.outer(v, u))


def constraints(coordinate, momentum, cosmological):
    h = (np.einsum("abc,bde,cde->a", momentum, momentum, coordinate)
         - cosmological*np.einsum("abb->a", coordinate))/2
    pq = np.einsum("acd,bcd->ab", momentum, coordinate)
    return h, (pq-pq.T)/4


def symmetrize(tensor):
    return sum(tensor.transpose(order) for order in permutations(range(3)))/6


def gauge_tangent(coordinate, momentum, cosmological):
    """Full classical H/J gauge vectors, flattened in Frobenius metric."""
    dimension = coordinate.shape[0]
    dq, dp = [], []
    pq = np.einsum("jde,kde->jk", momentum, coordinate)
    for lapse in np.eye(dimension):
        a = np.einsum("abc,a->bc", momentum, lapse)
        dq.append(3*symmetrize(np.einsum("i,jk->ijk", lapse, pq)
                               + np.einsum("ic,cjk->ijk", a, coordinate)))
        dp.append(-3*symmetrize(np.einsum("bi,bjk->ijk", a, momentum)
                                - cosmological*np.einsum("i,jk->ijk", lapse,
                                                          np.eye(dimension))))
    for i in range(dimension):
        for j in range(i+1, dimension):
            rotation = np.zeros((dimension, dimension))
            rotation[i, j], rotation[j, i] = 1, -1
            dq.append(3*symmetrize(np.einsum("ib,bjk->ijk", rotation, coordinate)))
            dp.append(3*symmetrize(np.einsum("ib,bjk->ijk", rotation, momentum)))
    return np.stack(dq, axis=-1).reshape(-1, len(dq)), np.stack(dp, axis=-1).reshape(-1, len(dp))


def fixed_coordinate_gauge_residual(model, direction, tolerance=1e-10):
    dq, dp = gauge_tangent(model["Q"], model["P"], model["Lambda"])
    _, singular, right = np.linalg.svd(dq, full_matrices=False)
    rank = np.count_nonzero(singular > tolerance*singular[0])
    fixed = dp @ right[rank:].T
    # A zero image of the stabilizer must not be promoted to a gauge
    # direction by amplifying roundoff in a relative-only least squares.
    if not fixed.size:
        return 1.
    left, values, _ = np.linalg.svd(fixed, full_matrices=False)
    active = values > tolerance*max(1., np.linalg.norm(dp, 2))
    vector = direction.ravel()
    projection = left[:, active] @ (left[:, active].T @ vector)
    return np.linalg.norm(vector-projection)/np.linalg.norm(vector)


def symmetric_basis(dimension):
    """Frobenius-orthonormal basis for real symmetric cubic tensors."""
    keys = list(combinations_with_replacement(range(dimension), 3))
    basis = np.zeros((len(keys), dimension, dimension, dimension))
    for column, key in enumerate(keys):
        entries = set(permutations(key))
        for entry in entries:
            basis[(column,)+entry] = 1/np.sqrt(len(entries))
    return basis


def saddle_nullspace(orbit, tolerance=1e-11):
    """Frobenius-orthonormal symmetric tensors W with W(v,v)=0."""
    basis = symmetric_basis(orbit.shape[1])
    count = len(basis)
    matrix = np.einsum("kabc,ib,ic->iak", basis, orbit, orbit).reshape(-1, count)
    _, singular, right = np.linalg.svd(matrix, full_matrices=True)
    rank = np.count_nonzero(singular > tolerance*singular[0])
    return np.einsum("jk,kabc->jabc", right[rank:], basis)


def separated_packets(cutoff, points=1024):
    """Zero-mean differentiated heat packets at opposite circle points."""
    modes = np.arange(1, cutoff+1)
    coefficients = modes*np.exp(-modes**2/(2*cutoff))
    u = np.zeros(2*cutoff+1)
    v = np.zeros_like(u)
    u[2::2] = coefficients
    v[2::2] = coefficients*(-1.)**modes
    u /= np.linalg.norm(u)
    v -= u*(u @ v)
    v /= np.linalg.norm(v)
    angles = np.arange(points)*2*np.pi/points
    basis = np.empty((points, len(u)))
    basis[:, 0] = 1/np.sqrt(points)
    for mode in modes:
        basis[:, 2*mode-1] = np.sqrt(2/points)*np.cos(mode*angles)
        basis[:, 2*mode] = np.sqrt(2/points)*np.sin(mode*angles)
    fu, fv = basis @ u, basis @ v
    left = np.minimum(angles, 2*np.pi-angles) < np.pi/4
    right = np.abs(angles-np.pi) < np.pi/4
    cross = np.outer(fu[left], fv[right])-np.outer(fv[left], fu[right])
    return {"u": u, "v": v, "left_leak": 1-fu[left] @ fu[left],
            "right_leak": 1-fv[right] @ fv[right],
            "cross_fraction": np.linalg.norm(cross)/np.sqrt(2)}


if __name__ == "__main__":
    for cutoff in (1, 2, 4):
        model = circle_saddle(cutoff)
        null = saddle_nullspace(model["orbit"])
        h, j = constraints(model["Q"], model["P"], model["Lambda"])
        print(f"cutoff={cutoff} nullity={len(null)} exact_R={model['replicas_exact']} "
              f"constraint_residual={max(np.linalg.norm(h), np.linalg.norm(j)):.3g}")
    for cutoff in (8, 16, 32, 64):
        data = separated_packets(cutoff)
        print(f"cutoff={cutoff} packet_leak={data['left_leak']:.6g} "
              f"remote_block_fraction={data['cross_fraction']:.6g}")
