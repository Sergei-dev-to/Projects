"""Two-time-derivative audit of the continued Gaussian BMN determinant.

This is a local derivative expansion, not a full real-time channel bound.
The high-precision small blocks retain changing velocity eigenvectors.
"""

from functools import lru_cache

import mpmath as mp
import numpy as np
import sympy as sp


def bubble_integral(omega_i, omega_j, momentum):
    return ((omega_i+omega_j)
            /(2*omega_i*omega_j*((omega_i+omega_j)**2+momentum**2)))


def derivative_kernel_coefficient(p, q):
    """Exact bivariate coefficient after expanding both squared masses about D.

    Feynman parametrization gives a beta integral weighted by t*(1-t).
    """
    if p < 0 or q < 0:
        raise ValueError('nonnegative expansion orders required')
    total = p+q
    return (sp.Rational(3, 16)*sp.binomial(-sp.Rational(5, 2), total)
            *(p+1)*(q+1)/((total+1)*(total+2)*(total+3)))


@lru_cache(maxsize=1)
def two_derivative_rank_coefficient():
    """Exact n^-4 coefficient of the two-derivative term in an instantaneous velocity frame.

    r=n*rho, |v|=n*q, acceleration=n*(a,b), and d(r^2)/dt=n^2*h.
    This extracts the two-derivative contribution, not all derivative orders.
    """
    n, rho, q, a, b, h = sp.symbols('n rho q a b h', real=True)
    data = []
    for weight, shift in ((n+2, n/18+sp.Rational(1, 36)),
                           (n-2, -n/18+sp.Rational(1, 36)),
                           (-n, -sp.Rational(1, 36)), (4*n, 0)):
        data.append((weight, sp.Matrix([[shift]]), sp.Matrix([[n*n*h]])))
    delta = sp.Matrix([[-sp.Rational(1, 36), 2*sp.I*n*q, 0],
                       [2*sp.I*n*q, 0, 0], [0, 0, 0]])
    derivative = sp.Matrix([[n*n*h, 2*sp.I*n*a, 2*sp.I*n*b],
                            [2*sp.I*n*a, n*n*h, 0], [2*sp.I*n*b, 0, n*n*h]])
    data.append((n, delta, derivative))
    for sign in (-1, 1):
        center = sign*n/36+sp.Rational(1, 144)
        delta = sp.Matrix([[center, sp.I*n*q], [sp.I*n*q, center]])
        derivative = sp.Matrix([[n*n*h, sp.I*n*a+n*b], [sp.I*n*a-n*b, n*n*h]])
        data.append((-2*(n+sign), delta, derivative))
    powers = [[sp.eye(matrix.rows)]+[matrix**order for order in range(1, 5)]
              for _, matrix, _ in data]
    total = 0
    for degree in range(5):
        numerator = 0
        for p in range(degree+1):
            qpower = degree-p
            trace = sum(weight*sp.trace(power[p]*derivative*power[qpower]*derivative)
                        for (weight, _, derivative), power in zip(data, powers))
            coefficient = sp.Poly(sp.expand(trace), n).coeff_monomial(n**(2*degree+1))
            numerator += derivative_kernel_coefficient(p, qpower)*coefficient
        total -= numerator/(rho*rho+sp.Rational(1, 36))**(sp.Rational(5, 2)+degree)
    return sp.factor(total)


@lru_cache(maxsize=1)
def quadratic_rank_correction_exact():
    """Exact angular delta^2 coefficient of the n^-4 two-derivative term."""
    rho, q, a, b, h = sp.symbols('rho q a b h', real=True)
    u, v, rate2 = sp.symbols('u v rate2', positive=True)
    carrier, delta, cosine = sp.symbols('carrier delta cosine', real=True)
    expression = two_derivative_rank_coefficient().subs(a, -h/(72*q)).subs(
        b*b, rho*rho/1296-h*h/(5184*q*q))
    expression = sp.factor(expression).subs({rho: sp.sqrt(u), q: sp.sqrt(v), h: sp.sqrt(rate2)})
    expression = expression.subs({u: carrier**2+delta**2+2*carrier*delta*cosine,
                                  v: (carrier**2+delta**2-2*carrier*delta*cosine)/36,
                                  rate2: sp.Rational(4, 9)*carrier**2*delta**2*(1-cosine**2)})
    coefficient = sp.expand(sp.diff(expression, delta, 2).subs(delta, 0)/2)
    return sp.factor(coefficient.subs(cosine*cosine, sp.Rational(1, 2)).subs(cosine, 0))


