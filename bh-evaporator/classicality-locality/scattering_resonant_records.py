"""Normalizable-packet audit of overlapping gravitational phase records.

Readouts are charge-preserving internal operators, not localized apparatuses.
Every pair phase is retained; unobserved-pair cancellation follows by trace.
"""

from dataclasses import dataclass
import json
from pathlib import Path

import numpy as np
from scipy.special import erf

from gravitational_scattering_records import charge_packets, controlled_phase
from scattering_parity_records import parity_fragment


@dataclass(frozen=True)
class PairedPacket:
    plus: tuple
    minus: tuple
    weights: np.ndarray


def paired_packet(family):
    plus, minus, weights = [], [], []
    for (configs, amplitudes), charge_weight in family:
        n = len(configs) // 2
        if len(configs) != 2 * n or n == 0:
            raise ValueError("Two equal-size branches are required")
        if not np.allclose(amplitudes[:n], amplitudes[n:], rtol=0, atol=1e-14):
            raise ValueError("The paired readout assumes equal initial branch amplitudes")
        for left, right in zip(configs[:n], configs[n:]):
            charge = left.momenta().sum(axis=0)
            boost = np.arctanh(charge[1] / charge[0])
            if left.masses != right.masses or not np.allclose(
                    np.asarray(left.rapidities) + right.rapidities, 2 * boost,
                    rtol=0, atol=1e-11):
                raise ValueError("Branches must be related by internal COM parity")
        if charge_weight < 0:
            raise ValueError("Packet probabilities must be nonnegative")
        plus.extend(configs[:n])
        minus.extend(configs[n:])
        weights.extend(2 * charge_weight * np.abs(amplitudes[:n]) ** 2)
    weights = np.asarray(weights)
    if not np.isclose(weights.sum(), 1):
        raise ValueError("Conditional packet weights must sum to one")
    return PairedPacket(tuple(plus), tuple(minus), weights)


def resonance(ratio=3.01, winding=1):
    if not isinstance(winding, (int, np.integer)) or winding < 1:
        raise ValueError("A positive integer resonance winding is required")
    unit = parity_fragment(ratio=ratio)
    gram = -controlled_phase(unit, unit)
    receiver_mass = float(np.sqrt(2 * np.pi * winding / gram))
    return {"ratio": ratio, "winding": int(winding),
            "receiver_mass": receiver_mass,
            "source_mass": receiver_mass / (2 * winding),
            "unit_gram": gram}


def resonance_packets(angle_width=.001, ratio_width=.0001, boost_width=.0001,
                      angle_nodes=5, charge_nodes=5, mass_detuning=0., ratio=3.01):
    parameters = resonance(ratio)
    if mass_detuning <= -1 or not np.isfinite(mass_detuning):
        raise ValueError("Receiver mass must remain finite and positive")
    def family(mass):
        return charge_packets(angle_width, angle_nodes, ratio, mass, 0.,
                              ratio_width, boost_width, charge_nodes,
                              angular_split=True, angle_centers=(0., np.pi))
    return (parameters, family(parameters["source_mass"]),
            family(parameters["receiver_mass"] * (1 + mass_detuning)))


def cross_array(environment, targets, ell_squared=1.):
    """Full sinh pair phase, with environment on axis zero."""
    ye = np.asarray([c.rapidities for c in environment])
    yt = np.asarray([c.rapidities for c in targets])
    me = np.asarray([c.masses for c in environment])
    mt = np.asarray([c.masses for c in targets])
    return ell_squared / 2 * np.sum(
        me[:, None, :, None] * mt[None, :, None, :]
        * np.abs(np.sinh(ye[:, None, :, None] - yt[None, :, None, :])), axis=(2, 3))


