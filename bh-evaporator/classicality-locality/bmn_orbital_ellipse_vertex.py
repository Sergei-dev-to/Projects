"""Pure orbital ellipticity coefficients with shifted one-loop propagators.

Cyclic differentiation with respect to ellipticity fixes one non-background
insertion. Exact mode uses certified Gaussian-integer products and rational
loop weights; it does not rationally fit floating-point final answers.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb

import numpy as np

from bmn_radial_orbit_vertex import fourier_vertices, shifted_loop_coefficient
from bmn_source_pair_vertex import rational_su2_generators, scaled_gaussian_rational


def orbital_ellipse_coefficient(n, ellipse_order=6, inverse_power=9, exact=True,
                                include_frequency_shifts=True, include_seagull=True):
    """Coefficient of epsilon^e/r^p in W. Includes the cyclic factor 1/e.

    epsilon*dW/depsilon fixes a linear ellipse vertex with weight1 or its
    seagull with weight2. Dividing by the requested total degree restores W.
    """
    if n < 1 or ellipse_order not in (2, 4, 6) or not 1 <= inverse_power <= 9:
        raise ValueError('positive rank, ellipticity2,4,6 and inverse powers1..9 required')
    generators = rational_su2_generators(n) if exact else None
    results = {}
    for sector, weight in (('boson', Fraction(1)), ('fermion', Fraction(-1, 2)),
                           ('ghost', Fraction(-2))):
        background, _, ellipse = fourier_vertices(n, sector, generators=generators)
        unit = np.eye(len(background[0][2]), dtype=complex)
        vertices = [(h, d, 0, matrix) for h, d, matrix in background]
        vertices += [(h, d, 1, matrix) for h, d, matrix in ellipse]
        if include_seagull:
            vertices.append((0, 0, 2, unit))
        vertices = [(h, d, e, *(scaled_gaussian_rational(matrix) if exact else (matrix, 1, 1)))
                    for h, d, e, matrix in vertices if np.any(matrix)]
        total_real, total_imag = Fraction(), Fraction()
        contributions = []
        by_frequency = defaultdict(complex)
        words = 0
        for length in range(1, inverse_power+2):
            minimum_radius_degree = 2*length-inverse_power-1

            def extend(left, e, radius, harmonic, matrix, word, denominator, norm, factor):
                nonlocal total_real, total_imag, words
                if (e > ellipse_order or e+2*left < ellipse_order
                        or radius+left < minimum_radius_degree or abs(harmonic) > 2*left):
                    return
                if left == 0:
                    order = inverse_power+1-2*length+radius
                    if e != ellipse_order or harmonic or order < 0 or order % 2:
                        return
                    if order > 6:
                        raise NotImplementedError('frequency expansion beyond sixth order required')
                    if order and not include_frequency_shifts:
                        return
                    trace = np.trace(matrix)
                    scalar = factor*shifted_loop_coefficient(tuple(word), order)*Fraction(1, 6)**order
                    if exact:
                        if len(matrix)*norm >= 2**53:
                            raise ArithmeticError('integer matrix product exceeds exact float bound')
                        if trace.real != round(trace.real) or trace.imag != round(trace.imag):
                            raise ArithmeticError('Gaussian-integer trace lost exactness')
                        scalar /= denominator
                        real, imag = scalar*int(trace.real), scalar*int(trace.imag)
                        total_real += real
                        total_imag += imag
                        value = complex(real, imag)
                    else:
                        value = float(scalar)*trace
                    contributions.append(value)
                    by_frequency[order] += float(weight)*value
                    words += 1
                    return
                for h, d, degree, insertion, div, size in vertices:
                    if e+degree <= ellipse_order:
                        extend(left-1, e+degree, radius+d, harmonic+h,
                               matrix @ insertion, word+[h], denominator*div, norm*size, factor)

            for h, d, degree, matrix, denominator, norm in vertices:
                if degree:
                    extend(length-1, degree, d, h, matrix, [h], denominator, norm,
                           Fraction((-1)**(length+1)*degree, ellipse_order))
        results[sector] = dict(weighted=float(weight)*complex(np.sum(contributions, dtype=np.clongdouble)),
                               words=words, by_frequency_order=dict(by_frequency))
        if exact:
            results[sector]['exact_weighted'] = (weight*total_real, weight*total_imag)
    results['total'] = sum(results[sector]['weighted'] for sector in ('boson', 'fermion', 'ghost'))
    if exact:
        results['exact_total'] = tuple(sum(results[sector]['exact_weighted'][index]
                                         for sector in ('boson', 'fermion', 'ghost')) for index in (0, 1))
    return results


def rational_binomial(exponent, order):
    value = Fraction(1)
    for index in range(order):
        value *= (exponent-index)/(index+1)
    return value


def resummed_ghost_ellipse(n, ellipse_order=6, inverse_power=9):
    """Scalar ghost: resum epsilon^2+C2/9 into the propagator mass first.

    Only balanced sequences of the remaining +/-2 linear harmonics are
    enumerated. The zero-linear-insertion square-root term is included.
    """
    if ellipse_order % 2 or inverse_power % 2 != 1:
        raise ValueError('even ellipticity and odd inverse power required')
    c = Fraction(n*n-1, 36)
    degree = (inverse_power+1)//2
    half_e = ellipse_order//2
    total = Fraction()
    if degree >= half_e:
        total += rational_binomial(Fraction(1, 2), degree)*comb(degree, half_e)*c**(degree-half_e)
    for linear in range(2, ellipse_order+1, 2):
        seagulls = (ellipse_order-linear)//2
        harmonic_words = []
        for positive in combinations(range(linear), linear//2):
            harmonic_words.append(tuple(2 if i in positive else -2 for i in range(linear)))
        for order in (0, 2, 4, 6):
            remaining = inverse_power-(ellipse_order-1)-order
            if remaining < 0 or remaining % 2:
                continue
            k = remaining//2
            expansion = (rational_binomial(-Fraction(2*linear-1+order, 2), seagulls+k)
                         *comb(seagulls+k, seagulls)*c**k)
            loops = sum(shifted_loop_coefficient(word, order) for word in harmonic_words)
            total -= loops*Fraction(1, linear)*Fraction(1, 6)**order*expansion
    return -2*n*total


if __name__ == '__main__':
    for power in (5, 7, 9):
        for rank in range(1, (power+1-6)//2+2):
            result = orbital_ellipse_coefficient(rank, inverse_power=power)
            print('rank', rank, 'power', power, result['exact_total'],
                  'words', sum(result[s]['words'] for s in ('boson', 'fermion', 'ghost')), flush=True)
