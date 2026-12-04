"""Fixed-charge logical-sector controls for the known flat-JT S-matrix.

These ideal momentum states are not a localized detector construction.
See GRAVITATIONAL_SCATTERING_RECORDS.md for the physical limitations.
"""

from dataclasses import dataclass
from itertools import product
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq


@dataclass(frozen=True)
class Configuration:
    masses: tuple[float, ...]
    rapidities: tuple[float, ...]

    def __post_init__(self):
        if len(self.masses) != len(self.rapidities) or not self.masses:
            raise ValueError("One mass and rapidity are required per particle")
        if not np.all(np.isfinite(self.masses)) or min(self.masses) <= 0:
            raise ValueError("Masses must be finite and positive")
        if not np.all(np.isfinite(self.rapidities)):
            raise ValueError("Rapidities must be finite")

    def momenta(self):
        masses = np.asarray(self.masses)
        y = np.asarray(self.rapidities)
        return np.column_stack((masses * np.cosh(y), masses * np.sinh(y)))

    def boosted(self, rapidity):
        return Configuration(self.masses, tuple(y + rapidity for y in self.rapidities))


def balanced_triple(ratio=5.0, mass=1.0, boost=0.0):
    """Two three-particle configurations, both total (E,p)=(ratio*mass,0).

    Particle species are distinguishable; each branch has the same masses.
    The second branch has two equal velocities, whose pair phase is zero.
    """
    if not np.isfinite(ratio) or ratio <= 3:
        raise ValueError("Energy/mass ratio must exceed the three-particle threshold")
    p = np.sqrt((ratio - 3) * (ratio + 1)) / 2
    q = np.sqrt((ratio * ratio - 1) * (ratio - 3) * (ratio + 3)) / (4 * ratio)
    alternatives = ((-p, 0.0, p), (-2 * q, q, q))
    return tuple(
        Configuration((mass,) * 3, tuple(float(np.arcsinh(x) + boost) for x in ps))
        for ps in alternatives
    )


def validate_fragment(fragment, atol=1e-10):
    if len(fragment) != 2 or fragment[0].masses != fragment[1].masses:
        raise ValueError("A logical fragment needs two alternatives of the same species")
    if not np.allclose(fragment[0].momenta().sum(axis=0),
                       fragment[1].momenta().sum(axis=0), rtol=1e-12, atol=atol):
        raise ValueError("Logical alternatives must have identical total two-momentum")


def concatenate(configurations):
    return Configuration(
        tuple(m for config in configurations for m in config.masses),
        tuple(y for config in configurations for y in config.rapidities),
    )


def phase(configuration, ell_squared=1.0):
    """Full elastic phase, including pairs within and between fragments."""
    if not np.isfinite(ell_squared) or ell_squared < 0:
        raise ValueError("ell_squared must be finite and nonnegative")
    m = np.asarray(configuration.masses)
    y = np.asarray(configuration.rapidities)
    kernel = m[:, None] * m[None, :] * np.abs(np.sinh(y[:, None] - y[None, :]))
    return float(ell_squared * np.triu(kernel, 1).sum() / 2)


def cross_phase(left, right, ell_squared=1.0):
    ml, mr = np.asarray(left.masses), np.asarray(right.masses)
    yl, yr = np.asarray(left.rapidities), np.asarray(right.rapidities)
    return float(ell_squared / 2 * np.sum(
        ml[:, None] * mr[None, :] * np.abs(np.sinh(yl[:, None] - yr[None, :]))))


def controlled_phase(left, right, ell_squared=1.0):
    validate_fragment(left)
    validate_fragment(right)
    return sum((1 if a == b else -1) * cross_phase(left[a], right[b], ell_squared)
               for a, b in product(range(2), repeat=2))


def phase_matrix(fragments, ell_squared=1.0):
    result = np.zeros((len(fragments), len(fragments)))
    for i in range(len(fragments)):
        for j in range(i):
            result[i, j] = result[j, i] = controlled_phase(
                fragments[i], fragments[j], ell_squared)
    return result