def coherence_kernel(source, receiver, ell_squared=1., chunk_size=32, neighbor=None):
    """Return source responses a_s(z) and one-neighbor response c(z).

    z labels the matched internal angle and charge fiber in the read receiver.
    Raising c(z) to a power must precede integrating z.
    """
    if ell_squared < 0 or not np.isfinite(ell_squared):
        raise ValueError("ell_squared must be finite and nonnegative")
    if not isinstance(chunk_size, int) or chunk_size < 1:
        raise ValueError("chunk_size must be a positive integer")
    n = len(receiver.plus)
    neighbor = receiver if neighbor is None else neighbor
    response = np.empty((2, n), complex)
    neighbor_response = np.empty(n, complex)
    for start in range(0, n, chunk_size):
        stop = min(n, start + chunk_size)
        plus, minus = receiver.plus[start:stop], receiver.minus[start:stop]
        def average(configs, weights):
            delta = (cross_array(configs, minus, ell_squared)
                     - cross_array(configs, plus, ell_squared))
            return np.einsum("i,ij->j", weights, np.exp(1j * delta))
        response[0, start:stop] = average(source.plus, source.weights)
        response[1, start:stop] = average(source.minus, source.weights)
        neighbor_response[start:stop] = (
            average(neighbor.plus, neighbor.weights)
            + average(neighbor.minus, neighbor.weights)) / 2
    return {"source_response": response, "neighbor_response": neighbor_response,
            "weights": receiver.weights}


def readout(kernel, receivers):
    if not isinstance(receivers, (int, np.integer)) or receivers < 1:
        raise ValueError("At least one receiver is required")
    a = kernel["source_response"]
    contrast = (a[0] - a[1]) / 2 * kernel["neighbor_response"] ** (receivers - 1)
    integrated = np.dot(kernel["weights"], contrast)
    fixed_y = float(abs(integrated.imag))
    matched = float(np.dot(kernel["weights"], np.abs(contrast)))
    return {"receivers": int(receivers), "fixed_y_distance": fixed_y,
            "ordinary_parity_distance": float(abs(integrated.real)),
            "matched_paired_distance": matched,
            "fixed_y_equal_prior_error": (1 - fixed_y) / 2,
            "matched_equal_prior_error": (1 - matched) / 2}


def ideal_detuned_distance(receivers, mass_detuning):
    factor = 1 + mass_detuning
    return float(abs(np.sin(np.pi * factor / 2)
                     * np.cos(np.pi * factor ** 2) ** (receivers - 1)))


def boost_constants(ratio=3.01):
    parameters = resonance(ratio)
    ys = parity_fragment(ratio=ratio)[0].rapidities
    a2, a1 = ys[0], -ys[1]
    m2 = parameters["receiver_mass"] ** 2
    drift = m2 / 2 * (-np.cosh(2 * a2) - 4 * np.cosh(a2 - a1) + 4 * np.cosh(2 * a1))
    cusp = 5 * m2 / 2
    return {"drift": float(drift), "cusp": float(cusp),
            "relative_boost_limit": float(min(a2 - a1, 2 * a1))}


def boost_pair_response(relative_boost, ratio=3.01):
    constants = boost_constants(ratio)
    delta = np.asarray(relative_boost)
    if np.any(abs(delta) >= constants["relative_boost_limit"]):
        raise ValueError("Boost reaches an additional rapidity ordering change")
    center = constants["drift"] * np.sinh(delta)
    half_difference = np.pi * np.cosh(delta) - constants["cusp"] * abs(np.sinh(delta))
    return np.exp(1j * center) * np.cos(half_difference)


def matched_boost_limit(scaled_number, ratio=3.01):
    """Limit of the paired matched distance at N*w^2=scaled_number."""
    if scaled_number < 0 or not np.isfinite(scaled_number):
        raise ValueError("The scaled receiver count must be finite and nonnegative")
    if scaled_number == 0:
        return 1.
    constants = boost_constants(ratio)
    a, b = constants["drift"], constants["cusp"]
    z = np.sqrt(scaled_number / 2) * b
    return float(np.exp(-scaled_number * (a * a + b * b) / 6)
                 * np.sqrt(np.pi) * erf(z) / (2 * z))


