"""Two native probes: invariant comparison with recoil and mutual interaction.

Bounds apply to the specified orbital/radial normal form, not full BMN.
The comparison is a passive three-mode network for each polarization,
including the dynamical source center. No independent-receiver assumption.
"""

import numpy as np
from scipy.linalg import expm

from bmn_quantum_receiver_gate import orbital_chi, resonant_g
from bmn_source_pair_vertex import radial_pair_normal_form_g
from bmn_stokes_receiver_gate import orbital_derivatives
from bmn_resummed_orbit_bound import resummed_action_derivatives, resummed_remainder_rate
from bmn_finite_source_bound import finite_source_tangent_correction, finite_source_remainder_rate


def pair_setup(source_rank, radius_ratio=2., distance_ratio=10., ellipticity=.1,
               include_ellipse6=False, resummed_cap=None, finite_source=False):
    if not isinstance(source_rank, int) or source_rank < 2 or source_rank % 2:
        raise ValueError('positive even source rank required')
    if radius_ratio <= 1 or distance_ratio <= 0 or not 0 < ellipticity < 1:
        raise ValueError('radius ratio >1, positive distance, ellipticity in (0,1) required')
    if resummed_cap is not None and (include_ellipse6 or not ellipticity**2 < resummed_cap < 1):
        raise ValueError('resummation requires ellipticity^2<cap<1 and replaces the ellipse6 option')
    if finite_source and resummed_cap is None:
        raise ValueError('finite source requires a resummed mutual-point edge')
    s, rho = source_rank, radius_ratio
    radius = distance_ratio*s/6
    eta = s/(s+1)
    vectors = np.array([[-np.sqrt(1/(s+1)), np.sqrt(eta), 0.],
                        [-np.sqrt(1/(s+1)), 0., np.sqrt(eta)],
                        [0., -1/np.sqrt(2), 1/np.sqrt(2)]])
    plus = np.array([0., radius/np.sqrt(6), rho*radius/np.sqrt(6)])
    minus = ellipticity*plus
    a, b = (vectors @ plus)**2, (vectors @ minus)**2
    c = np.array([s*(s*s-1)/4, s*(s*s/4-1)/4])
    c7 = np.array([35*s/384*eta**1.5]*2+[35/384*.5**1.5])
    c9 = np.array([[-385*(8*casimir+3*s)/55296*eta**2.5]*2
                   +[-385/18432*.5**2.5] for casimir in c])
    d9 = np.array([2695*s/4608*eta**1.5]*2+[2695/4608*.5**1.5])
    if not include_ellipse6:
        d9 *= 0.
    return dict(source_rank=s, radius_ratio=rho, radius=radius, eta=eta,
                vectors=vectors, plus=plus, minus=minus, a=a, b=b,
                c=c, c7=c7, c9=c9, d9=d9, resummed_cap=resummed_cap, finite_source=finite_source)


def ellipse6_coefficient_data(action, d9):
    """Coefficient h(K) of L^3, its first derivative and |second derivative|."""
    return (-216*d9/(6*action)**4.5, 5832*d9/(6*action)**5.5,
            192456*np.abs(d9)/(6*action)**6.5)


def tangent_generators(setup, branch, edge_mask=(1., 1., 1.)):
    """Tangent of the chosen quadratic/cubic action powers at initial means."""
    a, b, v = setup['a'], setup['b'], setup['vectors']
    chi = orbital_chi(a, setup['c7'], setup['c9'][branch], a)
    first, _ = orbital_derivatives(a, setup['c7'], setup['c9'][branch])
    cubic, cubic_first, _ = ellipse6_coefficient_data(a, setup['d9'])
    mask = np.asarray(edge_mask)
    plus = sum(weight*np.outer(row, row) for weight, row in zip(mask*(first*b*b+cubic_first*b**3), v))
    minus = sum(weight*np.outer(row, row) for weight, row in zip(mask*(2*chi*b+3*cubic*b*b), v))
    if setup['resummed_cap'] is not None:
        for index, row in enumerate(v):
            _, gradient, _ = resummed_action_derivatives(a[index], b[index], setup['c7'][index])
            old_chi = orbital_chi(a[index], setup['c7'][index], 0., a[index])
            old_first = orbital_derivatives(a[index], setup['c7'][index], 0.)[0]
            plus += mask[index]*(gradient[0]-old_first*b[index]**2)*np.outer(row, row)
            minus += mask[index]*(gradient[1]-2*old_chi*b[index])*np.outer(row, row)
    if setup['finite_source']:
        dp, dm = finite_source_tangent_correction(setup, branch, mask)
        plus, minus = plus+dp, minus+dm
    return plus, minus


