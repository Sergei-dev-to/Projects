"""Positive-frequency radial-pair vertex with classical source-leg correction.

This is a one-loop on-shell classical amplitude coefficient, not yet a
matched matrix element between fully dressed quantum source states.
"""

from collections import defaultdict
from fractions import Fraction
from math import lcm

import numpy as np

from bmn_radial_orbit_vertex import fourier_vertices, mass_vertices, shifted_loop_coefficient


def source_pair_vertices(n, sector, include_direct_quadratic=True,
                         include_source_leg=True, generators=None):
    """q=a+z exp(2i omega t)+(z^2/a) exp(4i omega t), a=1/3.

    z labels the positive-frequency coefficient, not a real cosine
    amplitude. Euclidean qdot is i times the Lorentzian derivative.
    """
    omega = 1/6
    _, radial, qdot, _, _ = mass_vertices(n, sector, generators=generators)
    quadratic = (mass_vertices(n, sector, q=1., generators=generators)[1]
                 - mass_vertices(n, sector, q=0., generators=generators)[1])/2
    linear = radial-2*omega*qdot
    terms = []
    if include_direct_quadratic:
        terms.append(('direct_quadratic', quadratic))
    if include_source_leg:
        terms.append(('source_leg', 3*(radial-4*omega*qdot)))
    return linear, terms


def rational_su2_generators(n):
    """Gaussian-rational representation, similar to the Hermitian SU(2) basis."""
    raising = np.diag(np.arange(n-1, 0, -1, dtype=float), 1).astype(complex)
    lowering = np.diag(np.arange(1, n, dtype=float), -1).astype(complex)
    return ((raising+lowering)/2, (raising-lowering)/(2j),
            np.diag(np.arange((n-1)/2, -(n+1)/2, -1)).astype(complex))


def scaled_gaussian_rational(matrix):
    """Recover known denominator<=144 coefficients, then certify integer products."""
    denominator = 1
    for value in np.concatenate((matrix.real.ravel(), matrix.imag.ravel())):
        denominator = lcm(denominator, Fraction(float(value)).limit_denominator(144).denominator)
    integer = np.rint(matrix.real*denominator)+1j*np.rint(matrix.imag*denominator)
    if not np.allclose(integer/denominator, matrix, atol=2e-14, rtol=0):
        raise ArithmeticError('matrix is not the expected Gaussian rational')
    norm = int(np.max(np.sum(abs(integer.real)+abs(integer.imag), axis=1)))
    return integer, denominator, norm