def normalizable_scaling_run(width=.001, charge_nodes=9):
    """All widths positive; charge/angle widths shrink faster than boost width."""
    if width <= 0:
        raise ValueError("A positive boost width is required")
    _, sf, rf = resonance_packets(angle_width=width ** 2, ratio_width=width ** 2,
                                  boost_width=width, angle_nodes=2, charge_nodes=charge_nodes)
    kernel = coherence_kernel(paired_packet(sf), paired_packet(rf))
    constants = boost_constants()
    a, b = constants["drift"], constants["cusp"]
    rows = []
    for phase in (1., 3.):
        n = max(1, int(round(phase / (abs(a) * width))))
        result = readout(kernel, n)
        result["scaling"] = "N*w"
        result["fixed_y_limit_at_actual_count"] = float(abs(np.sinc(a * n * width / np.pi)))
        rows.append(result)
    for damping in (1., 3.):
        n = max(1, int(round(damping / (b * width) ** 2)))
        result = readout(kernel, n)
        result["scaling"] = "N*w^2"
        result["matched_limit_at_actual_count"] = matched_boost_limit(n * width ** 2)
        # The rapidly oscillating fixed readout is not resolved at arbitrary N.
        for key in ("fixed_y_distance", "fixed_y_equal_prior_error", "ordinary_parity_distance"):
            result.pop(key)
        rows.append(result)
    return {"boost_width": width, "other_widths": width ** 2,
            "charge_nodes": charge_nodes, "readouts": rows}


def spectral_support_certificate(width, receivers, spacing=None, ratio=3.01):
    if width <= 0 or ratio - width ** 2 <= 3 or receivers < 1:
        raise ValueError("Positive width and receiver count above mass threshold required")
    spacing = 3 * width if spacing is None else spacing
    amin = np.sqrt(2 * (((ratio - width ** 2) / 3) ** 2 - 1))
    amax = np.sqrt(2 * ((ratio + width ** 2 - 2) ** 2 - 1))
    dr = np.sqrt(1 + amax ** 2) / (1.5 * amin)
    dphi = amax * (np.sqrt(1 + amax ** 2) + 1)
    rho = width + (dr + dphi) * width ** 2
    f = parity_fragment(ratio=ratio)
    separation = min(abs(np.asarray(f[0].rapidities) - f[1].rapidities))
    span = (receivers - 1) * spacing
    return {"single_window_half_width_bound": float(rho), "spacing": float(spacing),
            "same_branch_gap_bound": float(spacing - 2 * rho),
            "opposite_branch_gap_bound": float(separation - span - 2 * rho),
            "disjoint": bool(spacing > 2 * rho and separation > span + 2 * rho),
            "pair_ordering_valid": bool(span + 2 * rho < boost_constants(ratio)["relative_boost_limit"])}


def packed_ideal_distance(receivers, spacing, target=None):
    target = receivers - 1 if target is None else target
    centers = spacing * (np.arange(receivers) - (receivers - 1) / 2)
    d = centers[target] - np.delete(centers, target)
    constants = boost_constants()
    source_half_phase = (np.pi * np.cosh(centers[target])
                         - constants["cusp"] * abs(np.sinh(centers[target]))) / 2
    return float(abs(np.sin(source_half_phase)) * np.prod(abs(boost_pair_response(d))))


