"""Leading ordinary-memory record budget on a supplied radiation boundary.

Not an emergent-gravity model or a finite-radius detector simulation.
Masses use the unreduced Planck mass; velocities use c.
"""

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import ndtri

from memory_scale_readout import triangular_asymmetric_optimum


def tt_projection(tensor, direction):
    tensor = np.asarray(tensor, dtype=float)
    direction = np.asarray(direction, dtype=float)
    if tensor.shape != (3, 3) or direction.shape != (3,):
        raise ValueError("require a 3x3 tensor and a three-vector")
    if not np.all(np.isfinite(tensor)) or not np.all(np.isfinite(direction)):
        raise ValueError("inputs must be finite")
    if not np.allclose(tensor, tensor.T) or not np.isclose(direction @ direction, 1.):
        raise ValueError("require a symmetric tensor and a unit direction")
    projector = np.eye(3)-np.outer(direction, direction)
    projected = projector @ tensor @ projector
    return projected-projector*np.trace(projected)/2


def pair_memory_tensor(direction, angle, beta, relativistic=True):
    """Difference C/(8 G m beta^2) for outgoing axes z and (sin a,0,cos a).

    Common incoming momenta cancel. Relativistic=True retains the exact
    massive-particle leading soft factor, not nonlinear gravitational memory.
    """
    if not np.isfinite(angle) or not np.isfinite(beta) or not 0 <= beta < 1:
        raise ValueError("require a finite angle and 0 <= beta < 1")
    direction = np.asarray(direction, dtype=float)
    a = np.array([0., 0., 1.])
    b = np.array([np.sin(angle), 0., np.cos(angle)])
    if relativistic:
        gamma = 1/np.sqrt(1-beta**2)
        tensor = gamma*(np.outer(a, a)/(1-beta**2*(direction @ a)**2)
                        - np.outer(b, b)/(1-beta**2*(direction @ b)**2))
    else:
        tensor = np.outer(a, a)-np.outer(b, b)
    return tt_projection(tensor, direction)


def angular_norm(angle, beta=0., relativistic=True, order=32):
    """Solid-angle integral of the squared normalized memory tensor."""
    if order < 2:
        raise ValueError("quadrature order must be at least two")
    nodes, weights = leggauss(order)
    phi = 2*np.pi*np.arange(2*order)/(2*order)
    total = 0.
    for z, weight in zip(nodes, weights):
        radius = np.sqrt(1-z*z)
        for azimuth in phi:
            direction = [radius*np.cos(azimuth), radius*np.sin(azimuth), z]
            value = pair_memory_tensor(direction, angle, beta, relativistic)
            total += weight*np.sum(value*value)*np.pi/order
    return float(total)


def nonrelativistic_amplitude_squared(mass_planck, beta, angle):
    """Full-sphere A^2 to leading nonrelativistic order."""
    if (not np.all(np.isfinite([mass_planck, beta, angle]))
            or mass_planck < 0 or not 0 <= beta < 1):
        raise ValueError("require nonnegative finite mass and 0 <= beta < 1")
    return float(128/5*mass_planck**2*beta**4*np.sin(angle)**2)


def record_thresholds(error):
    """Necessary quantum Q and sufficient ideal linear Q per fragment."""
    if not np.isfinite(error) or not 0 < error < .5:
        raise ValueError("target error must lie strictly between zero and one half")
    return float(-4*np.log(4*error*(1-error))), float(4*ndtri(error)**2)


def mass_thresholds(records, beta, angle, before, after, error=.05):
    """Per-particle m/m_P thresholds for equal-norm ideal angular fragments.

    First is necessary even with arbitrary measurements; second suffices
    for optimal linear readout. Assumes nonrelativistic source kinematics.
    """
    if not isinstance(records, (int, np.integer)) or records < 1:
        raise ValueError("record count must be a positive integer")
    unit_q = (nonrelativistic_amplitude_squared(1., beta, angle)
              * triangular_asymmetric_optimum(before, after))
    required = np.asarray(record_thresholds(error))*records
    if unit_q == 0:
        return np.inf, np.inf
    return tuple(np.sqrt(required/unit_q))


if __name__ == "__main__":
    print("Ordinary memory, orthogonal outgoing axes, pre-event baseline=4 tau")
    print("Infinite future access, equal-norm ideal angular fragments, error=.05")
    print(" beta   records    necessary m/m_P    linear-sufficient m/m_P")
    for beta in (.1, .01, .001):
        for count in (1, 10, 100):
            low, high = mass_thresholds(count, beta, np.pi/2, 4., np.inf)
            print(f"{beta:6g} {count:9d} {low:18.6f} {high:26.6f}")