def source_pair_coefficient(n, inverse_power=5, ellipse_order=2, radial_order=2,
                            include_frequency_shifts=True, include_source_leg=True,
                            include_direct_quadratic=True, include_ellipse_seagull=True,
                            exact=False, external_vertex_factory=None):
    """Coefficient z^radial_order epsilon^ellipse_order / r^inverse_power in W.

    For two linear source insertions, cyclically fixing one first leaves
    a factor 1/2. One quadratic source insertion instead leaves factor 1.
    Only source positive frequencies are retained; this isolates the pair
    channel from a source number-conserving frequency shift.

    An optional factory supplies a different frequency-2 linear insertion
    and frequency-4 quadratic insertions; it must use the same tuple and
    generator conventions as source_pair_vertices. Source-leg flags then
    belong to that factory. The determinant word counting is unchanged.
    """
    if radial_order not in (1, 2) or not 0 <= ellipse_order <= 3 or not 1 <= inverse_power <= 9:
        raise ValueError('radial orders 1,2; ellipse orders 0..3; inverse powers 1..9')
    omega = 1/6
    results = {}
    generators = rational_su2_generators(n) if exact else None
    for sector, weight in (('boson', 1.), ('fermion', -.5), ('ghost', -2.)):
        background, _, ellipse = fourier_vertices(n, sector, generators=generators)
        unit = np.eye(len(background[0][2]), dtype=complex)
        factory = source_pair_vertices if external_vertex_factory is None else external_vertex_factory
        linear, quadratic_terms = factory(
            n, sector, include_direct_quadratic, include_source_leg, generators)
        # Harmonic, radius power, source degree, ellipticity degree, matrix.
        vertices = [(h, d, 0, 0, matrix) for h, d, matrix in background]
        vertices += [(h, d, 0, 1, matrix) for h, d, matrix in ellipse]
        if include_ellipse_seagull:
            vertices.append((0, 0, 0, 2, unit))
        if radial_order == 2:
            vertices.append((2, 0, 1, 0, linear))
        vertices = [v for v in vertices if np.any(v[4])]
        starts = [('two_linear' if radial_order == 2 else 'linear', 1, 2, linear,
                   .5 if radial_order == 2 else 1.)]
        if radial_order == 2:
            starts += [(label, 2, 4, matrix, 1.) for label, matrix in quadratic_terms]
        vertices = [(h, d, q, e, *(scaled_gaussian_rational(matrix) if exact else (matrix, 1, 1)))
                    for h, d, q, e, matrix in vertices]
        starts = [(label, degree, harmonic,
                   *(scaled_gaussian_rational(matrix) if exact else (matrix, 1, 1)), cyclic)
                  for label, degree, harmonic, matrix, cyclic in starts]
        contributions = []
        exact_real, exact_imag = [], []
        by_source_term = defaultdict(complex)
        by_frequency_order = defaultdict(complex)

        for length in range(1, inverse_power+1):
            minimum_radius_degree = 2*length-inverse_power-1

            def extend(left, qdegree, edegree, rdegree, harmonic, matrix, word, label, factor,
                       denominator, norm_bound):
                if (qdegree > radial_order or edegree > ellipse_order
                        or qdegree+left < radial_order or edegree+2*left < ellipse_order
                        or rdegree+left < minimum_radius_degree or abs(harmonic) > 2*left):
                    return
                if left == 0:
                    order = inverse_power+1-2*length+rdegree
                    if qdegree != radial_order or edegree != ellipse_order or harmonic:
                        return
                    if order >= 8 and order % 2 == 0:
                        raise NotImplementedError('required frequency expansion exceeds sixth order')
                    if (order not in (0, 2, 4, 6)
                            or (order and not include_frequency_shifts)):
                        return
                    trace = np.trace(matrix)
                    if exact:
                        if len(matrix)*norm_bound >= 2**53:
                            raise ArithmeticError('integer matrix product exceeds exact float bound')
                        if trace.real != round(trace.real) or trace.imag != round(trace.imag):
                            raise ArithmeticError('integer matrix trace lost exactness')
                        scalar = (Fraction(factor)*shifted_loop_coefficient(tuple(word), order)
                                  *Fraction(1, 6)**order/denominator)
                        real, imag = scalar*int(trace.real), scalar*int(trace.imag)
                        exact_real.append(real)
                        exact_imag.append(imag)
                        coefficient = complex(real, imag)
                    else:
                        coefficient = (factor*float(shifted_loop_coefficient(tuple(word), order))
                                       *omega**order*trace)
                    contributions.append(coefficient)
                    by_source_term[label] += weight*coefficient
                    by_frequency_order[order] += weight*coefficient
                    return
                for h, d, q, e, insertion, insertion_denominator, insertion_norm in vertices:
                    if qdegree+q <= radial_order and edegree+e <= ellipse_order:
                        extend(left-1, qdegree+q, edegree+e, rdegree+d, harmonic+h,
                               matrix @ insertion, word+[h], label, factor,
                               denominator*insertion_denominator, norm_bound*insertion_norm)

            for label, degree, harmonic, matrix, denominator, norm, cyclic_factor in starts:
                if np.any(matrix):
                    extend(length-1, degree, 0, 0, harmonic, matrix, [harmonic], label,
                           (-1)**(length+1)*cyclic_factor, denominator, norm)
        value = complex(np.sum(np.asarray(contributions, dtype=np.clongdouble)))
        results[sector] = dict(weighted=weight*value, by_source_term=dict(by_source_term),
                               by_frequency_order=dict(by_frequency_order), words=len(contributions))
        if exact:
            results[sector]['exact_weighted'] = (Fraction(weight)*sum(exact_real, Fraction()),
                                                 Fraction(weight)*sum(exact_imag, Fraction()))
    results['total'] = sum(results[s]['weighted'] for s in ('boson', 'fermion', 'ghost'))
    if exact:
        results['exact_total'] = tuple(sum(results[s]['exact_weighted'][i]
                                          for s in ('boson', 'fermion', 'ghost')) for i in (0, 1))
    return results