def packed_packet_run(width=.0001, receivers=11, charge_nodes=3):
    certificate = spectral_support_certificate(width, receivers)
    if not certificate["disjoint"] or not certificate["pair_ordering_valid"]:
        raise ValueError("The spectral support or pair ordering gate failed")
    parameters = resonance()
    centers = certificate["spacing"] * (np.arange(receivers) - (receivers - 1) / 2)
    def packet(mass, boost):
        return paired_packet(charge_packets(width ** 2, 2, 3.01, mass, boost,
                                            width ** 2, width, charge_nodes,
                                            angular_split=True, angle_centers=(0, np.pi)))
    source = packet(parameters["source_mass"], 0.)
    target = packet(parameters["receiver_mass"], centers[-1])
    product = np.ones(len(target.weights), complex)
    for center in centers[:-1]:
        neighbor = packet(parameters["receiver_mass"], center)
        kernel = coherence_kernel(source, target, neighbor=neighbor)
        product *= kernel["neighbor_response"]
    if receivers == 1:
        kernel = coherence_kernel(source, target)
    contrast = (kernel["source_response"][0] - kernel["source_response"][1]) / 2 * product
    a, b = (boost_constants()[key] for key in ("drift", "cusp"))
    # A single precomputed angle per receiver, not a charge-dependent correction.
    central_phase = np.pi / 2 + a / 2 * np.sinh(centers[-1])
    central_phase += a * np.sinh(centers[-1] - centers[:-1]).sum() + (receivers - 1) * np.pi
    fixed_calibrated = float(abs(np.real(np.exp(-1j * central_phase) * np.dot(target.weights, contrast))))
    return {"boost_width": width, "other_widths": width ** 2, "receivers": receivers,
            "charge_nodes": charge_nodes, "support": certificate,
            "edge_matched_distance": float(np.dot(target.weights, abs(contrast))),
            "edge_constant_calibration_distance": fixed_calibrated,
            "edge_ideal_distance": packed_ideal_distance(receivers, certificate["spacing"]),
            "edge_leading_limit": float(np.exp(-b * b * certificate["spacing"] ** 2 * receivers ** 3 / 6))}


def packet_run(angle_nodes=5, charge_nodes=5, scale=1., counts=(1, 10, 100, 1000, 10000)):
    parameters, sf, rf = resonance_packets(angle_width=.001 * scale,
                                           ratio_width=.0001 * scale,
                                           boost_width=.0001 * scale,
                                           angle_nodes=angle_nodes, charge_nodes=charge_nodes)
    kernel = coherence_kernel(paired_packet(sf), paired_packet(rf))
    c = kernel["neighbor_response"]
    return {"parameters": parameters, "width_scale": scale,
            "angle_nodes_per_half_window": angle_nodes, "charge_nodes": charge_nodes,
            "neighbor_modulus_range": [float(abs(c).min()), float(abs(c).max())],
            "neighbor_residual_argument_range": [float(np.angle(-c).min()), float(np.angle(-c).max())],
            "readouts": [readout(kernel, n) for n in counts]}


def example():
    return {"classification": "overlapping intrinsic records; no spatial reader or novelty clearance",
            "convergence_caution": "Fixed-Y at N=10000 in the broad-packet runs is unconverged; do not interpret the apparent revival",
            "baseline": packet_run(), "refined": packet_run(angle_nodes=9, charge_nodes=9),
            "boost_constants": boost_constants(),
            "normalizable_scaling": [normalizable_scaling_run(w) for w in (.001, .0005, .00025, .000125)],
            "scaling_refinement": normalizable_scaling_run(.000125, charge_nodes=13),
            "spectral_capacity": [packed_packet_run(w, n) for w, n in
                                  ((.001, 3), (.0001, 11), (.00001, 53), (.000001, 247))],
            "spectral_refinement": packed_packet_run(.000001, 247, charge_nodes=5),
            "ideal_detuning": [{"fractional_mass_error": error,
                                 "readouts": [{"receivers": n,
                                               "distance": ideal_detuned_distance(n, error)}
                                              for n in (1, 10, 100, 1000, 10000)]}
                                for error in (0., .001, .01)]}


if __name__ == "__main__":
    result = example()
    Path(__file__).with_name("scattering_resonant_results.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="ascii")
    print(json.dumps(result, indent=2))
