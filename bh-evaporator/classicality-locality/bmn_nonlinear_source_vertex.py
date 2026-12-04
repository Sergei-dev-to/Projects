"""Nonlinear fixed-rank source response, with full frequency-shift bookkeeping."""

from collections import defaultdict

import numpy as np

from bmn_radial_orbit_vertex import fourier_vertices, shifted_loop_coefficient


def determinant_coefficient(n, ellipse_order=3, inverse_power=8, radial=True,
                            include_frequency_shifts=True, include_seagull=True,
                            breathing_phase=0.):
    """Coefficient of b*epsilon^k/r^P (or epsilon^k/r^P when radial=False).

    Reports the weighted log determinant W, not its Lorentzian negative.
    A unique radial insertion is cyclically fixed first; otherwise the
    ordinary 1/length factor is retained. No factorial derivatives are taken.
    """
    if ellipse_order not in (1, 2, 3, 4) or not 1 <= inverse_power <= 8:
        raise ValueError('implemented ellipticity orders 1..4 and inverse powers 1..8')
    results = {}
    omega = 1/6
    for sector, weight in (('boson', 1.), ('fermion', -.5), ('ghost', -2.)):
        background, breathing, ellipse = fourier_vertices(n, sector, breathing_phase=breathing_phase)
        unit = np.eye(len(background[0][2]), dtype=complex)
        # Entries: harmonic, radius degree, ellipticity degree, matrix, seagull count.
        vertices = [(k, d, 0, matrix, 0) for k, d, matrix in background]
        vertices += [(k, d, 1, matrix, 0) for k, d, matrix in ellipse]
        if include_seagull:
            vertices.append((0, 0, 2, unit, 1))
        vertices = [v for v in vertices if np.any(v[3])]
        starts = [(k, d, matrix) for k, d, matrix in breathing if np.any(matrix)] if radial else [(0, 0, unit)]
        contributions = []
        by_frequency_order = defaultdict(complex)
        by_seagull_count = defaultdict(complex)

        for length in range(1, inverse_power+2-int(radial)):
            minimum_degree = 2*length-inverse_power-1
            factor = (-1)**(length+1)/(1 if radial else length)
            remaining = length-int(radial)

            def extend(left, e_degree, r_degree, harmonic, matrix, word, seagulls):
                if e_degree > ellipse_order or e_degree+2*left < ellipse_order:
                    return
                if r_degree+left < minimum_degree or abs(harmonic) > 2*left:
                    return
                if not left:
                    order = inverse_power+1-2*length+r_degree
                    if e_degree != ellipse_order or harmonic or order not in (0, 2, 4, 6):
                        return
                    if order and not include_frequency_shifts:
                        return
                    coefficient = (factor*float(shifted_loop_coefficient(tuple(word), order))
                                   * omega**order*np.trace(matrix))
                    contributions.append(coefficient)
                    by_frequency_order[order] += weight*coefficient
                    by_seagull_count[seagulls] += weight*coefficient
                    return
                for k, d, e, insertion, is_seagull in vertices:
                    if e_degree+e > ellipse_order:
                        continue
                    extend(left-1, e_degree+e, r_degree+d, harmonic+k,
                           matrix @ insertion, word+[k], seagulls+is_seagull)

            for k, d, matrix in starts:
                extend(remaining, 0, d, k, matrix, [k] if radial else [], 0)
        result = np.sum(np.asarray(contributions, dtype=np.clongdouble), dtype=np.clongdouble)
        results[sector] = dict(raw=complex(result), weighted=complex(weight*result),
                               by_frequency_order=dict(by_frequency_order),
                               by_seagull_count=dict(by_seagull_count), words=len(contributions))
    results['total'] = sum(results[s]['weighted'] for s in ('boson', 'fermion', 'ghost'))
    return results


def kerr_quadrature_data(mean_occupation, phase):
    """Exact first/central second moments for exp(-i*phase*n^2)|alpha>."""
    n = mean_occupation
    if n < 0:
        raise ValueError('occupation must be nonnegative')
    step = complex(-2*np.sin(phase)**2, -np.sin(2*phase))
    mean = np.sqrt(n)*np.exp(-1j*phase+n*step)
    anomalous = mean**2*np.expm1(-2j*phase+n*step**2)
    isotropic = .5-n*np.expm1(2*n*step.real)
    return mean, isotropic, anomalous


