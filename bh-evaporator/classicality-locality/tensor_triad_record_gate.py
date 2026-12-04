"""TT kinematics and scalar-only records in a selected cubic phase model.

This keeps allowed vertices, not all modes or all cosmological evolution.
"""

import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import roots_hermitenorm


def polarizations(momentum):
    momentum = np.asarray(momentum, dtype=float)
    if momentum.shape != (3,) or np.linalg.norm(momentum) == 0:
        raise ValueError("a nonzero three-momentum is required")
    direction = momentum / np.linalg.norm(momentum)
    seed = np.eye(3)[np.argmin(abs(direction))]
    first = np.cross(direction, seed)
    first /= np.linalg.norm(first)
    second = np.cross(direction, first)
    return np.array([np.outer(first, first) - np.outer(second, second),
                     np.outer(first, second) + np.outer(second, first)])


def exchange_vertices(momenta):
    momenta = np.asarray(momenta, dtype=float)
    if momenta.shape != (4, 3) or not np.allclose(momenta.sum(axis=0), 0, atol=1e-12):
        raise ValueError("four conserved external momenta are required")
    tensor = momenta[0] + momenta[1]
    eps = polarizations(tensor)
    first = np.einsum("i,sij,j->s", momenta[0], eps, momenta[1])
    second = np.einsum("i,sij,j->s", momenta[2], eps, momenta[3])
    return first, second


def geometry(soft=.1, hard=10., transverse=(3., 0.)):
    x, y = transverse
    return np.array([[soft, 0., 0.], [-soft, 0., hard],
                     [x, y, -hard / 2], [-x, -y, -hard / 2]])


def cubic_kernel(magnitudes, eta):
    """Integral of eta'^-2 times three BD boundary-normalized mode functions."""
    k = np.asarray(magnitudes, dtype=float)
    if k.shape != (3,) or np.any(k <= 0) or eta >= 0:
        raise ValueError("three positive magnitudes and negative eta required")
    total = k.sum()
    pair_sum = k[0] * k[1] + k[0] * k[2] + k[1] * k[2]
    product = k.prod()
    numerator = -1 / eta + product * eta / total + 1j * (pair_sum / total + product / total**2)
    return numerator / np.prod(1 - 1j * k * eta)


def kernel_contour_check(magnitudes, eta, tilt=.3):
    k = np.asarray(magnitudes)
    total = k.sum()
    def integrand(u):
        time = eta - (1 - 1j * tilt) * u
        return (1 - 1j * tilt) * np.exp(1j * total * (time - eta)) * np.prod((1 - 1j * k * time) / (1 - 1j * k * eta)) / time**2
    real = quad(lambda u: integrand(u).real, 0, np.inf, epsabs=1e-10, limit=300)[0]
    imag = quad(lambda u: integrand(u).imag, 0, np.inf, epsabs=1e-10, limit=300)[0]
    return real + 1j * imag


def scalar_delta(first, second, nodes=8):
    """Nyström matrix for rho_(A,C,D|+) minus rho_(A,C,D|-), tracing two B's."""
    first, second = np.asarray(first), np.asarray(second)
    x, weights = roots_hermitenorm(nodes)
    weights /= np.sqrt(2 * np.pi)
    a, c, d = np.meshgrid(x, x, x, indexing="ij")
    coordinates = a.ravel()
    product = (c * d).ravel()
    amplitude = np.sqrt(np.einsum("i,j,k->ijk", weights, weights, weights)).ravel()
    da = coordinates[:, None] - coordinates[None, :]
    dv = product[:, None] - product[None, :]
    base = np.dot(first, first) * da**2 + np.dot(second, second) * dv**2
    cross = 2 * np.dot(first, second) * da * dv
    return amplitude[:, None] * amplitude[None, :] * (np.exp(-.5 * (base + cross)) - np.exp(-.5 * (base - cross)))


def reduce_matrix(matrix, nodes, keep):
    keep = tuple(keep)
    rest = tuple(j for j in range(3) if j not in keep)
    axes = keep + rest + tuple(j + 3 for j in keep + rest)
    reshaped = matrix.reshape((nodes,) * 6).transpose(axes)
    reshaped = reshaped.reshape(nodes**len(keep), nodes**len(rest), nodes**len(keep), nodes**len(rest))
    return np.einsum("arbr->ab", reshaped)


def scalar_distance(first, second, nodes=8):
    return float(np.abs(np.linalg.eigvalsh(scalar_delta(first, second, nodes))).sum() / 2)


def commuting_readout(first, second, noise_variances=(0., 0.)):
    first, second = np.asarray(first), np.asarray(second)
    noise = np.asarray(noise_variances, dtype=float)
    if noise.shape != (2,) or np.any(noise < 0):
        raise ValueError("two nonnegative momentum noise variances required")
    norm_first, norm_second = np.dot(first, first), np.dot(second, second)
    cross = np.dot(first, second)
    scale = min(1., abs(cross)/np.sqrt((.25 + norm_first + noise[0])*(.25 + noise[1])))
    if scale == 0:
        return {"total_variation": 0., "error_estimate": 0., "plus_moment_pA_pC_D": float(cross)}
    def integrand(d):
        correlation = abs(d * cross) / np.sqrt((.25 + norm_first + noise[0]) * (.25 + d*d * norm_second + noise[1]))
        return 2 * np.exp(-d*d / 2) / np.sqrt(2 * np.pi) * 2 / np.pi * np.arcsin(np.clip(correlation, 0, 1)) / scale
    tv, error = quad(integrand, 0, np.inf, epsabs=1e-11)
    return {"total_variation": scale*tv, "error_estimate": scale*error,
            "plus_moment_pA_pC_D": float(cross)}


def example():
    rows = []
    for transverse in ((3., 0.), (3., 3.), (0., 3.)):
        momenta = geometry(transverse=transverse)
        first, second = exchange_vertices(momenta)
        rows.append({"momenta": momenta.tolist(), "first_vertex": first.tolist(),
                     "second_vertex": second.tolist(), "exchange_contraction": float(first @ second)})
    records = []
    # Strengths here are dimensionless packet parameters, not fitted cosmological values.
    for angle in (0., np.pi / 4, np.pi / 2):
        first = np.array([.2, 0.])
        second = .15 * np.array([np.cos(2 * angle), np.sin(2 * angle)])
        records.append({"angle": angle, "scalar_distance_n8": scalar_distance(first, second, 8),
                        "scalar_distance_n10": scalar_distance(first, second, 10),
                        "commuting_reader": commuting_readout(first, second),
                        "source_coherence": float(1 / np.sqrt(1 + 4 * first @ first))})
    kernels = [{"eta": eta, "real": float(cubic_kernel((.1, 10., 10.), eta).real),
                "imag": float(cubic_kernel((.1, 10., 10.), eta).imag)} for eta in (-.01, -.001, -.0001)]
    return {"scope": "Selected real-mode cubic phase, not full cosmological evolution",
            "geometry": rows, "records": records, "kernel": kernels}


if __name__ == "__main__":
    result = example()
    Path(__file__).with_name("tensor_triad_record_results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="ascii")
    print(json.dumps(result, indent=2))
