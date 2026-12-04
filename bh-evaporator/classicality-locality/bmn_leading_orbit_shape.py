"""Average of the published graviton-limit potential, hep-th/0409264 Eq141.

This resums leading inverse-distance homogeneity, not finite-size terms or
the whole one-loop determinant. It is not a new physical interaction.
"""

from fractions import Fraction
from math import factorial

import numpy as np
from scipy.integrate import quad
from scipy.special import hyp2f1, poch


def leading_shape(x, derivative=0):
    """F(x) in W=-35*n*epsilon^4/(384*r^7) F(epsilon^2/r^2)."""
    if not 0 <= x < 1 or derivative not in (0, 1, 2):
        raise ValueError('0<=x<1 and derivatives0,1,2 required')
    d = derivative
    factor = poch(3.5, d)*poch(5.5, d)/poch(3., d)
    return float(factor*hyp2f1(3.5+d, 5.5+d, 3.+d, x))


def leading_shape_series_coefficient(index):
    """Exact coefficient of x^index in F; ratio is positive and decreasing."""
    if index < 0:
        raise ValueError('nonnegative series index required')
    value = Fraction(1)
    for j in range(index):
        value *= Fraction((2*j+7)*(2*j+11), 4*(j+3)*(j+1))
    return value


def leading_shape_tail_bound(x, last_index, derivative=0):
    """Upper bound on F^(d) after differentiating a polynomial through x^N.

    The derivative-term ratio decreases with series index. A geometric
    majorant starts at N+1 when that ratio is <1; otherwise return infinity.
    This is a scalar series bound, not yet an operator/record-channel bound.
    """
    if not 0 <= x < 1 or derivative not in (0, 1, 2) or last_index < derivative:
        raise ValueError('valid x, derivative0..2, and last index >= derivative required')
    j = last_index+1
    if x == 0:
        return 0.
    first = (float(leading_shape_series_coefficient(j))*factorial(j)/factorial(j-derivative)
             *x**(j-derivative))
    ratio = x*(2*j+7)*(2*j+11)/(4*(j+3)*(j+1-derivative))
    return float(first/(1-ratio)) if ratio < 1 else float('inf')


def published_potential_average(ellipticity):
    """Direct angular quadrature of Eq141 at r=mu=alpha=N_product=1.

    Numerator is [q cos(theta)(1+q^2)+7q^2 cos(theta)^2]/432.
    This independently evaluates the positive Lorentzian action coefficient.
    """
    q = ellipticity
    if not 0 < q < 1:
        raise ValueError('ellipticity must lie in (0,1)')

    def integrand(theta):
        c = np.cos(theta)
        return (q*c*(1+q*q)+7*q*q*c*c)/(432*(1+q*q+2*q*c)**3.5)

    return quad(integrand, 0., 2*np.pi, epsabs=2e-13, epsrel=2e-12)[0]/(2*np.pi)


if __name__ == '__main__':
    x = .01
    f, fp = leading_shape(x), leading_shape(x, 1)
    print('F(.01)', f, 'counter-frequency multiplier', f+x*fp/2)
    print('epsilon6 action coefficient', Fraction(35, 384)*leading_shape_series_coefficient(1))
    print('epsilon8 action coefficient', Fraction(35, 384)*leading_shape_series_coefficient(2))
    print('direct average', published_potential_average(.1), 'hypergeometric', 35/384*x*x*f)
