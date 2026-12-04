"""Conditional quantum normal-form bounds, not a full BMN receiver theorem."""

import numpy as np

from bmn_nonlinear_source_vertex import coherent_record_screen


def orbital_chi(carrier_number, c7, c9, floor):
    action = np.maximum(carrier_number, floor)
    return -36*(c7/(6*action)**3.5+c9/(6*action)**4.5)


def resonant_g(carrier_number, casimir, floor):
    """For F=g(N_plus)*a_plus*a_minus*N_minus; g is evaluated after lowering."""
    return -35*np.sqrt(6*casimir)/(16*(6*np.maximum(carrier_number, floor))**4.5)


def classical_resonant_symbol(casimir, r, epsilon, breathing_amplitude):
    carrier = r/np.sqrt(6)
    counter = epsilon/np.sqrt(6)
    source = breathing_amplitude*np.sqrt(casimir/6)
    return 2*resonant_g(carrier**2, casimir, carrier**2)*source*carrier*counter**3


def difference_lower_tail_log_bound(carrier_mean, counter_mean, threshold):
    """Chernoff bound for independent Poisson K,L: P(K-L <= threshold)."""
    if threshold >= carrier_mean-counter_mean:
        return 0.
    y = 2*carrier_mean/(threshold+np.sqrt(threshold**2+4*carrier_mean*counter_mean))
    u = np.log(y)
    return float(threshold*u+carrier_mean*np.expm1(-u)+counter_mean*np.expm1(u))


def conditional_quantum_bounds(source_rank, distance_ratio=10., ellipticity=.1,
                               target_separation=12., floor_margin=.05):
    """Explicit normal-form channel bound, conditional on its BMN matching.

    Includes quantum carrier and the one calculated radial coupling. The
    source self-Hamiltonian need only preserve its initial vacuum, not be
    harmonic. Missing matrix modes/loops/operator matching are NOT bounded.
    The arbitrary inverse-action continuation below the floor is separately
    isolated by conserved charges and a Poisson-difference tail bound.
    """
    if not 0 < floor_margin < 1:
        raise ValueError('floor margin must lie between zero and one')
    screen = coherent_record_screen(source_rank, distance_ratio, ellipticity,
                                   target_separation)
    a = screen['distance']**2/6
    b = screen['occupation']
    floor = (1-floor_margin)*a
    s = source_rank
    casimirs = np.array([s*(s*s-1)/4, s*(s*s/4-1)/4])
    c7 = 35*s/384
    c9 = -385*(8*casimirs+3*s)/55296
    time = screen['time']
    # Lipschitz constant for the globally clipped chi, using a triangle bound.
    lipschitz = (756*c7/(6*floor)**4.5+972*np.abs(c9)/(6*floor)**5.5)
    variance_n_squared = 4*b**3+6*b*b+b
    carrier = time*lipschitz*np.sqrt(a*variance_n_squared)
    # Duhamel evaluated along the uncoupled orbital evolution and source vacuum.
    third_moment = b**3+3*b*b+b
    feedback = time*np.abs(resonant_g(floor, casimirs, floor))*np.sqrt(a*third_moment)
    log_tail = difference_lower_tail_log_bound(a, b, floor+1)
    continuation = min(1., 2*np.exp(log_tail/2))
    branch_errors = np.minimum(1., carrier+feedback+continuation)
    return dict(screen=screen, carrier_occupation=a, floor=floor,
                carrier_trace_distance_bounds=carrier,
                radial_feedback_trace_distance_bounds=feedback,
                radial_source_escape_probability_bounds=np.minimum(1., feedback**2),
                log_bad_charge_sector_probability_bound=log_tail,
                continuation_trace_distance_bound=continuation,
                conditional_receiver_error_upper_bound=min(
                    .5, screen['kerr_error_upper_bound']+float(np.mean(branch_errors))),
                branch_trace_distance_bounds=branch_errors)


def normal_form_sector(k, l, casimir, c7, c9, floor, source_anharmonicity=0.):
    """Finite conserved-charge block |k-m,l-m,m>, m=0..min(k,l).

    A chosen normal ordering with the calculated classical symbol. This is
    not claimed to be the complete dressed low-energy BMN Hamiltonian.
    """
    if not isinstance(k, int) or not isinstance(l, int) or min(k, l) < 0 or floor <= 0:
        raise ValueError('nonnegative integer occupations and positive floor required')
    m = np.arange(min(k, l)+1)
    diagonal = (orbital_chi(k-m, c7, c9, floor)*(l-m)**2
                + source_anharmonicity*m*(m-1))
    j = m[:-1]
    hopping = (resonant_g(k-j-1, casimir, floor)
               *np.sqrt((j+1)*(k-j)*(l-j))*(l-j))
    return np.diag(diagonal)+np.diag(hopping, 1)+np.diag(hopping, -1)


if __name__ == '__main__':
    for rank in (100000, 100000000):
        result = conditional_quantum_bounds(rank)
        print('Conditional normal-form bounds, source rank', rank)
        for key, value in result.items():
            if key != 'screen':
                print(key, value)
