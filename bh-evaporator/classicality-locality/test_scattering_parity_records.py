import unittest

import numpy as np

from gravitational_scattering_records import (
    angular_configuration, phase, charge_packets, packet_out_state,
)
from scattering_shape_records import direct_quarter_turn_overlaps
from scattering_parity_records import parity_example, parity_probabilities


class ParityRecordTests(unittest.TestCase):
    def test_parity_related_packets_have_identical_self_phase(self):
        for angle, ratio, mass, boost in ((.003, 3.01, 78.8, .04), (.71, 5.2, 2, 1.7)):
            left = angular_configuration(angle, ratio, mass, boost)
            right = angular_configuration(angle + np.pi, ratio, mass, boost)
            np.testing.assert_allclose(left.momenta().sum(axis=0), right.momenta().sum(axis=0))
            self.assertAlmostEqual(phase(left), phase(right), places=9)

    def test_two_outcome_parity_projectors(self):
        rng = np.random.default_rng(945)
        raw = rng.normal(size=(8, 3)) + 1j * rng.normal(size=(8, 3))
        state = raw @ raw.conj().T
        state /= np.trace(state)
        swap = np.kron([[0, 1], [1, 0]], np.eye(4))
        direct = [np.trace((np.eye(8) + sign * swap) @ state).real / 2 for sign in (1, -1)]
        np.testing.assert_allclose(parity_probabilities(state), direct)

    def test_no_gravity_has_no_parity_record(self):
        source = charge_packets(.001, 3, 5, 1, 0, .0001, .0001, 2)
        observer = charge_packets(.001, 3, 3.01, 78.8, .04, .0001, .0001, 2,
                                  angle_centers=(0, np.pi))
        np.testing.assert_allclose(direct_quarter_turn_overlaps(source, observer, 0), [.5, .5])

    def test_three_good_parity_records_and_refinement(self):
        coarse = parity_example(nodes=5, charge_nodes=2)
        fine = parity_example(nodes=9, charge_nodes=3)
        first = [r["distance"] for r in coarse["observers"]]
        second = [r["distance"] for r in fine["observers"]]
        np.testing.assert_allclose(first, second, atol=1e-8)
        self.assertGreater(min(second), .9979)
        self.assertLess(max(r["direct_dense_probability_difference"] for r in fine["observers"]), 1e-10)
        hulls = fine["continuous_observer_hulls"]
        self.assertTrue(all(hulls[i][1] < hulls[i + 1][0] for i in range(2)))

    def test_full_four_fragment_state_retains_all_phases(self):
        example = parity_example(nodes=1, charge_nodes=1, check_dense=False)
        families = [charge_packets(.001, 1, 5, 1, 0, .0001, .0001, 2)]
        for row in example["observers"]:
            families.append(charge_packets(.001, 1, 3.01, row["mass_per_particle"], row["boost"],
                                           .0001, .0001, 2, angular_split=True, angle_centers=(0, np.pi)))
        flattened = [(tuple(c for (configs, _), _w in family for c in configs),
                      np.concatenate([a * np.sqrt(w) for (_, a), w in family])) for family in families]
        full = packet_out_state(flattened)
        for observer in range(1, 4):
            direct = []
            for branch in (0, 1):
                conditional = full[[2 * q + branch for q in range(4)]]
                amplitude = np.moveaxis(conditional, observer, 0).reshape(16, -1)
                rho = amplitude @ amplitude.conj().T
                rho /= np.trace(rho)
                internal = sum(rho[4 * q:4 * (q + 1), 4 * q:4 * (q + 1)] for q in range(4))
                direct.append(parity_probabilities(internal))
            overlaps = direct_quarter_turn_overlaps(families[0], families[observer])
            reduced = np.column_stack(((1 + 2 * overlaps.real) / 2, (1 - 2 * overlaps.real) / 2))
            np.testing.assert_allclose(direct, reduced, atol=1e-10)


if __name__ == "__main__":
    unittest.main()
