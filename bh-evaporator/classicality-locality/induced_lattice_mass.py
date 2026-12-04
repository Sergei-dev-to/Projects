"""Unsubtracted shear response of a fixed-coordinate scalar lattice."""

import itertools
import json

import numpy as np


def response_coefficients(mass, grid=32, momentum=None, midpoint=True):
    """Per species/site, with nonzero-cosine limiting normalization."""
    if mass <= 0 or grid < 4:
        raise ValueError("Positive mass and at least four quadrature nodes required")
    theta = 2*np.pi*(np.arange(grid)+(0.5 if midpoint else 0))/grid
    ell = 4*np.sin(theta/2)**2
    l1 = ell[:, None, None]
    l2 = ell[None, :, None]
    l3 = ell[None, None, :]
    transverse_sum = l1+l2
    asymmetry_sq = (l2-l1)**2
    base = mass**2+transverse_sum+l3
    zero = positive_zero = stiffness = response = positive_shift = quartic = 0.
    for angle, l4 in zip(theta, ell):
        denominator = base+l4
        zero += np.mean(transverse_sum/denominator-asymmetry_sq/denominator**2)
        positive_zero += np.mean(
            (transverse_sum*(mass**2+l3+l4)+4*l1*l2)/denominator**2
        )
        stiffness += np.mean(2*asymmetry_sq*np.sin(angle)**2/denominator**4)
        quartic += np.mean(8*transverse_sum/denominator
                           -32*asymmetry_sq/denominator**2
                           -24*transverse_sum**2/denominator**2
                           +96*transverse_sum*asymmetry_sq/denominator**3
                           -48*asymmetry_sq**2/denominator**4)
        if momentum is not None:
            plus = base+4*np.sin((angle+momentum)/2)**2
            minus = base+4*np.sin((angle-momentum)/2)**2
            response += np.mean(transverse_sum/denominator
                                -0.5*asymmetry_sq/denominator*(1/plus+1/minus))
            positive_shift += np.mean(0.5*asymmetry_sq*(1/denominator-1/plus)**2)
    result = {"mass": mass, "grid": grid, "zero_response": float(zero/grid),
              "positive_zero": float(positive_zero/grid),
              "stiffness": float(stiffness/grid),
              "uniform_fourth_derivative": float(quartic/grid)}
    if momentum is not None:
        result["momentum"] = momentum
        result["response"] = float(response/grid)
        phat_sq = 4*np.sin(momentum/2)**2
        result["subtracted_slope"] = float((response-zero)/(grid*phat_sq))
        result["massless_covariance_ratio"] = float(stiffness*phat_sq/response)
        result["positive_shift_increment"] = float(positive_shift/grid)
    return result


def finite_determinant_action(mass, length, amplitude, frequency=1):
    """Independent finite matrix log determinant, per scalar and site.

    Fourier transform only the three spatial coordinates; retain the full
    time-direction matrix for each block. No response expansion is used.
    """
    if mass <= 0 or length < 3 or not 0 <= frequency < length:
        raise ValueError("Positive mass and a valid periodic mode are required")
    ell = 4*np.sin(np.pi*np.arange(length)/length)**2
    profile = amplitude*np.cos(2*np.pi*frequency*np.arange(length)/length)
    laplacian = 2*np.eye(length)-np.roll(np.eye(length), 1, axis=0)
    laplacian -= np.roll(np.eye(length), -1, axis=0)
    action = 0.
    for l1, l2, l3 in itertools.product(ell, repeat=3):
        diagonal = mass**2+np.exp(-2*profile)*l1+np.exp(2*profile)*l2+l3
        sign, logdet = np.linalg.slogdet(laplacian+np.diag(diagonal))
        if sign <= 0:
            raise ArithmeticError("Scalar operator must remain positive")
        action += logdet
    return float(action/(2*length**4))


def determinant_curvature(mass, length, frequency=1, step=0.001):
    plus = finite_determinant_action(mass, length, step, frequency)
    zero = finite_determinant_action(mass, length, 0., frequency)
    minus = finite_determinant_action(mass, length, -step, frequency)
    return (plus-2*zero+minus)/step**2


if __name__ == "__main__":
    for mass in (0.001, 1., 8.):
        for grid in (16, 32, 64):
            print(json.dumps(response_coefficients(mass, grid, momentum=0.05)))
