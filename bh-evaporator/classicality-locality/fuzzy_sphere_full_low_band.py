"""Full six-coordinate ell-one classical symbol through quartic order.

Uses the symmetric matrix slice M=I+Q for X_i=M_ia L_a. Unit-inertia
coefficients; the full matrix quantum bath is not removed by this symbol.
"""
import json
from functools import lru_cache
import numpy as np
import sympy as sp
from fuzzy_sphere_diagonal_normal_form import quartic_normal_form


def symmetric_basis():
    matrices = [sp.eye(3)/sp.sqrt(3), sp.diag(1, -1, 0)/sp.sqrt(2),
                sp.diag(1, 1, -2)/sp.sqrt(6)]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        matrix = sp.zeros(3)
        matrix[i, j] = matrix[j, i] = 1/sp.sqrt(2)
        matrices.append(matrix)
    return matrices


def numerical_coefficients(q, p):
    t1, t2, t3 = np.trace(q), np.trace(q @ q), np.trace(q @ q @ q)
    commutator = q @ p-p @ q
    return dict(cubic=float(2*t1*t2-5*t3/3-t1**3/3),
        potential_quartic=float((t2*t2-np.trace(q @ q @ q @ q))/4),
        kinetic_quartic=float(np.sum(commutator**2)/8))


@lru_cache(None)
def calculate():
    basis = symmetric_basis()
    coordinates = sp.symbols('q0:6')
    momenta = sp.symbols('p0:6')
    q = sum((a*b for a, b in zip(coordinates, basis)), sp.zeros(3))
    p = sum((a*b for a, b in zip(momenta, basis)), sp.zeros(3))
    t1, t2, t3 = sp.trace(q), sp.trace(q*q), sp.trace(q*q*q)
    cubic = sp.expand(2*t1*t2-5*t3/3-t1**3/3)
    commutator = q*p-p*q
    kinetic = sp.expand(-sp.trace(commutator*commutator)/8)
    quartic = sp.expand((t2*t2-sp.trace(q*q*q*q))/4+kinetic)
    z, bars, omega = sp.symbols('z0:6'), sp.symbols('b0:6'), sp.sqrt(2)
    substitution = {q: (a+b)/sp.sqrt(2*omega) for q, a, b in zip(coordinates, z, bars)}
    substitution.update({p: -sp.I*sp.sqrt(omega/2)*(a-b) for p, a, b in zip(momenta, z, bars)})
    bare_quartic = sp.expand(quartic.subs(substitution))
    result = quartic_normal_form(sp.expand(cubic.subs(substitution)), bare_quartic, z, bars, omega)
    return dict(**result, z=z, bars=bars, omega=omega, coordinate_cubic=cubic,
                coordinate_kinetic_quartic=kinetic, bare_quartic=bare_quartic)


def report():
    result = calculate()
    z, b = result['z'], result['bars']
    polynomial = sp.Poly(result['quartic'], *z, *b)
    return dict(radial_self=str(polynomial.coeff_monomial(z[0]**2*b[0]**2)),
        radial_shape_cross=[str(polynomial.coeff_monomial(z[0]*b[0]*z[i]*b[i])) for i in range(1, 6)],
        radial_pair_conversion=[str(polynomial.coeff_monomial(z[0]**2*b[i]**2)) for i in range(1, 6)],
        resonant_monomials=len(polynomial.terms()),
        interpretation='All six physical ell-one directions and reduced kinetic quartic symbol. '
        'No full quantum bath/ordering or finite-time record admission.')


if __name__ == '__main__':
    print(json.dumps(report(), indent=2))
