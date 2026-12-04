"""Sign-sensitive insertions in the NBI auxiliary determinant.

These are unnormalized path-integral kernels, not probabilities or a
physical record channel. Nonzero, distinct area eigenvalues are required.
"""

from functools import lru_cache
import json

import numpy as np
import sympy as sp


@lru_cache(maxsize=None)
def derivative_polynomials(count):
    """d_alpha^j exp(c sqrt(alpha)) at alpha=1, with exp(c) removed."""
    alpha, c = sp.symbols('alpha c')
    expression = sp.exp(c*sp.sqrt(alpha))
    result = []
    for _ in range(count):
        polynomial = sp.simplify((expression/sp.exp(c*sp.sqrt(alpha))).subs(alpha, 1))
        result.append(sp.lambdify(c, polynomial, 'numpy'))
        expression = sp.diff(expression, alpha)
    return tuple(result)


def branch_rows(eigenvalues, epsilon=0.):
    """Return lower/upper-root branch rows, omitting common column constants."""
    values = np.asarray(eigenvalues, dtype=float)
    if values.ndim != 1 or len(values) == 0 or np.any(values == 0):
        raise ValueError('nonzero one-dimensional eigenvalue list required')
    if len(np.unique(values)) != len(values) or epsilon < 0:
        raise ValueError('distinct eigenvalues and nonnegative epsilon required')
    upper_root = np.sqrt(values.astype(complex)+1j*epsilon)
    # At epsilon=0 retain the lower boundary value on the negative real axis.
    lower_root = upper_root.conjugate()
    lower_c, upper_c = -1j*lower_root, 1j*upper_root
    polynomials = derivative_polynomials(len(values))
    lower = np.array([np.broadcast_to(poly(lower_c), values.shape) for poly in polynomials]).T
    upper = np.array([np.broadcast_to(poly(upper_c), values.shape) for poly in polynomials]).T
    lower = lower*np.exp(lower_c)[:, None]/lower_root[:, None]
    upper = upper*np.exp(upper_c)[:, None]/upper_root[:, None]
    return lower, upper


def vandermonde(values):
    return float(np.prod([values[j]-values[i] for i in range(len(values))
                          for j in range(i+1, len(values))]))


def sign_kernel(eigenvalues, fugacity=1., epsilon=0.):
    lower, upper = branch_rows(eigenvalues, epsilon)
    return np.linalg.det(fugacity*lower+upper)/vandermonde(eigenvalues)


def fugacity_coefficients(eigenvalues):
    """Independent multilinear expansion in z, summing 2^N branch choices."""
    lower, upper = branch_rows(eigenvalues)
    count = len(eigenvalues)
    result = np.zeros(count+1, dtype=complex)
    for subset in range(1 << count):
        matrix = np.array([lower[i] if subset & (1 << i) else upper[i]
                           for i in range(count)])
        result[subset.bit_count()] += np.linalg.det(matrix)
    return result/vandermonde(eigenvalues)


def marked_scalar_weight(negative_eigenvalue, overlap):
    """Squared norm of a hypothetical marked kernel, NOT a normalized probability."""
    if negative_eigenvalue >= 0 or abs(overlap) > 1+1e-12:
        raise ValueError('negative eigenvalue and unit-disc overlap required')
    a = np.sqrt(-negative_eigenvalue)
    return 2*np.exp(-2*a)/a**2*(1-np.real(overlap))


if __name__ == '__main__':
    examples = []
    for values in ([-1., 4.], [-4., -1., 9.], [-4., -1., 4., 9.]):
        coefficients = fugacity_coefficients(values)
        derivatives = []
        for order in range(len(values)+1):
            derivative = np.polynomial.polynomial.polyder(coefficients, order)
            value = np.polynomial.polynomial.polyval(1., derivative)
            derivatives.append([float(value.real), float(value.imag)])
        examples.append({'eigenvalues': values,
                         'derivatives_at_fugacity_one': derivatives,
                         'unmarked_abs': abs(sign_kernel(values)),
                         'marked_phi_point2_abs': abs(sign_kernel(values, np.exp(.2j)))})
    print(json.dumps(examples, indent=2))