def relational_coherent_moments(plus, minus):
    """Unnormalized Q=c1+^dag c1- c2-^dag c2+; variance of e^-itheta Q+h.c.

    For a product coherent state the variance is independent of theta.
    The expression avoids subtracting raw eighth-order moments.
    """
    q = plus[1].conjugate()*minus[1]*minus[2].conjugate()*plus[2]
    na, nb, nc, nd = abs(plus[1])**2, abs(minus[1])**2, abs(minus[2])**2, abs(plus[2])**2
    variance = na*nc*(nb+nd+1)+nb*nd*(na+nc+1)
    return q, float(variance)


def relational_phase_rate(setup, plus_generator, minus_generator):
    p, m = setup['plus'], setup['minus']
    rates = (plus_generator @ p)[1:]/p[1:]-(minus_generator @ m)[1:]/m[1:]
    return float(rates[0]-rates[1])


def leading_mutual_to_signal_ratio(source_rank, radius_ratio=2., distance_ratio=10., ellipticity=.1):
    """Initial drift ratio, leading mutual r^-7 / finite-size source contrast.

    This is not a trace-distance or noise bound. Near equal radii it scales
    1/[S*(rho-1)^5]; distinct orbits and large separation are assumed.
    """
    rho, e = radius_ratio, ellipticity
    return ((8/33)*distance_ratio**2/source_rank*(1+1/rho)
            /((rho-1)**4*(1-rho**-7))*(2*e*e+3.5*e**4)/(2*e*e+4.5*e**4))


def uniform_action_shift(initial, generator_times_time, vector):
    """Bound | |v exp(-iMt)alpha|^2-|v alpha|^2 | for every 0<=t<=T.

    Real initial amplitudes and real symmetric M give separate sine/cosine
    bounds; using a first-order amplitude bound here is unnecessarily loose.
    """
    initial = np.asarray(initial)
    matrix = np.asarray(generator_times_time)
    norm = np.linalg.norm(initial)
    amplitude = abs(vector @ initial)
    first = np.linalg.norm(vector @ matrix)*norm
    second = np.linalg.norm(vector @ matrix @ matrix)*norm/2
    return float(2*amplitude*second+second*second+first*first)


def poisson_shift_bounds(mean, shift):
    """Uniform second/fourth moments about the nominal mean, and raw fourth."""
    upper = mean+shift
    second = upper+shift*shift
    fourth = 3*upper*upper+upper+4*shift*upper+6*shift*shift*upper+shift**4
    raw_fourth = upper**4+6*upper**3+7*upper*upper+upper
    return second, fourth, raw_fourth


def orbital_remainder_rate(a, b, shift_a, shift_b, c7, c9, floor_margin=.05):
    """Uniform coherent-state norm of H_edge minus its affine tangent.

    The clipped inverse carrier action is retained. Its derivative kink
    is covered by an explicit low-Poisson-tail correction, not omitted.
    """
    floor = (1-floor_margin)*a
    chi = orbital_chi(a, c7, c9, floor)
    first, _ = orbital_derivatives(a, c7, c9)
    second_bound = 20412*abs(c7)/(6*floor)**5.5+32076*abs(c9)/(6*floor)**6.5
    floor_first = 756*abs(c7)/(6*floor)**4.5+972*abs(c9)/(6*floor)**5.5
    k2, k4, _ = poisson_shift_bounds(a, shift_a)
    l2, l4, raw_l4 = poisson_shift_bounds(b, shift_b)
    minimum_mean = max(0., a-shift_a)
    log_tail = 0.
    if minimum_mean > floor:
        ratio = floor/minimum_mean
        log_tail = -minimum_mean*(1-ratio+ratio*np.log(ratio))
    tail = floor_first*floor*np.exp(log_tail/2)*np.sqrt(raw_l4)
    terms = [abs(chi)*np.sqrt(l4),
             abs(first)*np.sqrt(k2)*(np.sqrt(l4)+2*b*np.sqrt(l2)),
             .5*second_bound*np.sqrt(k4*raw_l4), tail]
    return float(sum(terms)), float(log_tail), np.array(terms)


def poisson_sixth_bounds(mean, shift):
    """Sixth moment about the initial mean, and raw sixth, uniformly."""
    from math import comb
    u = mean+shift
    central = [1., 0., u, u, u+3*u*u, u+10*u*u, u+25*u*u+15*u**3]
    sixth = sum(comb(6, j)*shift**(6-j)*central[j] for j in range(7))
    raw_sixth = u**6+15*u**5+65*u**4+90*u**3+31*u*u+u
    return sixth, raw_sixth