def record_distances(theta):
    """Conditional observer trace distances; fragment zero is the source."""
    theta = np.asarray(theta)
    return np.array([
        abs(np.sin(theta[0, j] / 2)) * np.prod([
            abs(np.cos(theta[j, k] / 2))
            for k in range(1, len(theta)) if k != j
        ])
        for j in range(1, len(theta))
    ])


def full_out_state(fragments, ell_squared=1.0):
    """Direct 2**n logical amplitudes; no reduction to pair logical phases."""
    for fragment in fragments:
        validate_fragment(fragment)
    amplitudes = [np.exp(1j * phase(concatenate([
        fragment[bit] for fragment, bit in zip(fragments, bits)
    ]), ell_squared)) for bits in product(range(2), repeat=len(fragments))]
    return np.asarray(amplitudes) / np.sqrt(len(amplitudes))


def conditional_observer_states(state, n_fragments, observer):
    if observer < 1 or observer >= n_fragments:
        raise ValueError("Observer must be distinct from source fragment zero")
    state = np.asarray(state).reshape((2,) * n_fragments)
    outputs = []
    for source in range(2):
        conditional = state[source]
        amplitude = np.moveaxis(conditional, observer - 1, 0).reshape(2, -1)
        rho = amplitude @ amplitude.conj().T
        outputs.append(rho / np.trace(rho))
    return outputs


def trace_distance(rho, sigma):
    difference = rho - sigma
    return float(np.abs(np.linalg.eigvalsh((difference + difference.conj().T) / 2)).sum() / 2)


def direct_record_distances(fragments, ell_squared=1.0):
    state = full_out_state(fragments, ell_squared)
    return np.array([trace_distance(*conditional_observer_states(state, len(fragments), j))
                     for j in range(1, len(fragments))])


def signed_atoms(fragment, tolerance=1e-12):
    """Merge coincident rapidities and cancel branch-independent atoms."""
    atoms = sorted((y, (2 * branch - 1) * mass)
                   for branch, config in enumerate(fragment)
                   for mass, y in zip(config.masses, config.rapidities))
    merged = []
    for y, weight in atoms:
        if merged and abs(merged[-1][0] - y) <= tolerance:
            merged[-1] = (merged[-1][0], merged[-1][1] + weight)
        else:
            merged.append((y, weight))
    return [(y, weight) for y, weight in merged if abs(weight) > tolerance]


def rapidity_hull(fragment):
    ys = [y for y, _ in signed_atoms(fragment)]
    return (min(ys), max(ys)) if ys else None


def screened_gram(left, right, ell_squared=1.0):
    """Positive kernel after removing the fixed-total-charge phase.

    Its negative is the logical controlled phase; unlike direct sinh
    subtraction it is numerically stable at large rapidity separations.
    """
    validate_fragment(left)
    validate_fragment(right)
    return float(ell_squared / 2 * sum(
        ml * mr * np.exp(-abs(yl - yr))
        for yl, ml in signed_atoms(left) for yr, mr in signed_atoms(right)))


def gram_matrix(fragments, ell_squared=1.0):
    return np.array([[screened_gram(left, right, ell_squared) for right in fragments]
                     for left in fragments])


def rest_mass_record_bound(source, observer, ell_squared=1.0):
    """Upper bound on ideal binary-source logical observer trace distance."""
    validate_fragment(source)
    validate_fragment(observer)
    phase_bound = ell_squared * sum(source[0].masses) * sum(observer[0].masses)
    return float(np.sin(min(phase_bound / 2, np.pi / 2)))


def massless_limit_control():
    rows = []
    for mass in (1.0, .3, .1, .03, .01, .003):
        source = balanced_triple(ratio=5 / mass, mass=mass)
        observer = balanced_triple(ratio=7 / mass, mass=mass, boost=.4)
        theta = -screened_gram(source, observer)
        rows.append({"constituent_mass": mass, "fixed_source_com_energy": 5.0,
                     "fixed_observer_com_energy": 7.0, "controlled_phase": theta,
                     "trace_distance": float(abs(np.sin(theta / 2))),
                     "rest_mass_bound": rest_mass_record_bound(source, observer)})
    return rows


