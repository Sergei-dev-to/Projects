"""Resonant quartic normal form of the native diagonal ell-one sector.

The exact classical ansatz X_i=a_i L_i has flat diagonal kinetic energy.
Its quantization is not asserted to be an invariant full-matrix subspace.
Coefficients use unit kinetic mass; restore the common inertia separately.
"""
import json
from functools import lru_cache
import sympy as sp


def poisson(f, g, z, bars):
    return sp.expand(-sp.I*sum(sp.diff(f, a)*sp.diff(g, b)-sp.diff(f, b)*sp.diff(g, a)
                                for a, b in zip(z, bars)))


def quartic_normal_form(h3, h4, z, bars, omega):
    variables = (*z, *bars)
    chi = 0
    for powers, value in sp.Poly(h3, *variables).terms():
        imbalance = sum(powers[:len(z)])-sum(powers[len(z):])
        if imbalance == 0:
            raise ValueError('This cubic solver requires nonresonant monomials.')
        chi += sp.I*value/(omega*imbalance)*sp.prod(v**p for v, p in zip(variables, powers))
    transformed = sp.expand(h4+poisson(h3, chi, z, bars)/2)
    resonant = 0
    for powers, value in sp.Poly(transformed, *variables).terms():
        if sum(powers[:len(z)]) == sum(powers[len(z):]):
            resonant += sp.simplify(value)*sp.prod(v**p for v, p in zip(variables, powers))
    return dict(generator=sp.expand(chi), quartic=sp.expand(resonant))


@lru_cache(None)
def calculate():
    r, u, v = sp.symbols('r u v', real=True)
    x = r/sp.sqrt(3)+u/sp.sqrt(2)+v/sp.sqrt(6)
    y = r/sp.sqrt(3)-u/sp.sqrt(2)+v/sp.sqrt(6)
    z_coordinate = r/sp.sqrt(3)-2*v/sp.sqrt(6)
    # Expansion of V=.5 sum_(i<j) a_i^2 a_j^2-2 a_1 a_2 a_3 about a_i=1.
    h3 = sum(a*a*b+a*b*b for a, b in ((x, y), (x, z_coordinate), (y, z_coordinate)))-2*x*y*z_coordinate
    h4 = (x*x*y*y+x*x*z_coordinate*z_coordinate+y*y*z_coordinate*z_coordinate)/2
    z = sp.symbols('zr zu zv')
    bars = sp.symbols('br bu bv')
    omega = sp.sqrt(2)
    substitution = {q: (a+b)/sp.sqrt(2*omega) for q, a, b in zip((r, u, v), z, bars)}
    cubic = sp.expand(h3.subs(substitution))
    quartic = sp.expand(h4.subs(substitution))
    result = quartic_normal_form(cubic, quartic, z, bars, omega)
    return dict(**result, cubic=cubic, bare_quartic=quartic, z=z, bars=bars, omega=omega)


def report():
    result = calculate()
    zr, zu, zv = result['z']
    br, bu, bv = result['bars']
    polynomial = sp.Poly(result['quartic'], *result['z'], *result['bars'])
    monomials = dict(radial_self=zr**2*br**2, radial_shape_cross=zr*br*zu*bu,
                     radial_pair_to_shape=zr**2*bu**2, shape_self=zu**2*bu**2)
    return dict(coefficients={key: str(polynomial.coeff_monomial(value)) for key, value in monomials.items()},
        radial_action_bracket=str(poisson(zr*br, result['quartic'], result['z'], result['bars'])),
        quartic=str(result['quartic']),
        interpretation='Native invariant classical diagonal sector, unit kinetic mass. '
        'Resonant interaction includes virtual cubic terms, not a full quantum truncation or record result.')


if __name__ == '__main__':
    print(json.dumps(report(), indent=2))
