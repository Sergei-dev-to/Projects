"""Finite source recoil and a projected physical receiver in the BMN normal form.

The center transformation and projected transverse kinematics are exact.
Channel bounds remain conditional on the restricted, matched effective
Hamiltonian; uncomputed matrix modes and projector leakage are not bounded.
"""

import numpy as np

from bmn_nonlinear_source_vertex import coherent_record_screen, kerr_quadrature_data
from bmn_quantum_receiver_gate import (
    difference_lower_tail_log_bound, orbital_chi, resonant_g,
)
from bmn_source_pair_vertex import radial_pair_normal_form_g


def center_rotation(source_mass):
    """Map physical (probe,source) annihilators to (relative,total center)."""
    if source_mass <= 0:
        raise ValueError('positive source mass required')
    eta = source_mass/(source_mass+1)
    loss = 1/(source_mass+1)
    return np.array([[np.sqrt(eta), -np.sqrt(loss)],
                     [np.sqrt(loss), np.sqrt(eta)]])


def kerr_center_occupation(relative_occupation, phase, loss):
    """Source-center occupation after recombining a Kerr mode with its free center.

    Initial physical source is vacuum and the probe is coherent. The free
    center's coherent displacement must be included; replacing it by
    vacuum would incorrectly assign recoil even in the noninteracting case.
    """
    step = complex(-2*np.sin(phase)**2, -np.sin(2*phase))
    logarithm = -1j*phase+relative_occupation*step
    return float(-2*loss*relative_occupation*np.expm1(logarithm).real)


def recoil_receiver_bounds(source_rank, distance_ratio=10., ellipticity=.1,
                           target_separation=12., floor_margin=.05):
    """Physical-probe bound with total-center recoil and calculated radial channels.

    The reported source escape bound counts the aggregate source center
    and radial sector only. Other internal bosonic/fermionic channels and
    full matrix-to-normal-form/projector matching remain outside the result.
    """
    if not 0 < floor_margin < 1:
        raise ValueError('floor margin must be between zero and one')
    prior = coherent_record_screen(source_rank, distance_ratio, ellipticity, target_separation)
    s = source_rank
    eta, loss = s/(s+1), 1/(s+1)
    a0, b0 = prior['distance']**2/6, prior['occupation']
    a, b = eta*a0, eta*b0
    floor = (1-floor_margin)*a
    c = np.array([s*(s*s-1)/4, s*(s*s/4-1)/4])
    c7 = 35*s/384*eta**1.5
    c9 = -385*(8*c+3*s)/55296*eta**2.5
    chi = orbital_chi(a, c7, c9, floor)
    # Finite reduced mass and physical-probe attenuation cancel in the
    # leading fixed-target-separation time, so the prior physical time stays.
    time = prior['time']
    moments = [kerr_quadrature_data(b, value*time) for value in chi]
    axis = np.angle(moments[0][0]-moments[1][0])
    relative_means = np.array([np.sqrt(2)*np.real(np.exp(-1j*axis)*mean)
                               for mean, _, _ in moments])
    relative_variances = np.array([base+np.real(np.exp(-2j*axis)*anomalous)
                                   for _, base, anomalous in moments])
    means = np.sqrt(eta)*relative_means+loss*np.sqrt(2*b0)*np.cos(axis)
    variances = eta*relative_variances+loss/2
    half_gap = abs(means[0]-means[1])/2
    kerr_error = .5*np.sum(variances/(variances+half_gap**2))
    lipschitz = 756*c7/(6*floor)**4.5+972*np.abs(c9)/(6*floor)**5.5
    carrier = time*lipschitz*np.sqrt(a*(4*b**3+6*b*b+b))
    single = (time*eta**2.5*np.abs(resonant_g(floor, c, floor))
              *np.sqrt(a*(b**3+3*b*b+b)))
    pair = (np.sqrt(2)*time*eta**2.5*abs(radial_pair_normal_form_g(floor, floor))
            *a*b*np.array([1., 2.]))
    radial = np.hypot(single, pair)
    log_tail = difference_lower_tail_log_bound(a, b, floor+1)
    continuation = min(1., 2*np.exp(log_tail/2))
    branch_distance = np.minimum(1., carrier+radial+continuation)
    center_counter = np.array([kerr_center_occupation(b, value*time, loss) for value in chi])
    center_carrier = loss*a*(time*(b*b+b)*lipschitz)**2
    center_reference = center_counter+center_carrier
    return dict(source_rank=s, reduced_mass=eta, center_loss=loss,
                carrier_occupation=a, counter_occupation=b, time=time, chi=chi,
                readout_axis=axis, physical_probe_means=means, physical_probe_variances=variances,
                physical_kerr_error_bound=float(kerr_error),
                carrier_trace_distance_bounds=carrier, radial_trace_distance_bounds=radial,
                radial_pair_trace_distance_bounds=pair,
                log_bad_sector_bound=log_tail, branch_trace_distance_bounds=branch_distance,
                physical_receiver_error_bound=min(.5, float(kerr_error+np.mean(branch_distance))),
                source_counter_center_reference_occupations=center_counter,
                source_carrier_center_reference_occupation_bounds=center_carrier,
                included_source_vacuum_escape_bounds=np.minimum(1., center_reference+branch_distance),
                radial_vacuum_escape_bounds=np.minimum(1., radial**2))


def transverse_probe_projector(so3_matrices, cutoff):
    """Numerical configuration version of P=1_[0,cutoff](sum_i X_i^2)."""
    squared_radius = sum(matrix @ matrix for matrix in so3_matrices)
    values, vectors = np.linalg.eigh(squared_radius)
    selected = vectors[:, values <= cutoff]
    return selected @ selected.conj().T


def projected_plane_coordinates(projector, coordinates, momenta):
    """Gauge-invariant probe/source-center coordinates at a matrix configuration."""
    rank = int(round(np.trace(projector).real))
    if rank != 1:
        raise ValueError('the receiver projector must have rank one')
    source = np.eye(len(projector))-projector
    source_rank = len(projector)-1
    return dict(probe_position=np.array([np.trace(projector @ x) for x in coordinates]),
                probe_momentum=np.array([np.trace(projector @ p) for p in momenta]),
                source_position=np.array([np.trace(source @ x)/source_rank for x in coordinates]),
                source_momentum=np.array([np.trace(source @ p) for p in momenta]))


def physical_counter_quadrature(position, momentum, phase, omega=1/6):
    """The counterrotating probe quadrature as transverse position/momentum."""
    return (np.sqrt(omega/2)*(np.cos(phase)*position[0]+np.sin(phase)*position[1])
            +(np.sin(phase)*momentum[0]-np.cos(phase)*momentum[1])/np.sqrt(2*omega))


if __name__ == '__main__':
    for rank in (100000, 100000000):
        for key, value in recoil_receiver_bounds(rank).items():
            print(key, value)