def record_example():
    source = balanced_triple()
    # Disjoint observer bands each contain a different source rapidity atom.
    centers = (0.0, float(np.arcsinh(2 * np.sqrt(6) / 5)), float(np.arcsinh(np.sqrt(3))))
    observers = []
    for center in centers:
        base = balanced_triple(ratio=3.01, boost=center)
        strength = controlled_phase(source, base)
        observers.append(balanced_triple(ratio=3.01, mass=np.pi / abs(strength), boost=center))
    fragments = (source, *observers)
    theta = phase_matrix(fragments)
    return {
        "classification": "ideal fixed-charge asymptotic-sector example, not localized detectors",
        "source_atoms": signed_atoms(source),
        "observer_rapidity_hulls": [rapidity_hull(f) for f in observers],
        "observer_particle_masses": [f[0].masses[0] for f in observers],
        "observer_total_energies": [float(f[0].momenta()[:, 0].sum()) for f in observers],
        "controlled_phase_matrix": theta.tolist(),
        "formula_record_distances": record_distances(theta).tolist(),
        "direct_record_distances": direct_record_distances(fragments).tolist(),
        "equal_prior_errors": ((1 - direct_record_distances(fragments)) / 2).tolist(),
        "source_charge": source[0].momenta().sum(axis=0).tolist(),
    }


def angular_configuration(angle, ratio=5.0, mass=1.0, boost=0.0):
    """Smooth coordinates on the three-body COM energy shell.

    The amplitude is solved from energy conservation, not a Gaussian
    momentum approximation. An angular wavefunction absorbs the shell
    measure's Jacobian into its normalization.
    """
    if not np.isfinite(ratio) or ratio <= 3:
        raise ValueError("Energy/mass ratio must exceed threshold")
    directions = np.cos(angle + 2 * np.pi * np.arange(3) / 3)
    amplitude = brentq(lambda a: np.sqrt(1 + (a * directions) ** 2).sum() - ratio,
                       0, ratio * 2, xtol=1e-14)
    return Configuration((mass,) * 3,
                         tuple(float(np.arcsinh(amplitude * x) + boost) for x in directions))


def angular_packet(half_width, nodes=5, ratio=5.0, mass=1.0, boost=0.0,
                   split_center=False, centers=(np.pi / 2, np.pi)):
    """Quadrature for two coherent packets, each uniform in internal angle.

    Exact total energy/momentum remain fixed. This regularizes the internal
    coordinate only; a COM wavepacket is still needed for normalizability
    in the full scattering Hilbert space.
    """
    if not np.isfinite(half_width) or half_width < 0 or half_width >= np.pi / 4:
        raise ValueError("Disjoint angular packets require 0 <= half_width < pi/4")
    if nodes < 1:
        raise ValueError("At least one quadrature node is required")
    if len(centers) != 2 or not np.all(np.isfinite(centers)):
        raise ValueError("Two finite angular centers are required")
    separation = abs(np.angle(np.exp(1j * (centers[0] - centers[1]))))
    if separation <= 2 * half_width:
        raise ValueError("Angular windows must be disjoint on the circle")
    if half_width == 0:
        nodes = 1
    x, w = np.polynomial.legendre.leggauss(nodes)
    if split_center and half_width > 0:
        x, w = np.concatenate(((x - 1) / 2, (x + 1) / 2)), np.tile(w / 2, 2)
    configurations = tuple(angular_configuration(center + half_width * offset, ratio, mass, boost)
                           for center in centers for offset in x)
    amplitudes = np.sqrt(np.tile(w / 4, 2))
    return configurations, amplitudes


def packet_out_state(packets, ell_squared=1.0, include_self=True):
    """Tensor-product quadrature, keeping every inter-fragment phase."""
    dimensions = tuple(len(configs) for configs, _ in packets)
    total_phase = np.zeros(dimensions)
    initial = np.ones(dimensions)
    for i, (configs, amplitudes) in enumerate(packets):
        shape = [1] * len(packets)
        shape[i] = len(configs)
        initial *= amplitudes.reshape(shape)
        if include_self:
            total_phase += np.array([phase(c, ell_squared) for c in configs]).reshape(shape)
        for j in range(i):
            other = packets[j][0]
            pair = np.array([[cross_phase(cj, ci, ell_squared) for ci in configs] for cj in other])
            pair_shape = [1] * len(packets)
            pair_shape[j], pair_shape[i] = len(other), len(configs)
            total_phase += pair.reshape(pair_shape)
    return initial * np.exp(1j * total_phase)