def ellipse6_remainder_rate(a, b, shift_a, shift_b, d9, floor_margin=.05):
    """Coherent norm bound for h(K)L^3 minus its affine tangent.

    The previously retained radial vertices are not extended by this orbital
    calculation. Their next ellipticity orders remain an explicit omission.
    """
    if d9 == 0:
        return 0.
    floor = (1-floor_margin)*a
    h, first, _ = ellipse6_coefficient_data(a, d9)
    _, floor_first, second_bound = ellipse6_coefficient_data(floor, d9)
    k2, k4, _ = poisson_shift_bounds(a, shift_a)
    l2, l4, _ = poisson_shift_bounds(b, shift_b)
    l6, raw_l6 = poisson_sixth_bounds(b, shift_b)
    lower_mean = max(0., a-shift_a)
    log_tail = 0.
    if lower_mean > floor:
        ratio = floor/lower_mean
        log_tail = -lower_mean*(1-ratio+ratio*np.log(ratio))
    counter = abs(h)*(3*b*np.sqrt(l4)+np.sqrt(l6))
    cross = abs(first)*np.sqrt(k2)*(3*b*b*np.sqrt(l2)+3*b*np.sqrt(l4)+np.sqrt(l6))
    carrier = .5*second_bound*np.sqrt(k4*raw_l6)
    tail = abs(floor_first)*floor*np.exp(log_tail/2)*np.sqrt(raw_l6)
    return float(counter+cross+carrier+tail)


