"""Clock-neutral probe readout, with its remaining orientation reference explicit."""

import numpy as np

from bmn_nonlinear_source_vertex import kerr_quadrature_data
from bmn_recoil_receiver_gate import recoil_receiver_bounds


def orbital_derivatives(action, c7, c9):
    first = 756*c7/(6*action)**4.5+972*c9/(6*action)**5.5
    second = -20412*c7/(6*action)**5.5-32076*c9/(6*action)**6.5
    return first, second


def stokes_moments(carrier_mean, counter_mean, counter_isotropic, counter_anomalous,
                   axis, normalization):
    """Moments of (exp(-i axis)c_plus^dag c_minus+h.c.)/sqrt(2 normalization).

    Carrier is coherent in the comparison state. Counter moments may
    describe a non-Gaussian state. Central moments avoid large subtraction.
    """
    signal = carrier_mean.conjugate()*counter_mean
    mean = np.sqrt(2/normalization)*np.real(np.exp(-1j*axis)*signal)
    counter_number = abs(counter_mean)**2+counter_isotropic-.5
    variance = ((abs(carrier_mean)**2*counter_isotropic+counter_number/2)/normalization
                + np.real(np.exp(-2j*axis)*carrier_mean.conjugate()**2
                          * counter_anomalous)/normalization)
    return float(mean), float(variance)


def stokes_receiver_bounds(source_rank, distance_ratio=10., ellipticity=.1,
                           target_separation=12., floor_margin=.05):
    """Conditional readout bound in the finite-mass, radial-channel normal form.

    No imposed rapid orbital phase is needed by this observable. It still
    uses a spatial orientation axis and a calibrated slow readout interval.
    Full matrix-mode/operator matching is outside this calculation.
    The invariant lower bound additionally assumes exactly conserved free
    and angular charges and multiplicity-free two-mode, single-time access.
    It is an operational restriction, not a new fundamental superselection.
    """
    recoil = recoil_receiver_bounds(source_rank, distance_ratio, ellipticity,
                                    target_separation, floor_margin)
    s = source_rank
    eta, loss = recoil['reduced_mass'], recoil['center_loss']
    a, b, time = recoil['carrier_occupation'], recoil['counter_occupation'], recoil['time']
    a0, b0 = a/eta, b/eta
    floor = (1-floor_margin)*a
    c = np.array([s*(s*s-1)/4, s*(s*s/4-1)/4])
    c7 = 35*s/384*eta**1.5
    c9 = -385*(8*c+3*s)/55296*eta**2.5
    first, _ = orbital_derivatives(a, c7, c9)
    second_bound = 20412*c7/(6*floor)**5.5+32076*np.abs(c9)/(6*floor)**6.5
    mu2 = b*b+b
    # Taylor comparison is on the good charge sector; elsewhere use a norm bound.
    tail_norm = min(1., 2*np.exp(recoil['log_bad_sector_bound']/2))
    carrier_linearization = .5*time*mu2*second_bound*np.sqrt(3*a*a+a)+tail_norm
    carrier_phase = time*mu2*first
    carrier_means = np.sqrt(a0)*(eta*np.exp(-1j*carrier_phase)+loss)
    counter_data = []
    for chi in recoil['chi']:
        mean, isotropic, anomalous = kerr_quadrature_data(b, chi*time)
        counter_data.append((np.sqrt(eta)*mean+loss*np.sqrt(b0),
                             eta*isotropic+loss/2, eta*anomalous))
    signals = np.array([p.conjugate()*data[0]/np.sqrt(a0)
                        for p, data in zip(carrier_means, counter_data)])
    axis = np.angle(signals[0]-signals[1])
    moments = np.array([stokes_moments(p, *data, axis, a0)
                        for p, data in zip(carrier_means, counter_data)])
    means, variances = moments[:, 0], moments[:, 1]
    half_gap = abs(means[0]-means[1])/2
    comparison_error = .5*np.sum(variances/(variances+half_gap**2))
    branch_distance = np.minimum(1., recoil['branch_trace_distance_bounds']+carrier_linearization)
    return dict(source_rank=s, time=time, stokes_axis=axis, stokes_means=means,
                stokes_variances=variances, carrier_phase=carrier_phase,
                carrier_linearization_bounds=carrier_linearization,
                comparison_error_bound=float(comparison_error),
                branch_trace_distance_bounds=branch_distance,
                clock_neutral_receiver_error_bound=min(.5, float(comparison_error+np.mean(branch_distance))),
                included_source_vacuum_escape_bounds=recoil['included_source_vacuum_escape_bounds'],
                invariant_two_mode_error_lower_bound=max(
                    0., .5*(1-np.sum(recoil['included_source_vacuum_escape_bounds']))))


def physical_stokes_symbol(position, momentum, axis, normalization, omega=1/6):
    """Classical symbol of the physical projected quadratic readout."""
    imbalance = omega*(position[0]**2-position[1]**2)/2+(momentum[0]**2-momentum[1]**2)/(2*omega)
    correlation = omega*position[0]*position[1]+momentum[0]*momentum[1]/omega
    return (np.cos(axis)*imbalance+np.sin(axis)*correlation)/np.sqrt(2*normalization)


if __name__ == '__main__':
    for rank in (100000, 100000000):
        for key, value in stokes_receiver_bounds(rank).items():
            print(key, value)