def casimir_degree_bound(inverse_power, ellipse_order):
    """Degree bound for normalized source traces at this inverse-radius order.

    If s vertices contain source generators, 2s+ellipse_order <= 2l-rdegree
    <= inverse_power+1. Each source vertex has generator degree at most two.
    SO(3) invariance makes the normalized trace a polynomial in J^2.
    """
    return (inverse_power+1-ellipse_order)//2


def ghost_pair_resummed(n, inverse_power):
    """Independent scalar ghost bubble/triangle expansion, exactly rational."""
    c2 = Fraction(n*n-1, 4)
    mass_correction = c2/9

    def expanded_loop(harmonics):
        length = len(harmonics)
        result = Fraction()
        for order in (0, 2, 4, 6):
            remaining = inverse_power-(2*length-3)-order
            if remaining < 0 or remaining % 2:
                continue
            j = remaining//2
            exponent = -Fraction(2*length-1+order, 2)
            binomial = Fraction(1)
            for i in range(j):
                binomial *= (exponent-i)/(i+1)
            result += (shifted_loop_coefficient(harmonics, order)*Fraction(1, 6)**order
                       *binomial*mass_correction**j)
        return result

    triangle = 3*c2*expanded_loop((4, -2, -2))
    box = ((2*c2/3)**2/2
           *(2*expanded_loop((2, 2, -2, -2))+expanded_loop((2, -2, 2, -2))))
    return -2*n*(triangle-box)


def radial_pair_normal_form_g(carrier_number, floor):
    """Coefficient of b^dagger^2 a_plus^2 a_minus^2 in the chosen ordering."""
    return 105/(16*(6*np.maximum(carrier_number, floor))**4.5)


def add_radial_pair_bound(previous_bound, coincident_multiplicities=(1, 1)):
    """Add this pair channel to the conditional normal-form receiver bound.

    Default counts one uniform mode per branch. For K identical coincident
    irreps, the gauge-singlet radial pair sum has norm sqrt(2)*K, hence
    multiply the uniform bound by K. Other source sectors are not included.
    """
    screen = previous_bound['screen']
    a, b = previous_bound['carrier_occupation'], screen['occupation']
    pair = (np.sqrt(2)*screen['time']*abs(radial_pair_normal_form_g(
        previous_bound['floor'], previous_bound['floor']))*a*b)
    multiplicities = np.asarray(coincident_multiplicities)
    if (multiplicities.shape != (2,) or np.any(multiplicities < 1)
            or np.any(multiplicities != np.floor(multiplicities))):
        raise ValueError('two positive integer coincident multiplicities required')
    pair_bounds = pair*multiplicities
    combined = np.hypot(previous_bound['radial_feedback_trace_distance_bounds'], pair_bounds)
    branch = np.minimum(1., previous_bound['carrier_trace_distance_bounds']+combined
                        +previous_bound['continuation_trace_distance_bound'])
    return dict(pair_trace_distance_bound=float(pair), pair_trace_distance_bounds=pair_bounds,
                combined_source_bounds=combined,
                combined_source_escape_probability_bounds=np.minimum(1., combined**2),
                conditional_receiver_error_upper_bound=min(
                    .5, screen['kerr_error_upper_bound']+float(np.mean(branch))))


if __name__ == '__main__':
    for rank in (1, 2, 3):
        for power in (3, 5, 7):
            print('Source rank', rank, 'inverse power', power,
                  source_pair_coefficient(rank, power), flush=True)