def coherent_record_screen(source_rank, distance_ratio=10., ellipticity=.1,
                           target_separation=12.):
    """Conditional leading-EFT screen, NOT a full matrix receiver channel.

    Sources: (S) versus (S/2,S/2). One rank-one probe. Uses the known cycle
    coefficients and the computed nonlinear radial vertex. The readout bound
    is exact for the assumed Kerr receiver; source excitation treats its
    large coherent probe orbit as a force and neglects quantum feedback.
    """
    if not isinstance(source_rank, int) or source_rank < 2 or source_rank % 2:
        raise ValueError('source rank must be a positive even integer >= 2')
    if distance_ratio <= 0 or not 0 < ellipticity < 1 or target_separation <= 0:
        raise ValueError('positive distance/separation and 0 < ellipticity < 1 required')
    s = source_rank
    c_a = s*(s*s-1)/4
    c_b = s*(s*s/4-1)/4
    delta_c = c_a-c_b
    r = distance_ratio*s/6
    epsilon = ellipticity*r
    occupation = epsilon*epsilon/6
    c7 = 35*s/384
    c9 = np.array([-385*(8*c_a+3*s)/55296,
                   -385*(8*c_b+3*s)/55296])
    chi = -36*(c7/r**7+c9/r**9)
    delta_chi = 385*delta_c/(192*r**9)
    time = target_separation/(2*delta_chi*occupation**1.5)
    moments = [kerr_quadrature_data(occupation, value*time) for value in chi]
    axis = np.angle(moments[0][0]-moments[1][0])
    means = np.array([np.sqrt(2)*np.real(np.exp(-1j*axis)*a) for a, _, _ in moments])
    variances = np.array([base+np.real(np.exp(-2j*axis)*anomalous)
                          for _, base, anomalous in moments])
    half_gap = abs(means[0]-means[1])/2
    error_bound = .5*np.sum(variances/(variances+half_gap**2))
    omega_b = 1/3
    source_rates = 35*np.sqrt(3*np.array([c_a, c_b])/2)*epsilon**3/(288*r**8)
    displacements = source_rates*time
    ratio = 11*delta_c/(6*r*np.sqrt(c_a))
    return dict(source_rank=s, distance=r, epsilon=epsilon, occupation=occupation,
                chi=chi, time=time, readout_axis=axis, quadrature_means=means,
                quadrature_variances=variances, kerr_error_upper_bound=float(error_bound),
                force_source_occupations=displacements**2,
                force_source_excitation_probabilities=-np.expm1(-displacements**2),
                coherent_signal_to_source_displacement=ratio,
                coherent_source_displacements=displacements,
                common_kerr_shear=float(np.max(np.abs(chi*time*occupation))),
                source_oscillation_cycles=time*omega_b/(2*np.pi))


def irreducible_source_secular_audit(screen):
    """Known isolated irreducible-sphere spectrum at the proposed readout time.

    hep-th/0205185, section 6.3: delta E = -27/C * n*(n-1),
    in R=mu=1 units. This does not supply the coincident-sphere spectrum
    or a joint receiver/source evolution. The two-level estimate is only
    the resonantly driven, strongly anharmonic limiting comparison.
    """
    s = screen['source_rank']
    c = s*(s*s-1)/4
    kappa = -27/c
    time = screen['time']
    beta = screen['coherent_source_displacements'][0]
    return dict(kappa=kappa, two_excitation_phase=2*kappa*time,
                drive_to_two_excitation_detuning=abs(beta/(2*kappa*time)),
                harmonic_excitation_probability=float(-np.expm1(-beta*beta)),
                two_level_limit_excitation_probability=float(np.sin(beta)**2),
                harmonic_probability_of_two_or_more=float(
                    -np.expm1(-beta*beta)-beta*beta*np.exp(-beta*beta)))


if __name__ == '__main__':
    for n in (1, 2):
        print('Known orbital quartic, rank', n,
              determinant_coefficient(n, 4, 7, radial=False), flush=True)
        print('Nonlinear radial/orbit vertex, rank', n,
              determinant_coefficient(n), flush=True)
    print('Conditional coherent-record screen:', coherent_record_screen(100000), flush=True)
