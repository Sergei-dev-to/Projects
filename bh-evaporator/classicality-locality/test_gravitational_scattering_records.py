import unittest

import numpy as np

from gravitational_scattering_records import (
    Configuration, balanced_triple, concatenate, controlled_phase,
    direct_record_distances, full_out_state, phase, phase_matrix,
    rapidity_hull, record_distances, record_example, signed_atoms, validate_fragment,
    angular_configuration, angular_packet, packet_record_distances, packet_example,
    separated_observer_packet_distances,
    screened_gram, gram_matrix, rest_mass_record_bound, massless_limit_control,
    charge_packets, charge_preserving_record_distance, finite_charge_example,
    packet_out_state, trace_distance,
)


class GravitationalScatteringTests(unittest.TestCase):
    def test_charge_equalities(self):
        for ratio in (3.0001, 3.01, 5, 20):
            for boost in (-1.0, 0.0, 2.0):
                fragment = balanced_triple(ratio, mass=1.7, boost=boost)
                validate_fragment(fragment)
                expected = ratio * 1.7 * np.array([np.cosh(boost), np.sinh(boost)])
                for config in fragment:
                    np.testing.assert_allclose(config.momenta().sum(axis=0), expected, atol=1e-12)

    def test_two_body_known_phase(self):
        for mass, p in ((1, .3), (2, 4)):
            config = Configuration((mass, mass), (float(np.arcsinh(p / mass)),
                                                  -float(np.arcsinh(p / mass))))
            s = 4 * (mass * mass + p * p)
            self.assertAlmostEqual(phase(config, .7), .7 * np.sqrt(s * (s - 4 * mass * mass)) / 4)

    def test_cartesian_determinant_independent_phase(self):
        config = concatenate((balanced_triple()[0], balanced_triple(4, .7, .4)[1]))
        momenta = config.momenta()
        direct = sum(abs(np.linalg.det(momenta[[i, j]])) / 2
                     for i in range(len(momenta)) for j in range(i))
        self.assertAlmostEqual(phase(config), direct, places=12)

    def test_lorentz_invariance(self):
        left, right = balanced_triple(), balanced_triple(3.1, .7, .6)
        expected = controlled_phase(left, right)
        for boost in (-3, -.5, 2):
            shifted = [tuple(c.boosted(boost) for c in f) for f in (left, right)]
            self.assertAlmostEqual(controlled_phase(*shifted), expected, places=11)

    def test_separated_bands_no_controlled_phase(self):
        self.assertAlmostEqual(controlled_phase(balanced_triple(),
                                               balanced_triple(3.01, 1, 3)), 0, places=11)

    def test_inside_source_hull_but_no_source_atom_is_null(self):
        source = balanced_triple()
        observer = balanced_triple(3.0001, 1, .4)
        lo, hi = rapidity_hull(observer)
        self.assertTrue(all(not lo < y < hi for y, _ in signed_atoms(source)))
        self.assertAlmostEqual(controlled_phase(source, observer), 0, places=12)

    def test_source_atom_in_band_can_record(self):
        self.assertGreater(abs(controlled_phase(balanced_triple(), balanced_triple(3.01))), .001)

    def test_exponential_moment_cancellation(self):
        for boost in (0, 1):
            atoms = signed_atoms(balanced_triple(5, 1, boost))
            for sign in (-1, 1):
                self.assertAlmostEqual(sum(m * np.exp(sign * y) for y, m in atoms), 0, places=12)

    def test_full_state_vs_phase_formula(self):
        fragments = (balanced_triple(), balanced_triple(3.2, 2, .2),
                     balanced_triple(4, .7, -.5), balanced_triple(3.1, 3, 1))
        for coupling in (0, .1, 1, 3):
            state = full_out_state(fragments, coupling)
            self.assertAlmostEqual(float(np.vdot(state, state).real), 1)
            np.testing.assert_allclose(direct_record_distances(fragments, coupling),
                                       record_distances(phase_matrix(fragments, coupling)), atol=2e-13)

    def test_spectator_crosstalk_is_not_discarded(self):
        source = balanced_triple()
        observer = balanced_triple(3.2, 2, .2)
        spectator = balanced_triple(4, 1, -.1)
        theta = controlled_phase(observer, spectator)
        spectator = balanced_triple(4, np.pi / abs(theta), -.1)
        fragments = (source, observer, spectator)
        self.assertGreater(record_distances(phase_matrix(fragments[:2]))[0], .01)
        self.assertLess(direct_record_distances(fragments)[0], 1e-10)

    def test_three_disjoint_record_example(self):
        result = record_example()
        np.testing.assert_allclose(result["direct_record_distances"], 1, atol=1e-9)
        theta = np.asarray(result["controlled_phase_matrix"])
        np.testing.assert_allclose(theta[1:, 1:], 0, atol=1e-9)
        hulls = result["observer_rapidity_hulls"]
        self.assertTrue(all(hulls[j][1] < hulls[j + 1][0] for j in range(len(hulls) - 1)))

    def test_massless_fixed_charge_control(self):
        # Two alternatives in each sector have unchanged total left/right energy.
        left = ((1, 3), (2, 2))
        right = ((2, 5), (3, 4))
        phases = np.array([[sum(a) * sum(b) for b in right] for a in left])
        self.assertEqual(phases[1, 1] - phases[1, 0] - phases[0, 1] + phases[0, 0], 0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            balanced_triple(3)
        with self.assertRaises(ValueError):
            Configuration((0,), (1,))
        with self.assertRaises(ValueError):
            validate_fragment((Configuration((1,), (0,)), Configuration((1,), (1,))))
        with self.assertRaises(ValueError):
            phase(balanced_triple()[0], -1)

    def test_angular_shell_conservation(self):
        for angle in np.linspace(0, 2 * np.pi, 17):
            config = angular_configuration(angle, 5, 2, .7)
            np.testing.assert_allclose(config.momenta().sum(axis=0),
                                       10 * np.array([np.cosh(.7), np.sinh(.7)]), atol=1e-12)

    def test_zero_width_packet_reproduces_ideal(self):
        result = packet_example(0, 5)
        np.testing.assert_allclose(result["record_distances"], 1, atol=1e-9)

    def test_local_self_phases_do_not_change_discrimination(self):
        packets = [angular_packet(.04, 3), angular_packet(.02, 3, 3.1, 4, .1)]
        np.testing.assert_allclose(packet_record_distances(packets, include_self=True),
                                   packet_record_distances(packets, include_self=False), atol=1e-12)

    def test_internal_packet_convergence_and_records(self):
        coarse, fine = packet_example(.01, 33, True), packet_example(.01, 65, True)
        np.testing.assert_allclose(coarse["record_distances"], fine["record_distances"], atol=8e-6)
        self.assertGreater(min(fine["record_distances"]), .7)
        self.assertAlmostEqual(fine["total_state_norm"], 1)

    def test_narrow_packets_retain_three_good_records(self):
        result = packet_example(.001, 33, True)
        self.assertLess(max(result["equal_prior_errors"]), .003)

    def test_separated_packet_reduction_against_full_state(self):
        full, reduced = packet_example(.01, 5), packet_example(.01, 5, True)
        np.testing.assert_allclose(full["record_distances"], reduced["record_distances"], atol=1e-10)

    def test_packet_reduction_rejects_overlapping_observers(self):
        packet = angular_packet(.01, 3)
        with self.assertRaises(ValueError):
            separated_observer_packet_distances((packet, packet, packet))

    def test_screened_kernel_equals_direct_controlled_phase(self):
        source = balanced_triple()
        for boost in (-2, -.5, 0, .2, 1, 2):
            observer = balanced_triple(3.1, .7, boost)
            self.assertAlmostEqual(-screened_gram(source, observer),
                                   controlled_phase(source, observer), places=11)

    def test_screened_gram_positive_and_cauchy_bound(self):
        fragments = [balanced_triple(4 + i / 4, .5 + i / 10, (i - 3) / 5) for i in range(7)]
        gram = gram_matrix(fragments)
        self.assertGreater(np.linalg.eigvalsh(gram).min(), -1e-12)
        for i in range(len(fragments)):
            for j in range(len(fragments)):
                self.assertLessEqual(gram[i, j] ** 2, gram[i, i] * gram[j, j] + 1e-12)

    def test_rest_mass_record_bound(self):
        for mass in (.03, .1, .3):
            source = balanced_triple(5 / mass, mass)
            for boost in (-3, -.5, 0, .5, 3):
                observer = balanced_triple(7 / mass, mass, boost)
                theta = -screened_gram(source, observer)
                self.assertLessEqual(abs(theta), 9 * mass * mass + 1e-13)
                self.assertLessEqual(abs(np.sin(theta / 2)),
                                     rest_mass_record_bound(source, observer) + 1e-13)

    def test_fixed_energy_massless_limit(self):
        rows = massless_limit_control()
        self.assertLess(rows[-1]["trace_distance"], 1e-5)
        for row in rows:
            self.assertLessEqual(row["trace_distance"], row["rest_mass_bound"] + 1e-12)

    def test_disjoint_band_bessel_bound(self):
        source = balanced_triple()
        observers = [balanced_triple(3.01, 1, center) for center in (0, .867, 1.317)]
        gram = gram_matrix((source, *observers))
        np.testing.assert_allclose(gram[1:, 1:] - np.diag(np.diag(gram)[1:]), 0, atol=1e-13)
        self.assertLessEqual(sum(gram[0, j] ** 2 / gram[j, j] for j in range(1, 4)),
                             gram[0, 0] + 1e-12)

    def test_charge_phase_decomposition(self):
        configuration = concatenate((balanced_triple()[0], balanced_triple(4, .7, .4)[1]))
        energy, momentum = configuration.momenta().sum(axis=0)
        masses, ys = configuration.masses, configuration.rapidities
        charge_part = (energy ** 2 - momentum ** 2 - sum(m * m for m in masses)) / 4
        residual = sum(masses[i] * masses[j] * np.exp(-abs(ys[i] - ys[j])) / 2
                       for i in range(len(masses)) for j in range(i))
        self.assertAlmostEqual(phase(configuration), charge_part - residual, places=11)

    def test_zero_charge_width_matches_coherent_shell_packet(self):
        source = charge_packets(.01, 5, 5, 1, 0, 0, 0)
        observer = charge_packets(.01, 5, 3.01, 200, 0, 0, 0)
        expected = packet_record_distances((source[0][0], observer[0][0]), include_self=False)[0]
        self.assertAlmostEqual(charge_preserving_record_distance(source, observer), expected, places=11)

    def test_finite_charge_records(self):
        result = finite_charge_example(angle_nodes=9)
        self.assertLess(max(result["achieved_equal_prior_errors"]), .004)

    def test_charge_quadrature_convergence(self):
        low = finite_charge_example(angle_nodes=9, charge_nodes=3)
        high = finite_charge_example(angle_nodes=9, charge_nodes=5)
        np.testing.assert_allclose(low["achieved_record_distances"], high["achieved_record_distances"], atol=1e-6)

    def test_charge_packet_normalization_and_threshold(self):
        packets = charge_packets(.01, 3, 5, 1, 0, .1, .1)
        self.assertAlmostEqual(sum(w * np.vdot(a, a).real for (_, a), w in packets), 1)
        with self.assertRaises(ValueError):
            charge_packets(.01, 3, 3.01, 1, 0, .02, 0)

    def test_finite_charge_readout_against_full_four_fragment_state(self):
        mass_list = record_example()["observer_particle_masses"]
        charge_families = [charge_packets(.001, 2, 5, 1, 0, .0001, .0001, 2)]
        charge_families.extend(charge_packets(.001, 2, 3.01, m, b, .0001, .0001, 2)
                               for m, b in zip(mass_list, (0, .8670147264905651, 1.3169578969248166)))
        flattened = [(tuple(c for (configs, _), _w in family for c in configs),
                      np.concatenate([a * np.sqrt(w) for (_, a), w in family]))
                     for family in charge_families]
        state = packet_out_state(flattened)
        shell_dim = 4
        results = []
        for j in range(1, 4):
            rho_by_branch = []
            self_phase = np.array([phase(c) for c in flattened[j][0]])
            compensation = np.exp(-1j * self_phase)
            for branch in range(2):
                indices = [q * shell_dim + branch * 2 + node for q in range(4) for node in range(2)]
                conditional = state[indices]
                amplitude = np.moveaxis(conditional, j, 0).reshape(16, -1)
                rho = amplitude @ amplitude.conj().T
                rho /= np.trace(rho)
                rho *= compensation[:, None] * compensation.conj()[None, :]
                rho_by_branch.append(sum(rho[q * shell_dim:(q + 1) * shell_dim,
                                                q * shell_dim:(q + 1) * shell_dim] for q in range(4)))
            results.append(trace_distance(*rho_by_branch))
        reduced = [charge_preserving_record_distance(charge_families[0], f) for f in charge_families[1:]]
        np.testing.assert_allclose(results, reduced, atol=2e-10)


if __name__ == "__main__":
    unittest.main()