@lru_cache(maxsize=1)
def low_trace_rank_identities():
    """Bilocal/trilocal trace cancellations used in formal inverse-rank power counting.

    Independent velocities at each time prevent a same-time trace identity
    from being mistaken for a statement about the derivative expansion.
    """
    n = sp.Symbol('n', real=True)
    velocities = [sp.symbols('v%dx v%dy' % (index, index), real=True) for index in range(3)]

    def blocks(vx, vy):
        result = [(n+2, sp.Matrix([[n/18+sp.Rational(1, 36)]])),
                  (n-2, sp.Matrix([[-n/18+sp.Rational(1, 36)]])),
                  (-n, sp.Matrix([[-sp.Rational(1, 36)]])), (4*n, sp.zeros(1))]
        result.append((n, sp.Matrix([[-sp.Rational(1, 36), 2*sp.I*n*vx, 2*sp.I*n*vy],
                                    [2*sp.I*n*vx, 0, 0], [2*sp.I*n*vy, 0, 0]])))
        for sign in (-1, 1):
            center = sign*n/36+sp.Rational(1, 144)
            result.append((-2*(n+sign), sp.Matrix([[center, sp.I*n*vx+n*vy],
                                                  [sp.I*n*vx-n*vy, center]])))
        return result

    first, second, third = [blocks(*velocity) for velocity in velocities]
    zero = sp.expand(sum(weight*matrix.rows for weight, matrix in first))
    linear = sp.expand(sum(weight*sp.trace(matrix) for weight, matrix in first))
    quadratic = sp.expand(sum(weight*sp.trace(x*y) for (weight, x), (_, y) in zip(first, second)))
    cubic = sp.expand(sum(weight*sp.trace(x*y*z)
                         for (weight, x), (_, y), (_, z) in zip(first, second, third)))
    return dict(constant=zero, linear=linear, bilocal_quadratic=quadratic,
                cubic_rank4=sp.Poly(cubic, n).coeff_monomial(n**4))


def matrix_derivative_term(matrix, derivative):
    """Euclidean complex-boson coefficient, analytically continued by the caller.

    Entries can be non-Hermitian after continuation. Products are C_ij*C_ji,
    not absolute squares, and the inverse eigenvector matrix is required.
    """
    eigenvalues, vectors = mp.eig(matrix, left=False, right=True)
    transformed = vectors**-1*derivative*vectors
    frequencies = [mp.sqrt(value) for value in eigenvalues]
    return sum(transformed[i, j]*transformed[j, i]
               /(4*frequencies[i]*frequencies[j]*(frequencies[i]+frequencies[j])**3)
               for i in range(len(frequencies)) for j in range(len(frequencies)))


def numpy_matrix_derivative_term(matrix, derivative):
    """Independent double-precision path for checks against full mass matrices."""
    eigenvalues, vectors = np.linalg.eig(matrix)
    transformed = np.linalg.solve(vectors, derivative @ vectors)
    frequencies = np.sqrt(eigenvalues)
    denominator = 4*frequencies[:, None]*frequencies[None, :]*(frequencies[:, None]+frequencies[None, :])**3
    return np.sum(transformed*transformed.T/denominator)


