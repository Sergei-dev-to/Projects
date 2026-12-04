"""Conserved-momentum partial-trace audit, not a BFSS dynamical simulation."""
import json
import numpy as np
from scipy.special import betainc


def entropy(density):
    values = np.linalg.eigvalsh(density)
    if values.min() < -1e-12 or not np.isclose(values.sum(), 1.):
        raise ValueError('Expected a normalized positive density matrix.')
    values = values[values > 1e-15]
    return float(-np.dot(values, np.log(values)))


def recoil_sector(packet_sites, momenta, amplitudes=None):
    """Exact finite momentum-lattice isometry on a uniform initial packet.

    |P>|vac> -> sum_q a_q |P-q>|q>. Distinct P images are orthogonal,
    so this map extends to a unitary and conserves total momentum. No
    Hamiltonian, energy dispersion, or black-hole interpretation is inferred.
    """
    momenta = np.asarray(momenta)
    if packet_sites < 1 or int(packet_sites) != packet_sites:
        raise ValueError('packet_sites must be a positive integer.')
    if momenta.ndim != 1 or len(momenta) == 0 or np.any(momenta != momenta.astype(int)):
        raise ValueError('Use a nonempty list of integer momentum labels.')
    momenta = momenta.astype(int)
    if len(np.unique(momenta)) != len(momenta):
        raise ValueError('Momentum basis labels must be distinct.')
    if amplitudes is None:
        amplitudes = np.ones(len(momenta))/np.sqrt(len(momenta))
    amplitudes = np.asarray(amplitudes, dtype=complex)
    if amplitudes.shape != momenta.shape or not np.isclose(np.vdot(amplitudes, amplitudes), 1.):
        raise ValueError('Radiation amplitudes must be normalized.')
    source_labels = np.arange(-momenta.max(), packet_sites-momenta.min())
    joint = np.zeros((len(source_labels), len(momenta)), dtype=complex)
    for index, q in enumerate(momenta):
        selected = (source_labels+q >= 0) & (source_labels+q < packet_sites)
        joint[selected, index] = amplitudes[index]/np.sqrt(packet_sites)
    reduced = joint.T @ joint.conj()
    overlap = np.maximum(1.-np.abs(momenta[:, None]-momenta[None, :])/packet_sites, 0.)
    predicted = np.outer(amplitudes, amplitudes.conj())*overlap
    return dict(joint=joint, density=reduced, overlap=overlap, predicted=predicted,
                source_momenta=source_labels, radiation_momenta=momenta)


def ball_packet_overlap(separation, radius=1., dimension=9):
    """Normalized intersection volume of two equal d-balls."""
    if radius <= 0 or dimension < 1 or int(dimension) != dimension:
        raise ValueError('Use positive radius and positive integer dimension.')
    separation = np.asarray(separation, dtype=float)
    if np.any(separation < 0):
        raise ValueError('Separation is nonnegative.')
    z = np.maximum(1.-(separation/(2*radius))**2, 0.)
    return betainc((dimension+1)/2, .5, z)


def uniform_ball_purity_bound(radiation_radius, packet_radius, dimension=9):
    """Momentum-only bound for uniform emission on a d-dimensional ball."""
    if radiation_radius <= 0 or packet_radius <= 0 or dimension < 1:
        raise ValueError('Radii and dimension must be positive.')
    log_bound = min(0., dimension*np.log(2*packet_radius/radiation_radius))
    return dict(purity_upper_bound=float(np.exp(log_bound)),
                entropy_lower_bound_nats=float(-log_bound))


def example_report():
    rows = []
    for sites in (1, 2, 4, 8, 32):
        result = recoil_sector(sites, [0, 2])
        rows.append(dict(packet_sites=sites, recoil_overlap=float(result['overlap'][0, 1]),
                         entropy_nats=entropy(result['density']),
                         purity=float(np.trace(result['density'] @ result['density']).real),
                         count_entropy_nats=0.,
                         partial_trace_error=float(np.linalg.norm(result['density']-result['predicted']))))
    return dict(two_radiation_modes=rows,
                nine_dimensional_bound=uniform_ball_purity_bound(10., 1.))


if __name__ == '__main__':
    print(json.dumps(example_report(), indent=2))
