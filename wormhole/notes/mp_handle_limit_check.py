"""Numerical checks for the charged, thin-shell handle separation limit.

Run with: python wormhole/notes/mp_handle_limit_check.py
Requires numpy. No files are written. These checks do not evolve a wormhole.
"""

import numpy as np
from numpy.polynomial.legendre import leggauss


def surface_energies(m, separation, radius, order=320):
    """Coordinate ADM surface integral and Euclidean-reference Brown--York.

    The sphere is centered on the first center. The other center lies on its
    positive polar axis. Brown--York uses an isometric embedding as a surface
    of revolution, whose existence here is checked at quadrature nodes.
    """
    if not (m > 0 and 0 < radius < separation):
        raise ValueError("Require m > 0 and 0 < radius < separation")
    x, weights = leggauss(order)
    theta = (x + 1) * np.pi / 2
    weights = weights * np.pi / 2
    sn, cs = np.sin(theta), np.cos(theta)
    d, r = separation, radius
    distance = np.sqrt(d * d + r * r - 2 * d * r * cs)
    potential = 1 + m / r + m / distance
    radial_derivative = -m / r**2 - m * (r - d * cs) / distance**3
    theta_derivative = -m * d * r * sn / distance**3
    theta_second = (
        -m * d * r * cs / distance**3
        + 3 * m * d**2 * r**2 * sn**2 / distance**5
    )

    finite_adm = -r**2 / 2 * np.dot(
        weights, potential * radial_derivative * sn
    )
    ratio = r / d
    finite_adm_exact = (
        m + m**2 / r + m**2 / d
        - m**2 / (2 * d) * (ratio / (1 - ratio**2) - np.arctanh(ratio))
    )
    adm_error_bound = m**2 / r + m**2 / d + m**2 * r**3 / (3 * (d - r)**4)

    # Intrinsic sphere metric: b(theta)^2 (dtheta^2 + sin(theta)^2 dphi^2).
    b = r * potential
    bp = r * theta_derivative
    bpp = r * theta_second
    cylindrical_radius = b * sn
    rp = bp * sn + b * cs
    rpp = bpp * sn + 2 * bp * cs - b * sn
    radicand = b**2 - rp**2
    if np.any(radicand <= 0):
        raise ValueError("The assumed surface-of-revolution embedding failed")
    zp = -np.sqrt(radicand)
    zpp = -(b * bp - rp * rpp) / np.sqrt(radicand)
    h_reference = (zp * rpp - rp * zpp) / b**3 - zp / (cylindrical_radius * b)
    reference_integral = 2 * np.pi * np.dot(
        weights, h_reference * b * cylindrical_radius
    )
    # Exact integral of the physical H, from the harmonic mean-value identity.
    physical_integral = 8 * np.pi * r * (1 + m / d)
    brown_york = (reference_integral - physical_integral) / (8 * np.pi)

    assert np.isclose(finite_adm, finite_adm_exact, rtol=1e-10, atol=1e-11)
    assert abs(finite_adm_exact - m) <= adm_error_bound + 1e-12
    return brown_york, finite_adm_exact, adm_error_bound


def check_shell(m, radius, separation, order=256):
    x, weights = leggauss(order)
    a, d = radius, separation
    if d <= 2 * a:
        raise ValueError("Excised balls must be disjoint")
    distance = np.sqrt(d * d + a * a - 2 * d * a * x)
    potential = 1 + m / a + m / distance
    derivative = -m / a**2 - m * (a - d * x) / distance**3
    pressure = 1 / (4 * np.pi * a * potential)
    charge_density = -derivative / (2 * np.pi * potential**2)
    energy_density = -1 / (2 * np.pi * a * potential) + charge_density
    area_weight = 2 * np.pi * weights * a**2 * potential**2
    charge = np.dot(area_weight, charge_density)
    proper_energy = np.dot(area_weight, energy_density)
    assert np.all(energy_density < 0)
    assert np.all(charge_density > 0)
    assert np.isclose(charge, 2 * m, atol=1e-12)
    assert np.isclose(proper_energy, -2 * a * (1 + m / d), atol=1e-12)
    assert np.max(abs(energy_density - charge_density + 2 * pressure)) < 1e-12


if __name__ == "__main__":
    m, a = 0.5, 1.0
    print("m=0.5, excision radius a=1; common ADM mass=1; R=sqrt(a D)")
    print(" D       R       Brown-York       ADM surface      ADM error bound")
    for d in [4.0, 9.0, 16.0, 25.0, 100.0, 400.0]:
        r = np.sqrt(a * d)
        assert a < r < d - a
        by, adm, bound = surface_energies(m, d, r)
        by_lower_order, _, _ = surface_energies(m, d, r, order=160)
        assert abs(by - by_lower_order) < 1e-9
        check_shell(m, a, d)
        print(f"{d:6.1f}  {r:6.2f}  {by:.12f}  {adm:.12f}  {bound:.10f}")
    print("All quadrature, analytic-integral, bound, and shell checks passed.")