def reduced_mass_blocks(rank, position, velocity, acceleration):
    """Weighted (B,dB/dt) blocks in physical time with Euclidean v -> i*v.

    A constant similarity by diag(i,1,1) makes the boson mixed block symmetric.
    This similarity also acts on its derivative and carries no extra connection.
    """
    if rank < 1 or any(len(vector) != 2 for vector in (position, velocity, acceleration)):
        raise ValueError('rank>=1 and planar vectors required')
    n = mp.mpf(rank)
    x, v, acc = [[mp.mpf(item) for item in vector] for vector in (position, velocity, acceleration)]
    d = sum(item*item for item in x)+n*n/36
    dd = 2*sum(a*b for a, b in zip(x, v))
    blocks = []
    for weight, shift in ((n+2, n/18+mp.mpf(1)/36),
                           (n-2, -n/18+mp.mpf(1)/36),
                           (-n, -mp.mpf(1)/36), (4*n, 0)):
        blocks.append((weight, mp.matrix([[d+shift]]), mp.matrix([[dd]])))
    boson = mp.matrix([[d-mp.mpf(1)/36, 2j*v[0], 2j*v[1]],
                       [2j*v[0], d, 0], [2j*v[1], 0, d]])
    boson_dot = mp.matrix([[dd, 2j*acc[0], 2j*acc[1]],
                           [2j*acc[0], dd, 0], [2j*acc[1], 0, dd]])
    blocks.append((n, boson, boson_dot))
    for sign in (-1, 1):
        center = d+sign*n/36+mp.mpf(1)/144
        fermion = mp.matrix([[center, 1j*v[0]+v[1]], [1j*v[0]-v[1], center]])
        fermion_dot = mp.matrix([[dd, 1j*acc[0]+acc[1]], [1j*acc[0]-acc[1], dd]])
        blocks.append((-2*(n+sign), fermion, fermion_dot))
    return blocks


def two_derivative_correction(rank, position, velocity, acceleration, precision=60):
    """Lorentzian local term; the extra minus sign continues the two time derivatives."""
    with mp.workdps(precision):
        return +(-sum(weight*matrix_derivative_term(matrix, derivative)
                      for weight, matrix, derivative in reduced_mass_blocks(
                          rank, position, velocity, acceleration)))


def orbit_two_derivative(rank, rho, delta, angle, precision=60):
    """Orbit amplitudes n*rho,n*delta and angular frequency1/6."""
    with mp.workdps(precision):
        n, rho, delta, angle = [mp.mpf(item) for item in (rank, rho, delta, angle)]
        x = [n*(rho+delta)*mp.cos(angle), n*(rho-delta)*mp.sin(angle)]
        v = [-n*(rho+delta)*mp.sin(angle)/6, n*(rho-delta)*mp.cos(angle)/6]
        acc = [-item/36 for item in x]
        return two_derivative_correction(rank, x, v, acc, precision)


def quadratic_orbit_correction(rank, rho, step='1e-7', precision=65):
    """Coefficient of delta^2, numerically differentiated with resolved finite steps.

    Four equally spaced angles integrate the coefficient's harmonics exactly.
    The finite-difference truncation still needs a step-size convergence check.
    """
    with mp.workdps(precision):
        h = mp.mpf(step)
        return sum((orbit_two_derivative(rank, rho, h, k*mp.pi/4, precision)
                    +orbit_two_derivative(rank, rho, -h, k*mp.pi/4, precision)
                    -2*orbit_two_derivative(rank, rho, 0, k*mp.pi/4, precision))/(2*h*h)
                   for k in range(4))/4


if __name__ == '__main__':
    from bmn_instantaneous_matching_audit import quadratic_orbit_artifact_coefficient

    with mp.workdps(65):
        rho = mp.mpf(5)/3
        artifact = quadratic_orbit_artifact_coefficient(rho)
        for rank in (20, 40, 80):
            correction = quadratic_orbit_correction(rank, rho).real*rank**4
            print(rank, 'scaled correction', mp.nstr(correction, 20),
                  'fraction of cancellation', mp.nstr(-correction/artifact, 20), flush=True)
