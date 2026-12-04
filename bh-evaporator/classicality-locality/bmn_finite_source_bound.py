"""Uniform coherent comparison for the uncontinued finite-source scalar action.

The matrix matching is still conditional. The rectangle is a proof device,
not a continuation of the Hamiltonian outside the typical action sector.
"""

import numpy as np

from bmn_finite_source_symbol import finite_source_action_derivatives
from bmn_leading_orbit_shape import leading_shape
from bmn_resummed_orbit_bound import poisson_raw_moment, _positive_exp_upper


def finite_source_tangent_correction(setup, branch, edge_mask=(1., 1., 1.)):
    """Replace the classical source c7/c9 tangent, leaving finite-N and point terms."""
    from bmn_quantum_receiver_gate import orbital_chi
    from bmn_resummed_orbit_bound import resummed_action_derivatives
    from bmn_stokes_receiver_gate import orbital_derivatives

    if branch not in (0, 1) or setup['resummed_cap'] is None:
        raise ValueError('branch0/1 and resummed leading setup required')
    s, eta = setup['source_rank'], setup['eta']
    count, rank = branch+1, s//(branch+1)
    classical_c9 = -385*s*rank*rank/27648*eta**2.5
    plus, minus = np.zeros((3, 3)), np.zeros((3, 3))
    for index in (0, 1):
        a, b = setup['a'][index], setup['b'][index]
        row = setup['vectors'][index]
        full = finite_source_action_derivatives(a, b, rank, eta, count)[1]
        leading = resummed_action_derivatives(a, b, setup['c7'][index])[1]
        old_size = np.array([orbital_derivatives(a, 0., classical_c9)[0]*b*b,
                             2*orbital_chi(a, 0., classical_c9, a)*b])
        correction = edge_mask[index]*(full-leading-old_size)
        plus += correction[0]*np.outer(row, row)
        minus += correction[1]*np.outer(row, row)
    return plus, minus


def finite_source_hessian_bound(lower, upper, rank, reduced_mass=1., multiplicity=1):
    """Absolute Hessian bound on a positive action rectangle.

    This sufficient bound can reject a rectangle whose loose shape-argument
    bound exceeds one even though the finite-source action stays regular.
    """
    lower, upper = np.asarray(lower, dtype=float), np.asarray(upper, dtype=float)
    if (lower.shape != (2,) or upper.shape != (2,) or np.any(lower <= 0)
            or np.any(upper < lower) or rank <= 0 or reduced_mass <= 0 or multiplicity < 0):
        raise ValueError('positive action rectangle, rank and reduced mass required')
    radius = rank/6
    scale = 6/(reduced_mass*radius**2)
    lo, hi = scale*lower, scale*upper
    u0, w0 = lo
    u1, w1 = hi
    s0 = (u0+w0+1+np.sqrt((u0-w0)**2+2*(u0+w0)+1))/2
    separation = max(0., u0-w1, w0-u1)
    d0 = np.sqrt(separation**2+2*(u0+w0)+1)
    z1 = u1*w1/s0**2
    if z1 >= 1:
        raise ValueError('loose shape bound exceeds one; use a smaller rectangle')
    bs = np.array([[2*w1, u1+w1+1], [u1+w1+1, 2*u1]])/d0**3
    v = np.array([w1, u1])
    dz = v/s0**2+2*z1/s0
    ddz = (np.array([[0., 1.], [1., 0.]])/s0**2
           +2*(v[:, None]+v[None, :])/s0**3+6*z1/s0**2+2*z1*bs/s0)
    dlog = 2/lo+5.5/s0
    ddlog = np.diag(2/lo**2)+5.5*(bs/s0+1/s0**2)
    f, first, second = [leading_shape(z1, order) for order in (0, 1, 2)]
    coefficient = 35*rank*multiplicity/(384*radius**3)*u1*u1*w1*w1/s0**5.5
    hessian = coefficient*((np.outer(dlog, dlog)+ddlog)*f
                           +(np.outer(dlog, dz)+np.outer(dz, dlog)+ddz)*first
                           +np.outer(dz, dz)*second)*scale**2
    return dict(hessian=hessian, shape_upper=float(z1))


def poisson_rectangle_log_bound(lower_means, upper_means, lower, upper):
    """Four-tail union bound, uniform over the stated Poisson mean intervals."""
    amin, amax, lo, hi = [np.asarray(item, dtype=float) for item in
                         (lower_means, upper_means, lower, upper)]
    if (any(item.shape != (2,) for item in (amin, amax, lo, hi))
            or np.any(amin < 0) or np.any(amax < amin)
            or np.any(lo < 0) or np.any(hi <= lo)):
        raise ValueError('ordered nonnegative mean intervals and action rectangle required')
    logs = []
    for minimum, maximum, left, right in zip(amin, amax, lo, hi):
        low = 0.
        if left == 0:
            low = -np.inf
        elif minimum > left:
            delta = left/minimum-1
            low = -minimum*((1+delta)*np.log1p(delta)-delta)
        high = 0.
        if maximum == 0:
            high = -np.inf
        elif maximum < right:
            delta = right/maximum-1
            high = -maximum*((1+delta)*np.log1p(delta)-delta)
        logs.extend((low, high))
    return float(min(0., np.logaddexp.reduce(logs))), np.array(logs)


def finite_source_remainder_rate(a, b, shift_a, shift_b, rank, reduced_mass=1.,
                                 multiplicity=1, box_margin=.01):
    """Norm of H minus its affine tangent, uniformly on evolving coherent states."""
    if a <= 0 or b <= 0 or shift_a < 0 or shift_b < 0 or not 0 < box_margin < 1:
        raise ValueError('positive reference means, nonnegative shifts, margin in(0,1) required')
    nominal = np.array([a, b])
    shifts = np.array([shift_a, shift_b])
    lower, upper = (1-box_margin)*nominal, (1+box_margin)*nominal
    data = finite_source_hessian_bound(lower, upper, rank, reduced_mass, multiplicity)
    hessian = data['hessian']
    maxmean = nominal+shifts
    central2 = maxmean+shifts**2
    central4 = 3*maxmean**2+maxmean+4*shifts*maxmean+6*shifts**2*maxmean+shifts**4
    good = (.5*hessian[0, 0]*np.sqrt(central4[0])
            +hessian[0, 1]*np.sqrt(central2[0]*central2[1])
            +.5*hessian[1, 1]*np.sqrt(central4[1]))
    log_bad, logs = poisson_rectangle_log_bound(np.maximum(0., nominal-shifts), maxmean, lower, upper)
    value, gradient, _ = finite_source_action_derivatives(a, b, rank, reduced_mass, multiplicity)
    constant = value-gradient @ nominal
    radius = rank/6
    c2 = multiplicity*rank/(432*radius**7)*2.25*(6/reduced_mass)**2
    c1 = multiplicity*rank/(432*radius**7)*.5*radius**2*(6/reduced_mass)
    total = float(np.sum(maxmean))
    polynomial = (c2*poisson_raw_moment(total, 8)**.25+c1*poisson_raw_moment(total, 4)**.25
                  +sum(abs(g)*poisson_raw_moment(mean, 4)**.25 for g, mean in zip(gradient, maxmean)))
    bad = _positive_exp_upper(np.log(polynomial)+log_bad/4) if polynomial else 0.
    if constant:
        bad += _positive_exp_upper(np.log(abs(constant))+log_bad/2)
    return dict(rate=float(good+bad), good_rate=float(good), bad_rate=float(bad),
                log_bad=log_bad, individual_log_tails=logs,
                hessian_bounds=hessian, shape_upper=data['shape_upper'])
