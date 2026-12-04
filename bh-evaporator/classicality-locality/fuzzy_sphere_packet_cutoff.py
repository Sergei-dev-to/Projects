"""Gaussian cutoff budgets conditional on a separately admitted slice radius."""
import json
import numpy as np
from scipy.special import gammaincc, gammaln
from fuzzy_sphere_smooth_preparation import smooth_step
from fuzzy_sphere_physical_modes import physical_modes


def cutoff(q, inner_radius, outer_radius):
    """C-infinity radial cutoff and its Cartesian gradient/Hessian."""
    if not 0 < inner_radius < outer_radius:
        raise ValueError('Require 0 < inner_radius < outer_radius.')
    q = np.asarray(q, dtype=float)
    width = outer_radius**2-inner_radius**2
    t = (outer_radius**2-q @ q)/width
    value, first = smooth_step(np.asarray([t]))
    value, first = float(value[0]), float(first[0])
    second = 0.
    if 0 < t < 1 and first != 0:
        a1 = 1/t**2+1/(1-t)**2
        a2 = -2/t**3+2/(1-t)**3
        second = first*((1-2*value)*a1+a2/a1)
    gradient = -2*first*q/width
    hessian = 4*second*np.outer(q, q)/width**2-2*first*np.eye(len(q))/width
    return value, gradient, hessian


def isotropic_tail_moment(dimension, variance_bound, radius, power=0):
    """Upper bound on E[||Z||^(2k) 1_{||Z||>=radius}] for cov(Z)<=v I."""
    if dimension < 1 or int(dimension) != dimension or variance_bound <= 0 or radius < 0 or power < 0 or int(power) != power:
        raise ValueError('Require positive dimension/variance and nonnegative radius/integer power.')
    shape = dimension/2
    log_moment = power*np.log(2*variance_bound)+gammaln(shape+power)-gammaln(shape)
    return float(np.exp(log_moment)*gammaincc(shape+power, radius**2/(2*variance_bound)))


def packet_budget(n=6, kappa=4., inner_radius=.1, mean_offset=0., maximum_power=7):
    """Unstrained vacuum budget in Y=X/kappa coordinates; radius NOT certified."""
    if kappa <= 0 or inner_radius <= 0 or mean_offset < 0:
        raise ValueError('Require positive kappa/radius and nonnegative center displacement.')
    eigenvalues = np.linalg.eigvalsh(physical_modes(n)['physical'])
    omega_min = np.sqrt(np.min(eigenvalues))
    h = 1/(n*kappa**3)
    variance = h/(2*omega_min)
    clearance = max(0., inner_radius-mean_offset)
    tail = isotropic_tail_moment(len(eigenvalues), variance, clearance)
    # Stable evaluation of sqrt(2 - 2 sqrt(1-tail)).
    norm_bound = np.sqrt(2*tail/(1+np.sqrt(max(0., 1-tail))))
    return dict(n=n, kappa=kappa, h=h, inner_radius=inner_radius,
        mean_offset=mean_offset, dimension=len(eigenvalues), variance_bound=variance,
        outside_probability_bound=tail, normalized_cutoff_norm_error_bound=float(norm_bound),
        centered_tail_moment_bounds=[isotropic_tail_moment(len(eigenvalues), variance, clearance, k)
                                     for k in range(maximum_power+1)],
        interpretation='Conditional Gaussian budget only; no numerical slice-radius certificate, prepared covariance, or evolution bound.')


if __name__ == '__main__':
    print(json.dumps([packet_budget(kappa=k) for k in (4., 8., 16.)], indent=2))