def packet_record_distances(packets, ell_squared=1.0, include_self=True):
    state = packet_out_state(packets, ell_squared, include_self)
    source_nodes = state.shape[0] // 2
    result = []
    for observer in range(1, len(packets)):
        conditional_states = []
        for branch in range(2):
            conditional = state[branch * source_nodes:(branch + 1) * source_nodes]
            amplitude = np.moveaxis(conditional, observer, 0).reshape(state.shape[observer], -1)
            rho = amplitude @ amplitude.conj().T
            conditional_states.append(rho / np.trace(rho))
        result.append(trace_distance(*conditional_states))
    return np.array(result)


def separated_observer_packet_distances(packets, ell_squared=1.0):
    """Exact reduction when observer bands are disjoint and charges fixed.

    The observer-observer cross phase then depends only on their fixed total
    momenta and is constant on all internal packet configurations.
    """
    for configurations, _ in packets:
        charge = configurations[0].momenta().sum(axis=0)
        for config in configurations[1:]:
            if not np.allclose(config.momenta().sum(axis=0), charge, rtol=1e-12, atol=1e-9):
                raise ValueError("Pair reduction requires fixed charges within each packet")
    hulls = sorted((min(y for c in configs for y in c.rapidities),
                    max(y for c in configs for y in c.rapidities))
                   for configs, _ in packets[1:])
    if any(hulls[i][1] >= hulls[i + 1][0] for i in range(len(hulls) - 1)):
        raise ValueError("Observer rapidity bands overlap")
    return np.array([packet_record_distances((packets[0], observer), ell_squared)[0]
                     for observer in packets[1:]])


def packet_example(half_width=.01, nodes=5, reduced=False):
    ideal = record_example()
    centers = (0.0, float(np.arcsinh(2 * np.sqrt(6) / 5)), float(np.arcsinh(np.sqrt(3))))
    packets = [angular_packet(half_width, nodes)]
    packets.extend(angular_packet(half_width, nodes, 3.01, mass, center)
                   for mass, center in zip(ideal["observer_particle_masses"], centers))
    distances = (separated_observer_packet_distances(packets) if reduced
                 else packet_record_distances(packets))
    return {
        "classification": "coherent internal-shell packets; COM and local-detector gates open",
        "angular_half_width": half_width,
        "quadrature_nodes_per_branch": nodes,
        "exact_separated_band_reduction": reduced,
        "record_distances": distances.tolist(),
        "equal_prior_errors": ((1 - distances) / 2).tolist(),
        "total_state_norm": (float(np.prod([np.vdot(a, a).real for _, a in packets]))
                             if reduced else float(np.sum(np.abs(packet_out_state(packets)) ** 2))),
    }


def charge_packets(angle_width, angle_nodes, ratio, mass, boost, ratio_width, boost_width,
                   charge_nodes=3, angular_split=False, angle_centers=(np.pi / 2, np.pi)):
    """Compact normalizable packets in COM energy, boost and internal angle.

    Probability densities are flat in these coordinates; wavefunctions
    absorb the invariant mass-shell Jacobian. The returned charge weights
    arise from tracing/charge-preserving readout, not a mixed preparation.
    """
    if ratio_width < 0 or boost_width < 0 or ratio - ratio_width <= 3:
        raise ValueError("Charge packet must remain above threshold with nonnegative widths")
    if charge_nodes < 1:
        raise ValueError("At least one charge quadrature node is required")
    def quadrature(width):
        if width == 0:
            return [(0.0, 1.0)]
        x, w = np.polynomial.legendre.leggauss(charge_nodes)
        return list(zip(width * x, w / 2))
    return [(angular_packet(angle_width, angle_nodes, ratio + dr, mass, boost + db,
                            split_center=angular_split, centers=angle_centers), wr * wb)
            for (dr, wr), (db, wb) in product(quadrature(ratio_width), quadrature(boost_width))]


