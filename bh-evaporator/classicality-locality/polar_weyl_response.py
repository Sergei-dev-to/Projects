"""Clean BdG response benchmark, not a detector-record or gravity model."""

import numpy as np
from numpy.polynomial.legendre import leggauss


def crossover(x):
    """Angular integral for the narrow nodal-ring shell approximation."""
    x = float(x)
    if not np.isfinite(x) or x < 0:
        raise ValueError("x must be finite and nonnegative")
    if x == 0:
        return 0.0
    if x < 0.02:
        y = x*x
        return x**3 * (8 / 15 + y * (4 / 35 + y * (1 / 21
                       + y * (5 / 198 + y * 35 / 2288))))
    if x >= 1:
        return np.pi * (1 - 3 / (4 * x*x))
    angle = np.arcsin(x)
    i2 = angle / 2 - np.sin(2 * angle) / 4
    i4 = 3 * angle / 8 - np.sin(2 * angle) / 4 + np.sin(4 * angle) / 32
    return 4 * (i2 - i4 / (x*x))


def _validate(omega, b, c, p_f, mass):
    if not all(np.isfinite(v) for v in (omega, b, c, p_f, mass)):
        raise ValueError("parameters must be finite")
    if omega <= 0 or p_f <= 0 or mass <= 0 or not 0 <= b < c:
        raise ValueError("require omega,p_f,mass>0 and 0<=b<c")


def shell_spectral(omega, b, c=0.8, p_f=10.0, mass=1.0):
    """Integral |<+|p_y tau_y|->|^2 delta(omega-2E) d^3p/(2pi)^3.

    One formal BdG block per momentum; physical Nambu/spin multiplicities
    are deliberately not assigned. Requires omega,b*p_f << c*p_f,E_F.
    """
    _validate(omega, b, c, p_f, mass)
    shape = np.pi if b == 0 else crossover(omega / (2 * b * p_f))
    return p_f**3 * omega * shape / (16 * np.pi**2 * c * (p_f / mass))


def full_response(omega, b, c=0.8, p_f=10.0, mass=1.0, order=80):
    """Exact-band spectral integral and its weighted transverse velocity.

    The two on-shell radial roots are integrated analytically. A sine
    angular substitution cancels the root-coalescence endpoint singularity.
    """
    _validate(omega, b, c, p_f, mass)
    if omega >= p_f*p_f / mass:
        raise ValueError("omega must be below p_f^2/mass for this chart")
    if not isinstance(order, int) or order < 4:
        raise ValueError("quadrature order must be an integer >=4")
    root = np.sqrt(p_f**4 - mass*mass * omega*omega)
    a_low = omega*omega / (2 * (p_f*p_f + root))
    a_high = (p_f*p_f + root) / (2 * mass*mass)
    if a_low >= c*c:
        raise ValueError("frequency exceeds the transverse angular chart")
    phi_max = np.pi / 2 if b*b <= a_low else np.arcsin(np.sqrt(a_low) / b)
    nodes, weights = leggauss(order)
    phi = (nodes[:, None] + 1) * phi_max / 2
    theta = (nodes[None, :] + 1) * np.pi / 4
    s2 = np.sin(phi)**2
    base = b*b * s2
    slope = c*c - base
    mu_max2 = (a_low - base) / slope
    mu2 = mu_max2 * np.sin(theta)**2
    a = base + slope * mu2
    discriminant_root = 2 * mass * np.sqrt(
        (a_low - base) * np.cos(theta)**2 * (a_high - a))
    common = omega / (4 * np.sqrt(slope * (a_high - a)))
    values = np.zeros_like(a)
    velocity_values = np.zeros_like(a)
    for sign in (-1, 1):
        u = p_f*p_f - 2 * mass*mass * a + sign * mass * discriminant_root
        py2 = u * (1 - mu2) * s2
        matrix_element2 = py2 * (1 - 4 * b*b * py2 / (omega*omega))
        density = common * np.sqrt(u) * matrix_element2
        xi = -mass * a + sign * discriminant_root / 2
        vy2 = py2 * (xi / mass + b*b)**2 / (omega / 2)**2
        values += density
        velocity_values += density * vy2
    measure = weights[:, None] * weights[None, :] * phi_max * np.pi / 8
    total = np.sum(values * measure)
    return {"spectral": float(8 * total / (2 * np.pi)**3),
            "mean_vy2": float(np.sum(velocity_values * measure) / total)}


def full_spectral(omega, b, c=0.8, p_f=10.0, mass=1.0, order=80):
    """Spectral density alone; see full_response for the convention."""
    return full_response(omega, b, c, p_f, mass, order)["spectral"]


def bdg(momentum, b, c=0.8, p_f=10.0, mass=1.0):
    """Hermitian two-level Hamiltonian in the supplied laboratory frame."""
    px, py, pz = np.asarray(momentum, dtype=float)
    xi = (px*px + py*py + pz*pz - p_f*p_f) / (2 * mass)
    return np.array([[xi, c*px - 1j*b*py],
                     [c*px + 1j*b*py, -xi]])


def transverse_cone_ratio(energy, b, mass=1.0):
    """Full/linear energy at p=(0,energy/b,p_f), for b>0."""
    if not all(np.isfinite(v) for v in (energy, b, mass)):
        raise ValueError("parameters must be finite")
    if energy < 0 or b <= 0 or mass <= 0:
        raise ValueError("require energy>=0 and b,mass>0")
    return np.hypot(1.0, energy / (2 * mass * b*b))
