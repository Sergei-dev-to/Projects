"""Near-zone audit of the ideal point-curvature memory readout.

Leading nonrelativistic mass quadrupole, not a full source/apparatus model.
Times and radius have the same units (c=1). Keep the pulse width finite.
"""

import numpy as np
from numpy.polynomial.legendre import leggauss

from point_curvature_readout import curvature_green


def pulse_integrals(u, width=1.):
    """Return h', h, H=step*h, J=u_+*h, P=u_+^2*h for a triangle h."""
    if not np.isfinite(width) or width <= 0:
        raise ValueError("width must be finite and positive")
    u = np.asarray(u, dtype=float)
    if np.any(~np.isfinite(u)):
        raise ValueError("finite times required")
    x = u/width
    left = np.clip(x+1, 0, 1)
    right = np.clip(x, 0, 1)
    hp = np.where((x > -1) & (x < 0), 1.,
                  np.where((x > 0) & (x < 1), -1., 0.))/width**2
    h = np.maximum(1-abs(x), 0)/width
    H = .5*left**2 + right - .5*right**2
    J = np.where(x < 0, left**3/6,
                 np.where(x < 1, 1/6+x/2+x*x/2-x**3/6, x))*width
    P = np.where(x < 0, left**4/12,
                 np.where(x < 1, 1/12+x/3+x*x/2+x**3/3-x**4/12,
                          x*x+1/6))*width**2
    return np.array([hp, h, H, J, P])


def quadrupole_gram(before, after, radius, width=1., order=80):
    """Dual Gram matrix of [h', 2h/r, 3H/r^2, 3J/r^3, 3P/(2r^4)].

    The physical mean is -C_D/(2r) times their sum. This finite-interval
    calculation must not be extrapolated beyond source/multipole validity.
    """
    if (not all(np.isfinite(x) for x in (before, after, radius, width))
            or min(before, after) < width or radius <= 0 or width <= 0
            or order < 2):
        raise ValueError("finite positive scales, pulse contained, order >= 2 required")
    nodes, weights = leggauss(order)
    edges = [-width, 0., width, after]
    points, quadrature = [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        if hi > lo:
            points.append((hi+lo)/2+(hi-lo)*nodes/2)
            quadrature.append((hi-lo)*weights/2)
    points = np.concatenate(points)
    quadrature = np.concatenate(quadrature)
    weighted = pulse_integrals(points, width)*quadrature
    weighted *= np.array([1., 2/radius, 3/radius**2,
                          3/radius**3, 1.5/radius**4])[:, None]
    kernel = curvature_green(points[:, None], points[None, :], before, after)
    return weighted @ kernel @ weighted.T


def diagnostics(gram):
    radiation = gram[0, 0]
    correction = np.sum(gram[1:, 1:])
    cross = np.sum(gram[0, 1:])
    return dict(radiation=radiation,
                correction_norm_ratio=np.sqrt(correction/radiation),
                radiation_filter_fractional_shift=cross/radiation,
                full_squared_norm_ratio=np.sum(gram)/radiation)


if __name__ == "__main__":
    print("L=4, width=1, r=10000; leading quadrupole, ideal point receiver")
    print("T       correction/radiation norm   old-filter shift   full/radiation Q")
    for after in (16., 64., 256., 1024., 2048.):
        d = diagnostics(quadrupole_gram(4., after, 10000.))
        print(f"{after:5g} {d['correction_norm_ratio']:27.8f} "
              f"{d['radiation_filter_fractional_shift']:18.8f} "
              f"{d['full_squared_norm_ratio']:18.8f}")
