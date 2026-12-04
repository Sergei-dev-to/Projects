"""One-loop on-shell SO(3) point-probe pair / orbital ellipticity vertex.

The source remains q=1/3. A rank-one probe displacement is tree harmonic,
so there is no nonlinear radial-source leg. Units R=M_11=mu=1.
"""

from fractions import Fraction

import numpy as np

from bmn_orbit_source_gate import su2_generators
from bmn_radial_orbit_vertex import gamma_matrices, shifted_loop_coefficient
from bmn_source_pair_vertex import source_pair_coefficient


def probe_mass_vertices(n, sector, direction=2, generators=None):
    """First y derivative and ydot_E vertex for K_i=J_i/3+y delta_id.

    direction is zero based in SO(3). The y^2 insertion is the identity.
    Flipping the physical convention for y flips BOTH linear vertices and
    leaves this pair coefficient unchanged.
    """
    if direction not in (0, 1, 2):
        raise ValueError('SO(3) direction must be 0, 1, or 2')
    generators = su2_generators(n) if generators is None else generators
    identity = np.eye(n, dtype=complex)
    scalar = (2/3)*generators[direction]
    if sector == 'ghost':
        return scalar, np.zeros_like(scalar)
    if sector == 'fermion':
        gamma = gamma_matrices()
        flux = -1j*gamma[0] @ gamma[1] @ gamma[2]/4
        static = (np.kron(scalar, np.eye(16))
                  + np.kron(identity, gamma[direction] @ flux + flux @ gamma[direction]))
        return static, np.kron(identity, gamma[direction])
    if sector != 'boson':
        raise ValueError('unknown determinant sector')
    static = np.kron(np.eye(10, dtype=complex), scalar)
    velocity = np.zeros_like(static)

    def block(i):
        return slice(i*n, (i+1)*n)

    i, j = ((1, 2), (2, 0), (0, 1))[direction]
    static[block(i+1), block(j+1)] -= 1j*identity
    static[block(j+1), block(i+1)] += 1j*identity
    velocity[block(0), block(direction+1)] = 2j*identity
    velocity[block(direction+1), block(0)] = -2j*identity
    return static, velocity


def probe_pair_vertices(n, sector, include_direct_quadratic=True,
                        include_source_leg=False, generators=None,
                        direction=2, include_velocity=True):
    """Positive harmonic y=z exp(2i omega t); exact tree oscillator."""
    if include_source_leg:
        raise ValueError('the rank-one probe has no nonlinear source leg')
    static, velocity = probe_mass_vertices(n, sector, direction, generators)
    linear = static - velocity/3 if include_velocity else static
    quadratic = [('direct_quadratic', np.eye(len(static), dtype=complex))]
    return linear, quadratic if include_direct_quadratic else []


def probe_pair_coefficient(n, inverse_power=7, exact=False, direction=2,
                           include_frequency_shifts=True, include_velocity=True,
                           include_direct_quadratic=True, ellipse_order=2):
    """Coefficient of z^2 epsilon^e/r^p in W, not an occupation or record."""
    def factory(rank, sector, direct, source_leg, generators):
        return probe_pair_vertices(rank, sector, direct, source_leg, generators,
                                   direction, include_velocity)

    return source_pair_coefficient(
        n, inverse_power, ellipse_order=ellipse_order, radial_order=2,
        include_frequency_shifts=include_frequency_shifts, include_source_leg=False,
        include_direct_quadratic=include_direct_quadratic, exact=exact,
        external_vertex_factory=factory)


def probe_pair_casimir_degree_bound(inverse_power, ellipse_order=2):
    """Each vertex has generator degree <=2-ydegree-edegree-radiusdegree.

    With two y legs, summing gives degree <=p-1-e (frequency order >=0).
    Rotational covariance contracts the two external SO(3) vectors to y^2.
    The remaining normalized source trace is a Casimir polynomial.
    """
    return (inverse_power-1-ellipse_order)//2


def ghost_probe_pair_resummed(n, inverse_power):
    """Independent scalar triangle/box calculation with Tr(J_d^2)=n C2/3."""
    c2 = Fraction(n*n-1, 4)

    def expanded_loop(harmonics):
        length = len(harmonics)
        result = Fraction()
        for order in (0, 2, 4, 6):
            remaining = inverse_power-(2*length-3)-order
            if remaining < 0 or remaining % 2:
                continue
            exponent = -Fraction(2*length-1+order, 2)
            binomial = Fraction(1)
            for i in range(remaining//2):
                binomial *= (exponent-i)/(i+1)
            result += (shifted_loop_coefficient(harmonics, order)*Fraction(1, 6)**order
                       *binomial*(c2/9)**(remaining//2))
        return result

    triangle = expanded_loop((4, -2, -2))
    box = (2*c2/27)*(2*expanded_loop((2, 2, -2, -2))
                      + expanded_loop((2, -2, 2, -2)))
    return -2*n*(triangle-box)


if __name__ == '__main__':
    for rank in (1, 2, 3, 4):
        for power in (1, 3, 5, 7):
            result = probe_pair_coefficient(rank, power, exact=True)
            print('rank', rank, 'power', power, 'coefficient', result['exact_total'], flush=True)