def charge_preserving_record_states(source_packets, observer_packets, ell_squared=1.0,
                                   include_self=False):
    """Effective states for a single internal two-outcome POVM.

    Use identical internal-coordinate POVM in every observer charge fiber,
    with its known self-scattering phase compensated unless include_self=True.
    This need not be the
    optimal POVM on the whole fragment. The source charge and angle are
    traced coherently from the unitary joint state.
    """
    source_by_branch = []
    for branch in range(2):
        configs, weights = [], []
        for (shell, amplitudes), charge_weight in source_packets:
            n = len(shell) // 2
            configs.extend(shell[branch * n:(branch + 1) * n])
            weights.extend(2 * charge_weight * abs(amplitudes[branch * n:(branch + 1) * n]) ** 2)
        source_by_branch.append((configs, np.asarray(weights)))
    dim = len(observer_packets[0][0][0])
    states = [np.zeros((dim, dim), dtype=complex) for _ in range(2)]
    for (observer, amplitudes), charge_weight in observer_packets:
        ym = np.asarray([c.rapidities for c in observer])
        mm = np.asarray([c.masses for c in observer])
        if include_self:
            amplitudes = amplitudes * np.exp(1j * np.array([
                phase(config, ell_squared) for config in observer]))
        for branch, (source, weights) in enumerate(source_by_branch):
            ys = np.asarray([c.rapidities for c in source])
            ms = np.asarray([c.masses for c in source])
            cross = -ell_squared / 2 * np.sum(
                ms[:, None, :, None] * mm[None, :, None, :]
                * np.exp(-abs(ys[:, None, :, None] - ym[None, :, None, :])), axis=(2, 3))
            amplitude = np.exp(1j * cross) * amplitudes[None, :] * np.sqrt(weights[:, None])
            states[branch] += charge_weight * (amplitude.T @ amplitude.conj())
    return states


def charge_preserving_record_distance(source_packets, observer_packets, ell_squared=1.0):
    return trace_distance(*charge_preserving_record_states(source_packets, observer_packets, ell_squared))


def finite_charge_example(ratio_width=.0001, boost_width=.0001, angle_width=.001,
                          angle_nodes=17, charge_nodes=3):
    ideal = record_example()
    centers = (0.0, float(np.arcsinh(2 * np.sqrt(6) / 5)), float(np.arcsinh(np.sqrt(3))))
    source = charge_packets(angle_width, angle_nodes, 5, 1, 0, ratio_width, boost_width, charge_nodes)
    observers = [charge_packets(angle_width, angle_nodes, 3.01, mass, center,
                                ratio_width, boost_width, charge_nodes)
                 for mass, center in zip(ideal["observer_particle_masses"], centers)]
    # Every particle has E_i/m <= ratio-2 in the three-particle COM frame.
    # This certifies separation of the complete compact supports, not only
    # the quadrature samples.
    extent = float(np.arccosh(3.01 + ratio_width - 2) + boost_width)
    hulls = [(center - extent, center + extent) for center in centers]
    if any(hulls[i][1] >= hulls[i + 1][0] for i in range(len(hulls) - 1)):
        raise ValueError("Complete observer charge-packet bands are not certified separated")
    distances = [charge_preserving_record_distance(source, observer) for observer in observers]
    return {
        "classification": "normalizable scattering packets, achieved internal POVM; no local apparatus",
        "ratio_half_width": ratio_width, "boost_half_width": boost_width,
        "angular_half_width": angle_width, "angle_nodes": angle_nodes,
        "charge_nodes_per_coordinate": charge_nodes,
        "certified_continuous_rapidity_hulls": hulls,
        "achieved_record_distances": distances,
        "achieved_equal_prior_errors": [float((1 - d) / 2) for d in distances],
    }


if __name__ == "__main__":
    result = record_example()
    result["internal_packet_controls"] = [packet_example(width, nodes, reduced=True)
                                          for width, nodes in ((.001, 33), (.01, 33), (.01, 65), (.05, 65))]
    result["fixed_energy_massless_limit"] = massless_limit_control()
    result["finite_charge_controls"] = [finite_charge_example(),
                                         finite_charge_example(angle_nodes=33, charge_nodes=5)]
    target = Path(__file__).with_name("gravitational_scattering_results.json")
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="ascii")
    print(json.dumps(result, indent=2))
