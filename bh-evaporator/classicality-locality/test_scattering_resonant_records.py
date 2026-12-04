import unittest

import numpy as np

from gravitational_scattering_records import controlled_phase, packet_out_state
from scattering_parity_records import parity_fragment
from scattering_resonant_records import (
    resonance, resonance_packets, paired_packet, coherence_kernel, readout,
    ideal_detuned_distance,
    boost_constants, boost_pair_response, matched_boost_limit, normalizable_scaling_run,
    spectral_support_certificate, packed_ideal_distance, packed_packet_run,
)


class ResonantRecordTests(unittest.TestCase):
    def test_resonance_and_half_mass_source(self):
        for winding in (1, 2, 3):
            p = resonance(winding=winding)
            s = parity_fragment(mass=p["source_mass"])
            r = parity_fragment(mass=p["receiver_mass"])
            self.assertAlmostEqual(controlled_phase(s, r), -np.pi, places=11)
            self.assertAlmostEqual(controlled_phase(r, r), -2 * np.pi * winding, places=11)

    def test_ideal_records_need_y_not_ordinary_parity(self):
        _, sf, rf = resonance_packets(angle_width=0, ratio_width=0, boost_width=0)
        kernel = coherence_kernel(paired_packet(sf), paired_packet(rf))
        for n in (1, 2, 3, 100, 10000):
            result = readout(kernel, n)
            self.assertAlmostEqual(result["fixed_y_distance"], 1., places=10)
            self.assertAlmostEqual(result["ordinary_parity_distance"], 0., places=10)

    def test_no_gravity_no_record(self):
        _, sf, rf = resonance_packets(angle_nodes=2, charge_nodes=2)
        kernel = coherence_kernel(paired_packet(sf), paired_packet(rf), ell_squared=0)
        for n in (1, 100):
            self.assertEqual(readout(kernel, n)["matched_paired_distance"], 0.)

    def test_detuning_formula_matches_full_pair_integrals(self):
        for detuning in (-.03, .001, .01):
            _, sf, rf = resonance_packets(angle_width=0, ratio_width=0,
                                          boost_width=0, mass_detuning=detuning)
            kernel = coherence_kernel(paired_packet(sf), paired_packet(rf))
            for n in (1, 2, 11, 1000):
                self.assertAlmostEqual(readout(kernel, n)["fixed_y_distance"],
                                       ideal_detuned_distance(n, detuning), places=10)

    def test_full_coherent_four_fragment_state(self):
        _, sf, rf = resonance_packets(angle_nodes=1, charge_nodes=2)
        def flattened(family):
            return (tuple(c for (configs, _), _w in family for c in configs),
                    np.concatenate([a * np.sqrt(w) for (_, a), w in family]))
        full = packet_out_state([flattened(f) for f in (sf, rf, rf, rf)])
        n = len(sf[0][0][0]) // 2
        source_sides = [[2 * n * q + branch * n + k
                         for q in range(len(sf)) for k in range(n)] for branch in (0, 1)]
        kernel = coherence_kernel(paired_packet(sf), paired_packet(rf))
        expected = [np.dot(kernel["weights"], a * kernel["neighbor_response"] ** 2)
                    for a in kernel["source_response"]]
        for observer in (1, 2, 3):
            direct = []
            states = []
            for side in source_sides:
                conditional = full[side]
                amplitude = np.moveaxis(conditional, observer, 0).reshape(full.shape[observer], -1)
                rho = amplitude @ amplitude.conj().T
                rho /= np.trace(rho)
                states.append(rho)
                direct.append(2 * sum(rho[2 * n * q + n + k, 2 * n * q + k]
                                      for q in range(len(rf)) for k in range(n)))
            np.testing.assert_allclose(direct, expected, atol=2e-12)
            contrast = (kernel["source_response"][0] - kernel["source_response"][1]) / 2
            contrast *= kernel["neighbor_response"] ** 2
            phases = np.angle(contrast)
            reader = np.zeros_like(states[0])
            for q in range(len(rf)):
                for k in range(n):
                    left, right = 2 * n * q + k, 2 * n * q + n + k
                    reader[left, right] = np.exp(-1j * phases[n * q + k])
                    reader[right, left] = reader[left, right].conjugate()
            np.testing.assert_allclose(reader @ reader, np.eye(len(reader)), atol=1e-14)
            distance = np.trace(reader @ (states[0] - states[1])).real / 2
            self.assertAlmostEqual(distance, readout(kernel, 3)["matched_paired_distance"], places=12)

    def test_matched_readout_bounds_fixed_and_repeated_neighbors_contract(self):
        _, sf, rf = resonance_packets(angle_nodes=3, charge_nodes=3)
        kernel = coherence_kernel(paired_packet(sf), paired_packet(rf))
        self.assertLessEqual(np.max(abs(kernel["neighbor_response"])), 1 + 1e-14)
        matched = []
        for n in (1, 100, 1000, 10000):
            result = readout(kernel, n)
            self.assertLessEqual(result["fixed_y_distance"], result["matched_paired_distance"] + 1e-14)
            matched.append(result["matched_paired_distance"])
        self.assertTrue(np.all(np.diff(matched) <= 1e-14))

    def test_invalid_inputs(self):
        for winding in (0, -1, 1.2):
            with self.assertRaises(ValueError):
                resonance(winding=winding)
        with self.assertRaises(ValueError):
            resonance_packets(mass_detuning=-1)
        from gravitational_scattering_records import charge_packets
        with self.assertRaises(ValueError):
            paired_packet(charge_packets(.001, 2, 5, 1, 0, .0001, .0001, 2))

    def test_exact_boost_formula_against_full_sinh_phase(self):
        from gravitational_scattering_records import cross_phase
        mass = resonance()["receiver_mass"]
        env = parity_fragment(mass=mass)
        for delta in (-.01, -.0001, 0., .0001, .01):
            target = parity_fragment(mass=mass, boost=delta)
            direct = sum(np.exp(1j * (cross_phase(c, target[1]) - cross_phase(c, target[0])))
                         for c in env) / 2
            self.assertAlmostEqual(direct, boost_pair_response(delta), places=12)
        with self.assertRaises(ValueError):
            boost_pair_response(2 * boost_constants()["relative_boost_limit"])

    def test_uniform_small_boost_expansion_has_cubic_error(self):
        a, b = (boost_constants()[key] for key in ("drift", "cusp"))
        errors = []
        for width in (.001, .0005, .00025):
            delta = np.linspace(-width, width, 101)
            leading = -np.exp(1j * a * delta) * np.cos(b * delta)
            errors.append(np.max(abs(boost_pair_response(delta) - leading)))
        self.assertTrue(all(7.5 < errors[i] / errors[i + 1] < 8.5 for i in (0, 1)))

    def test_normalizable_matched_scaling_and_quadrature(self):
        coarse = normalizable_scaling_run(.000125, charge_nodes=7)
        fine = normalizable_scaling_run(.000125, charge_nodes=11)
        for left, right in zip(coarse["readouts"], fine["readouts"]):
            self.assertAlmostEqual(left["matched_paired_distance"], right["matched_paired_distance"], delta=2e-4)
            if right["scaling"] == "N*w^2":
                self.assertAlmostEqual(right["matched_paired_distance"],
                                       right["matched_limit_at_actual_count"], delta=.002)
        self.assertEqual(matched_boost_limit(0), 1.)

    def test_continuous_support_bounds_control_samples(self):
        from gravitational_scattering_records import angular_configuration
        rng = np.random.default_rng(23950)
        width = .001
        certificate = spectral_support_certificate(width, 3)
        self.assertTrue(certificate["disjoint"])
        center = np.array(parity_fragment()[0].rapidities)
        for _ in range(100):
            dr, dphi = rng.uniform(-width ** 2, width ** 2, 2)
            db = rng.uniform(-width, width)
            sample = angular_configuration(dphi, 3.01 + dr, 1., db)
            self.assertLessEqual(max(abs(np.asarray(sample.rapidities) - center)),
                                 certificate["single_window_half_width_bound"])
        self.assertFalse(spectral_support_certificate(width, 3, spacing=width)["disjoint"])

    def test_packed_ideal_against_all_logical_phases(self):
        from gravitational_scattering_records import direct_record_distances
        p = resonance()
        for n in (2, 3, 4):
            spacing = .001
            centers = spacing * (np.arange(n) - (n - 1) / 2)
            fragments = [parity_fragment(mass=p["source_mass"])]
            fragments += [parity_fragment(mass=p["receiver_mass"], boost=b) for b in centers]
            direct = direct_record_distances(fragments)
            for j in range(n):
                self.assertAlmostEqual(direct[j], packed_ideal_distance(n, spacing, j), places=11)

    def test_unequal_center_normalizable_packets_refine(self):
        coarse = packed_packet_run(.0001, 11, charge_nodes=3)
        fine = packed_packet_run(.0001, 11, charge_nodes=5)
        self.assertAlmostEqual(coarse["edge_matched_distance"], fine["edge_matched_distance"], delta=1e-8)
        self.assertLessEqual(fine["edge_constant_calibration_distance"], fine["edge_matched_distance"] + 1e-13)


if __name__ == "__main__":
    unittest.main()
