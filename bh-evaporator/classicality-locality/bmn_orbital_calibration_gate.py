"""Test an old threshold against the enlarged epsilon-six orbital normal form."""

import numpy as np

from bmn_relational_pair_gate import relational_pair_bounds


def orbital_calibration_audit(source_rank=100000000, target_half_gap=16., **kwargs):
    before = relational_pair_bounds(source_rank, target_half_gap=target_half_gap, **kwargs)
    after = relational_pair_bounds(source_rank, target_half_gap=target_half_gap,
                                   include_ellipse6=True, readout_time=before['time'], **kwargs)
    threshold = float(np.mean(before['means']))
    orientation = np.sign(before['means'][1]-before['means'][0])
    wrong_side_distances = np.array([orientation, -orientation])*(after['means']-threshold)
    branch_error_lower = np.zeros(2)
    for branch, distance in enumerate(wrong_side_distances):
        if distance > 0:
            variance = after['variances'][branch]
            branch_error_lower[branch] = max(0., 1-variance/(variance+distance*distance)
                                             -after['branch_distances'][branch])
    return dict(before=before, after=after, old_threshold=threshold,
                mean_shifts=after['means']-before['means'],
                old_rule_error_lower_bound=float(np.mean(branch_error_lower)))


def finite_source_tangent_generators(setup, branch):
    """Replace classical source-size terms by the full-size scalar tangent.

    This function returns a tangent only. The separate relational receiver
    now supports a newly derived finite-source bound; the old bound cannot
    be transferred. Mutual point and common finite-N c9 terms are unchanged.
    """
    from bmn_finite_source_bound import finite_source_tangent_correction
    from bmn_relational_pair_gate import tangent_generators

    if branch not in (0, 1) or setup['resummed_cap'] is None:
        raise ValueError('branch0/1 and resummed leading setup required')
    mp, mm = tangent_generators(setup, branch)
    if not setup.get('finite_source', False):
        dp, dm = finite_source_tangent_correction(setup, branch)
        mp, mm = mp+dp, mm+dm
    return mp, mm


def finite_source_affine_audit(source_rank=100000000, target_half_gap=16., cap=.02):
    """Same-time comparison only; do not transfer the old nonlinear bound."""
    from scipy.linalg import expm
    from bmn_relational_pair_gate import pair_setup, relational_coherent_moments, relational_phase_rate

    setup = pair_setup(source_rank, resummed_cap=cap)
    before = relational_pair_bounds(source_rank, target_half_gap=target_half_gap, resummed_cap=cap)
    _, variance0 = relational_coherent_moments(setup['plus'], setup['minus'])
    means, variances, rates = [], [], []
    for branch in (0, 1):
        mp, mm = finite_source_tangent_generators(setup, branch)
        p = expm(-1j*mp*before['time']) @ setup['plus']
        m = expm(-1j*mm*before['time']) @ setup['minus']
        q, variance = relational_coherent_moments(p, m)
        means.append(2*q.imag/np.sqrt(variance0))
        variances.append(variance/variance0)
        rates.append(relational_phase_rate(setup, mp, mm))
    means = np.array(means)
    return dict(before=before, affine_means=means, affine_variances=np.array(variances),
                affine_rates=np.array(rates), affine_mean_shifts=means-before['means'],
                affine_gap_ratio=float(np.diff(means)[0]/np.diff(before['means'])[0]))


if __name__ == '__main__':
    for rank in (100000000, 10000000000):
        result = orbital_calibration_audit(rank)
        for key in ('old_threshold', 'mean_shifts', 'old_rule_error_lower_bound'):
            print(rank, key, result[key], flush=True)
        print('recalibrated error', result['after']['conditional_error'], flush=True)
        finite = finite_source_affine_audit(rank)
        for key in ('affine_means', 'affine_mean_shifts', 'affine_gap_ratio'):
            print(rank, key, finite[key], flush=True)
