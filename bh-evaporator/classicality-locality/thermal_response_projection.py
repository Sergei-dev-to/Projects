"""Exact response projections, not a large-N truncation or record criterion."""

from itertools import combinations

import numpy as np

from syk_thermal_records import majorana_product, thermal_state


def quartic_coordinates(operator, number):
    """Tr(operator Gamma_I), with Gamma_I=4 chi_i chi_j chi_k chi_l."""
    columns = np.arange(len(operator))
    result = []
    for indices in combinations(range(number), 4):
        rows, amplitudes = majorana_product(number, indices)
        result.append(np.sum(operator[columns, rows]*4*amplitudes).real)
    return np.asarray(result)


def response_data(hamiltonian, number, temperature):
    if temperature <= 0:
        raise ValueError("Positive temperature required")
    values, vectors = np.linalg.eigh(hamiltonian)
    rho, derivative_beta, variance = thermal_state(values, vectors, 1/temperature)
    dimension = len(hamiltonian)
    return dict(
        h=quartic_coordinates(hamiltonian/dimension, number),
        q=quartic_coordinates(hamiltonian@hamiltonian/(2*dimension), number),
        c=quartic_coordinates(rho, number),
        x=quartic_coordinates(-derivative_beta/temperature**2, number),
        heat_capacity=variance/temperature**2,
    )


def projection_bound(x, directions, weights=None):
    """Hilbert-space projection under an optional empirical disorder measure.

    x has shape (samples, coefficients); directions adds a leading axis.
    The empirical Gram matrix must not be replaced by ensemble orthogonality.
    """
    x = np.asarray(x, dtype=float)
    directions = np.asarray(directions, dtype=float)
    if x.ndim != 2 or directions.ndim != 3 or directions.shape[1:] != x.shape:
        raise ValueError("Expected x[sample, coefficient] and matching directions")
    if weights is None:
        weights = np.ones(len(x))
    weights = np.asarray(weights, dtype=float)
    if weights.shape != (len(x),) or np.any(weights < 0) or weights.sum() <= 0:
        raise ValueError("Nonnegative sample weights with positive sum required")
    weights = weights/weights.sum()
    gram = np.einsum("s,asi,bsi->ab", weights, directions, directions)
    cross = np.einsum("s,asi,si->a", weights, directions, x)
    coefficients = np.linalg.pinv(gram, hermitian=True)@cross
    residual = x-np.einsum("a,asi->si", coefficients, directions)
    return dict(bound=float(cross@coefficients),
                norm=float(np.einsum("s,si,si->", weights, x, x)),
                residual=float(np.einsum("s,si,si->", weights, residual, residual)),
                coefficients=coefficients, gram=gram, cross=cross)