def relational_pair_bounds(source_rank, radius_ratio=2., distance_ratio=10., ellipticity=.1,
                           target_half_gap=12., floor_margin=.05, include_ellipse6=False,
                           readout_time=None, resummed_cap=None, finite_source=False,
                           source_box_margin=.01):
    """Conditional joint unitary comparison, not a matched full-matrix record.

    Includes all three orbital edges and already calculated uniform radial
    single/pair source vertices. Other BMN modes and higher orders remain
    absent. The measurement is JOINT, not redundant public access.
    include_ellipse6 adds the computed orbital h(K)L^3 term, not its as-yet
    uncomputed radial-source counterparts. readout_time overrides the
    initial-drift calibration when comparing different truncations.
    resummed_cap selects the continued leading shape instead of its finite
    ellipticity expansion. Finite-size c9 and radial channels stay truncated.
    finite_source replaces the classical source c7/c9 by its uncontinued
    full-size action; the residual finite-N c9, radial and point-edge terms
    keep their previous truncations/continuations. source_box_margin is a
    proof rectangle only. Full matrix matching is still not established.
    """
    if target_half_gap <= 0 or not 0 < floor_margin < 1:
        raise ValueError('positive gap and floor margin in (0,1) required')
    setup = pair_setup(source_rank, radius_ratio, distance_ratio, ellipticity, include_ellipse6,
                       resummed_cap, finite_source)
    generators = [tangent_generators(setup, branch) for branch in (0, 1)]
    rates = np.array([relational_phase_rate(setup, *matrix) for matrix in generators])
    q0, variance0 = relational_coherent_moments(setup['plus'], setup['minus'])
    normalization = np.sqrt(variance0)
    time = target_half_gap*normalization/(abs(q0)*abs(rates[0]-rates[1]))
    if readout_time is not None:
        if readout_time <= 0:
            raise ValueError('positive readout time required')
        time = readout_time
    moments, distances, orbital, radial, center, shifts, tail_logs, cubic_bounds = [], [], [], [], [], [], [], []
    resummed_bounds, resummed_logs = [], []
    source_bounds, source_logs = [], []
    for branch, (mp, mm) in enumerate(generators):
        p = expm(-1j*mp*time) @ setup['plus']
        m = expm(-1j*mm*time) @ setup['minus']
        moments.append(relational_coherent_moments(p, m))
        shift_a = np.array([uniform_action_shift(setup['plus'], mp*time, row) for row in setup['vectors']])
        shift_b = np.array([uniform_action_shift(setup['minus'], mm*time, row) for row in setup['vectors']])
        shifts.append([shift_a, shift_b])
        remaining_c9 = setup['c9'][branch].copy()
        if finite_source:
            remaining_c9[:2] = -385*source_rank/55296*setup['eta']**2.5
        remainders = [orbital_remainder_rate(a, b, da, db, c7 if resummed_cap is None else 0., c9, floor_margin)
                      for a, b, da, db, c7, c9 in zip(setup['a'], setup['b'], shift_a, shift_b,
                                                    setup['c7'], remaining_c9)]
        cubic = np.array([ellipse6_remainder_rate(a, b, da, db, d9, floor_margin)
                          for a, b, da, db, d9 in zip(setup['a'], setup['b'], shift_a, shift_b, setup['d9'])])
        cubic_bounds.append(time*cubic)
        resummed = ([(dict(rate=0., log_bad=-np.inf) if finite_source and index < 2 else
                      resummed_remainder_rate(a, b, da, db, c7, floor_margin, resummed_cap))
                     for index, (a, b, da, db, c7) in enumerate(zip(
                         setup['a'], setup['b'], shift_a, shift_b, setup['c7']))]
                    if resummed_cap is not None else [])
        new_rates = np.array([item['rate'] for item in resummed]) if resummed else np.zeros(3)
        resummed_bounds.append(time*new_rates)
        resummed_logs.append([item['log_bad'] for item in resummed])
        source = ([finite_source_remainder_rate(setup['a'][edge], setup['b'][edge],
                                               shift_a[edge], shift_b[edge], source_rank//(branch+1),
                                               setup['eta'], branch+1, source_box_margin)
                   for edge in (0, 1)] if finite_source else [])
        source_rates = np.array([item['rate'] for item in source]+[0.]) if source else np.zeros(3)
        source_bounds.append(time*source_rates)
        source_logs.append([item['log_bad'] for item in source])
        orbital.append(time*(np.array([item[0] for item in remainders])+cubic+new_rates+source_rates))
        tail_logs.append([item[1] for item in remainders])
        single, pair = 0., 0.
        for edge in (0, 1):
            floor = (1-floor_margin)*setup['a'][edge]
            a, b = setup['a'][edge]+shift_a[edge], setup['b'][edge]+shift_b[edge]
            single += (setup['eta']**2.5*abs(resonant_g(floor, setup['c'][branch], floor))
                       *np.sqrt(a*(b**3+3*b*b+b)))
            pair += (np.sqrt(2)*setup['eta']**2.5*abs(radial_pair_normal_form_g(floor, floor))
                     *a*b*(1 if branch == 0 else 2))
        radial.append(time*np.array([single, pair]))
        distances.append(min(1., sum(orbital[-1])+np.linalg.norm(radial[-1])))
        center.append(float(abs(p[0])**2+abs(m[0])**2))
    q = np.array([item[0] for item in moments])/normalization
    variances = np.array([item[1] for item in moments])/variance0
    # Read Im Q directly. Optimizing a near-imaginary axis from two enormous
    # real means needlessly amplifies floating-point error in the midpoint.
    axis = np.pi/2
    means = 2*q.imag
    half_gap = abs(means[0]-means[1])/2
    comparison_error = .5*np.sum(variances/(variances+half_gap**2))
    pp_rate = relational_phase_rate(setup, *tangent_generators(setup, 0, (0., 0., 1.)))
    return dict(source_rank=source_rank, radius_ratio=radius_ratio, time=float(time),
                includes_ellipse6=include_ellipse6, ellipse6_edge_bounds=np.array(cubic_bounds),
                resummed_cap=resummed_cap, resummed_edge_bounds=np.array(resummed_bounds),
                resummed_log_bad_bounds=np.array(resummed_logs),
                finite_source=finite_source, finite_source_edge_bounds=np.array(source_bounds),
                finite_source_log_bad_bounds=np.array(source_logs), source_box_margin=source_box_margin,
                relational_axis=float(axis), means=means, variances=variances,
                comparison_error=float(comparison_error), branch_distances=np.array(distances),
                conditional_error=min(.5, float(comparison_error+np.mean(distances))),
                orbital_edge_bounds=np.array(orbital), radial_single_pair_bounds=np.array(radial),
                source_center_occupations=np.array(center),
                included_source_escape=np.minimum(1., -np.expm1(-np.array(center))+distances),
                mutual_to_source_drift_ratio=abs(pp_rate/(rates[0]-rates[1])),
                action_shift_bounds=np.array(shifts), log_tail_bounds=np.array(tail_logs))


if __name__ == '__main__':
    for rank in (100000000, 10000000000):
        result = relational_pair_bounds(rank)
        for key in ('source_rank', 'time', 'means', 'variances', 'comparison_error',
                    'branch_distances', 'conditional_error', 'orbital_edge_bounds',
                    'radial_single_pair_bounds', 'source_center_occupations',
                    'included_source_escape', 'mutual_to_source_drift_ratio'):
            print(key, result[key], flush=True)
