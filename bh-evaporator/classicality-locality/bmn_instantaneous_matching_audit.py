"""Failure controls for treating an instantaneous BMN mass sum as full dynamics.

These artifacts are not corrections to insert into the receiver Hamiltonian.
"""

from functools import lru_cache

import sympy as sp


@lru_cache(maxsize=6)
def instantaneous_rank_coefficient(power, circular=False):
    """Exact coefficient of n^-power at r=n*rho,v=n*q in the mass sum.

    Paired roots give polynomial traces with no numerical cancellation.
    Power counting bounds the required square-root expansion order.
    """
    if power not in (2, 4, 6):
        raise ValueError('implemented inverse rank powers are2,4,6')
    n, rho, q = sp.symbols('n rho q', real=True)
    v = n*rho/6 if circular else n*q
    result = 0
    for order in range(1, power+3):
        degree = 2*order-power-1
        if degree < 0:
            continue
        trace = ((n+2)*(n/18+sp.Rational(1, 36))**order
                 +(n-2)*(-n/18+sp.Rational(1, 36))**order
                 -n*(-sp.Rational(1, 36))**order)
        trace += 2*n*sum(sp.binomial(order, j)*(-sp.Rational(1, 72))**(order-j)
                        *(sp.Rational(1, 5184)-4*v*v)**(j//2) for j in range(0, order+1, 2))
        trace -= 4*sum((n+sign)*sum(sp.binomial(order, j)
                      *(sign*n/36+sp.Rational(1, 144))**(order-j)*(-v*v)**(j//2)
                      for j in range(0, order+1, 2)) for sign in (-1, 1))
        coefficient = sp.Poly(sp.expand(trace), n).coeff_monomial(n**degree)
        result += (sp.binomial(sp.Rational(1, 2), order)
                   *(rho*rho+sp.Rational(1, 36))**(sp.Rational(1, 2)-order)*coefficient)
    return sp.factor(result)


def subleading_instantaneous_coefficient(rho, q):
    """Coefficient of n^-4, not the full finite-rank effective action."""
    return (45*(36*q*q-rho*rho)*(4408992*q**4-54432*q*q*rho*rho-1512*q*q
                                -2106*rho**4+72*rho*rho+1)
            /(8*(36*rho*rho+1)**5.5))


def circular_artifact_coefficient(rho):
    """First nonzero circular mass-sum term: n^-6 times this coefficient."""
    return -21*rho*rho*(45*rho*rho+2)/(32*(36*rho*rho+1)**5.5)


def quadratic_orbit_artifact_coefficient(rho):
    """Coefficient of n^-4*(epsilon/n)^2 in the instantaneous orbit average."""
    return 1890*rho*rho*(117*rho*rho+1)/(36*rho*rho+1)**5.5


if __name__ == '__main__':
    print('instantaneous n^-4:', instantaneous_rank_coefficient(4))
    print('circular n^-4:', instantaneous_rank_coefficient(4, circular=True))
    print('circular n^-6:', instantaneous_rank_coefficient(6, circular=True))
    print('quadratic artifact coefficient at rho=5/3:', quadratic_orbit_artifact_coefficient(5/3))
