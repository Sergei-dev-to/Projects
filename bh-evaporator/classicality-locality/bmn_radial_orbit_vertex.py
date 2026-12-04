"""On-shell radial/ellipticity one-loop vertex in a large-distance expansion.

R=M_11=mu=1. A rank-n SU(2) source and a rank-one point probe.
Determinant expansion retains frequency shifts, including derivative terms.
This is not a public-record simulator.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import lcm, prod
import numpy as np

from bmn_orbit_source_gate import su2_generators


@lru_cache(maxsize=None)
def loop_moment(denominator_power, numerator_half_power=0):
    """Integral du/(2 pi) u^(2k)/(1+u^2)^p, exactly rational."""
    p, k = denominator_power, numerator_half_power
    if k < 0 or p <= k:
        raise ValueError('integral must converge')
    if k:
        return loop_moment(p - 1, k - 1) - loop_moment(p, k - 1)
    if p == 1:
        return Fraction(1, 2)
    return Fraction(2 * p - 3, 2 * p - 2) * loop_moment(p - 1)


@lru_cache(maxsize=None)
def shifted_loop_coefficient(harmonics, order):
    """Coefficient of (omega/r)^order for propagators shifted by i*omega*s.

    The offsets s are cumulative external harmonics. Centering them is a
    contour shift valid in the large-r regime, below the massive threshold.
    """
    if sum(harmonics):
        raise ValueError('external frequencies must sum to zero')
    if order not in (0, 2, 4, 6):
        raise ValueError('implemented frequency orders are 0, 2, 4 and 6')
    n = len(harmonics)
    offsets = [0]
    for frequency in harmonics[:-1]:
        offsets.append(offsets[-1] + frequency)
    mean = Fraction(sum(offsets), n)
    offsets = [s - mean for s in offsets]
    s2 = sum(s*s for s in offsets)
    s3 = sum(s**3 for s in offsets)
    s4 = sum(s**4 for s in offsets)
    s6 = sum(s**6 for s in offsets)
    if order == 0:
        return loop_moment(n)
    if order == 2:
        return s2 * (loop_moment(n + 1) - 2 * loop_moment(n + 2, 1))
    if order == 4:
        return ((s4 + s2*s2) * loop_moment(n + 2) / 2
                - (4*s4 + 2*s2*s2) * loop_moment(n + 3, 1)
                + (4*s4 + 2*s2*s2) * loop_moment(n + 4, 2))
    return ((s6/3 + s2*s4/2 + s2**3/6)*loop_moment(n+3)
            - (6*s6 + 5*s2*s4 + 2*s3*s3 + s2**3)*loop_moment(n+4, 1)
            + (16*s6 + 12*s2*s4 + 16*s3*s3/3 + 2*s2**3)*loop_moment(n+5, 2)
            - (32*s6/3 + 8*s2*s4 + 32*s3*s3/9 + 4*s2**3/3)*loop_moment(n+6, 3))


def gamma_matrices():
    identity = np.eye(2, dtype=complex)
    x = np.array([[0, 1], [1, 0]], complex)
    y = np.array([[0, -1j], [1j, 0]], complex)
    z = np.diag([1., -1.]).astype(complex)

    def tensor(factors):
        result = np.ones((1, 1), complex)
        for factor in factors:
            result = np.kron(result, factor)
        return result

    gamma = []
    for position in range(4):
        for pauli in (x, y):
            gamma.append(tensor([z]*position + [pauli] + [identity]*(3-position)))
    gamma.append(tensor([z]*4))
    return gamma


def mass_vertices(n, sector, q=1/3, generators=None):
    """Return constant mass insertion and q, qdot_E, v4_E, v5_E vertices.

    Optional generators change the basis of the rank-n irreducible source;
    they do not change its assumed Casimir or permit reducible representations.
    """
    generators = su2_generators(n) if generators is None else generators
    identity = np.eye(n, dtype=complex)
    casimir = (n*n - 1) / 4
    if sector == 'ghost':
        zero = np.zeros((n, n), complex)
        return casimir*q*q*identity, 2*casimir*q*identity, zero, zero, zero
    if sector == 'fermion':
        gamma = gamma_matrices()
        spin = sum(np.kron(generators[i], gamma[j] @ gamma[k])
                   for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)))
        unit = np.eye(16*n, dtype=complex)
        constant = (casimir*q*q + 1/16)*unit + 1j*(q*q-q/2)*spin
        radial = 2*casimir*q*unit + 1j*(2*q-1/2)*spin
        radial_velocity = sum(np.kron(generators[i], gamma[i]) for i in range(3))
        return (constant, radial, radial_velocity, np.kron(identity, gamma[3]),
                np.kron(identity, gamma[4]))
    if sector != 'boson':
        raise ValueError('unknown determinant sector')
    constant = casimir*q*q*np.eye(10*n, dtype=complex)
    radial = 2*casimir*q*np.eye(10*n, dtype=complex)

    def block(i):
        return slice(i*n, (i+1)*n)

    for i in range(1, 10):
        constant[block(i), block(i)] += identity * (1/9 if i < 4 else 1/36)
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        constant[block(i+1), block(j+1)] += 1j*(2*q*q-q)*generators[k]
        constant[block(j+1), block(i+1)] -= 1j*(2*q*q-q)*generators[k]
        radial[block(i+1), block(j+1)] += 1j*(4*q-1)*generators[k]
        radial[block(j+1), block(i+1)] -= 1j*(4*q-1)*generators[k]

    def velocity(components):
        result = np.zeros_like(constant)
        for i, matrix in components:
            result[block(0), block(i)] = 2j*matrix
            result[block(i), block(0)] = -2j*matrix
        return result

    return (constant, radial, velocity(enumerate(generators, start=1)),
            velocity([(4, identity)]), velocity([(5, identity)]))


def fourier_vertices(n, sector, include_radial_velocity=True,
                     orbit_frequency=1/6, breathing_phase=0., generators=None):
    """Each entry is (harmonic, power of orbit radius, matrix coefficient).

    q(t)=1/3+b*cos(2*omega*t); x4=(r+e)cos(omega*t),
    x5=(r-e)sin(omega*t). q and e are differentiated once at zero.
    Euclidean velocities become i times their Lorentzian values.
    """
    omega = orbit_frequency
    constant, radial, qdot, v4, v5 = mass_vertices(n, sector, generators=generators)
    if not include_radial_velocity:
        qdot = np.zeros_like(qdot)
    unit = np.eye(len(constant), dtype=complex)
    background = [(0, 0, constant), (1, 1, omega*(-v4 + 1j*v5)/2),
                  (-1, 1, omega*(v4 + 1j*v5)/2)]
    breathing = [(2, 0, np.exp(1j*breathing_phase)*(radial/2-omega*qdot)),
                 (-2, 0, np.exp(-1j*breathing_phase)*(radial/2+omega*qdot))]
    ellipse = [(2, 1, unit), (-2, 1, unit),
               (1, 0, omega*(-v4-1j*v5)/2), (-1, 0, omega*(v4-1j*v5)/2)]
    return background, breathing, ellipse


def mass_sum_coefficient(n, q=1/3, velocity_ratio=1/6, inverse_power=5,
                         radial_derivative=False):
    """Instantaneous weighted square-root sum, used as a separate control."""
    total = 0j
    for sector, weight in (('boson', 1.), ('fermion', -.5), ('ghost', -2.)):
        constant, radial, _, v4, _ = mass_vertices(n, sector, q)
        velocity = 1j*velocity_ratio*v4
        polynomial = [np.eye(len(constant), dtype=complex)]
        binomial = Fraction(1)
        for length in range(1, inverse_power+2):
            binomial *= Fraction(3-2*length, 2*length)
            degree = 2*length-inverse_power-1
            if radial_derivative:
                if 0 <= degree < len(polynomial):
                    total += (weight*float(binomial)*length
                              * np.trace(polynomial[degree] @ radial))
            following = [np.zeros_like(constant) for _ in range(len(polynomial)+1)]
            for k, coefficient in enumerate(polynomial):
                following[k] += coefficient @ constant
                following[k+1] += coefficient @ velocity
            polynomial = following
            if not radial_derivative and 0 <= degree < len(polynomial):
                total += weight*float(binomial)*np.trace(polynomial[degree])
    return total


def mixed_vertex(n, inverse_power=6, include_frequency_shifts=True,
                 include_radial_velocity=True, orbit_frequency=1/6,
                 breathing_phase=0.):
    """Coefficient of b*e/r^inverse_power in the weighted log determinant.

    Fix the unique breathing insertion first using cyclicity; this cancels
    the 1/length in log(1+G*V). Sum all positions of the ellipse insertion.
    Overall Lorentzian-action sign is not assigned here.
    """
    if inverse_power not in (2, 4, 6, 8):
        raise ValueError('implemented inverse powers are 2, 4, 6 and 8')
    omega = orbit_frequency
    results = {}
    for sector, weight in (('boson', 1.), ('fermion', -.5), ('ghost', -2.)):
        background, breathing, ellipse = fourier_vertices(
            n, sector, include_radial_velocity, omega, breathing_phase)
        result = 0j
        by_order = {}
        for length in range(2, inverse_power+1):
            for q_vertex, e_vertex in product(breathing, ellipse):
                for others in product(background, repeat=length-2):
                    degree = q_vertex[1] + e_vertex[1] + sum(v[1] for v in others)
                    frequency_order = inverse_power + 1 - 2*length + degree
                    if frequency_order not in (0, 2, 4, 6):
                        continue
                    if not include_frequency_shifts and frequency_order:
                        continue
                    if q_vertex[0] + e_vertex[0] + sum(v[0] for v in others):
                        continue
                    for insertion in range(length-1):
                        word = (q_vertex,) + others[:insertion] + (e_vertex,) + others[insertion:]
                        harmonics = tuple(v[0] for v in word)
                        integral = float(shifted_loop_coefficient(harmonics, frequency_order))
                        matrix = word[0][2]
                        for vertex in word[1:]:
                            matrix = matrix @ vertex[2]
                        term = ((-1)**(length+1) * integral * omega**frequency_order
                                * np.trace(matrix))
                        result += term
                        by_order[frequency_order] = by_order.get(frequency_order, 0j) + term
        results[sector] = dict(raw=result, weighted=weight*result,
                               by_frequency_order={k: weight*v for k, v in by_order.items()})
    results['total'] = sum(results[s]['weighted'] for s in ('boson', 'fermion', 'ghost'))
    return results


def exact_rank_two_vertex(inverse_power=8, include_frequency_shifts=True):
    """Exact rational accumulation for rank two and phase zero.

    Rank-two generators and these Fourier coefficients are Gaussian rationals.
    Integer matrix products are exact in complex128 when their explicit norm
    bound is below 2^53. This verifies arithmetic, not the operator derivation.
    """
    if inverse_power not in (2, 4, 6, 8):
        raise ValueError('implemented inverse powers are 2, 4, 6 and 8')
    results = {}
    for sector, weight in (('boson', Fraction(1)), ('fermion', Fraction(-1, 2)),
                           ('ghost', Fraction(-2))):
        groups = fourier_vertices(2, sector)
        scaled_groups = []
        for group in groups:
            scaled = []
            for harmonic, degree, matrix in group:
                denominator = 1
                for value in np.concatenate((matrix.real.ravel(), matrix.imag.ravel())):
                    denominator = lcm(denominator, Fraction(float(value)).limit_denominator(144).denominator)
                integer = np.rint(matrix.real*denominator) + 1j*np.rint(matrix.imag*denominator)
                if not np.allclose(integer/denominator, matrix, atol=1e-15, rtol=0):
                    raise ArithmeticError('Fourier matrix is not the expected Gaussian rational')
                norm = int(np.max(np.sum(np.abs(integer.real)+np.abs(integer.imag), axis=1)))
                scaled.append((harmonic, degree, integer, denominator, norm))
            scaled_groups.append(scaled)
        background, breathing, ellipse = scaled_groups
        real, imaginary = Fraction(0), Fraction(0)
        for length in range(2, inverse_power+1):
            for q_vertex, e_vertex in product(breathing, ellipse):
                for others in product(background, repeat=length-2):
                    degree = q_vertex[1]+e_vertex[1]+sum(v[1] for v in others)
                    order = inverse_power+1-2*length+degree
                    if order not in (0, 2, 4, 6) or (order and not include_frequency_shifts):
                        continue
                    if q_vertex[0]+e_vertex[0]+sum(v[0] for v in others):
                        continue
                    for insertion in range(length-1):
                        word = (q_vertex,)+others[:insertion]+(e_vertex,)+others[insertion:]
                        if len(word[0][2])*prod(v[4] for v in word) >= 2**53:
                            raise ArithmeticError('integer product exceeds the exact float bound')
                        matrix = word[0][2]
                        for vertex in word[1:]:
                            matrix = matrix @ vertex[2]
                        trace = np.trace(matrix)
                        if trace.real != round(trace.real) or trace.imag != round(trace.imag):
                            raise ArithmeticError('integer trace lost exactness')
                        coefficient = (weight*(-1)**(length+1)*Fraction(1, 6)**order
                                       * shifted_loop_coefficient(tuple(v[0] for v in word), order)
                                       / prod(v[3] for v in word))
                        real += coefficient*int(trace.real)
                        imaginary += coefficient*int(trace.imag)
        results[sector] = (real, imaginary)
    results['total'] = tuple(sum(results[s][part] for s in ('boson', 'fermion', 'ghost'))
                             for part in (0, 1))
    return results


if __name__ == '__main__':
    for n in (1, 2, 3):
        for power in (2, 4, 6):
            data = mixed_vertex(n, power)
            print('rank', n, 'inverse power', power, 'total', data['total'])
            if power == 6:
                print('sector details', data)
    print('Exact rank-two r^-8:', exact_rank_two_vertex())
    print('Exact instantaneous-only r^-8:', exact_rank_two_vertex(include_frequency_shifts=False))
