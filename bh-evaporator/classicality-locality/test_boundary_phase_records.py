import itertools
import unittest

import numpy as np

from boundary_phase_records import collective_coordinates, conditioned, distance, prime_example, reduced_state


class BoundaryPhaseRecordTests(unittest.TestCase):
    def test_collective_coordinates_is_a_unitary_relabeling(self):
        for d in (3, 5, 9):
            data = np.arange(d * d).reshape(d, d)
            transformed = collective_coordinates(data)
            np.testing.assert_array_equal(np.sort(transformed.ravel()), data.ravel())

    def test_prime_closed_forms_and_no_spatial_records(self):
        for p in (5, 7, 11, 19, 31):
            row = prime_example(p)
            self.assertAlmostEqual(row["collective_purity"], row["analytic_collective_purity"], delta=2e-14)
            self.assertAlmostEqual(row["collective_record_distance"], row["analytic_collective_record_distance"], delta=2e-14)
            np.testing.assert_allclose(row["site_record_distances"], 0, atol=2e-14)
            self.assertAlmostEqual(row["unconditioned_site_purity"], 1, delta=2e-14)

    def test_arbitrary_onsite_phases_preserve_all_fragment_distances(self):
        rng = np.random.default_rng(402)
        shape = (3,) * 4
        coords = np.indices(shape)
        state = rng.normal(size=shape) + 1j * rng.normal(size=shape)
        state /= np.linalg.norm(state)
        label = coords.sum(axis=0) % 2
        branches = [conditioned(state, label == s) for s in (0, 1)]
        angles = rng.normal(size=(4, 3)) * 7
        phase = np.exp(1j * sum(angles[j][coords[j]] for j in range(4)))
        after = [conditioned(state * phase, label == s) for s in (0, 1)]
        for size in range(1, 5):
            for fragment in itertools.combinations(range(4), size):
                self.assertAlmostEqual(distance(*branches, fragment), distance(*after, fragment), delta=2e-14)

    def test_commuting_neighbor_phases_obey_collar_bounds(self):
        rng = np.random.default_rng(912)
        shape = (2,) * 5
        coords = np.indices(shape)
        for _ in range(12):
            state = rng.normal(size=shape) + 1j * rng.normal(size=shape)
            state /= np.linalg.norm(state)
            label = (coords[0] + coords[2] + coords[4]) % 2
            branches = [conditioned(state, label == s) for s in (0, 1)]
            coeff = rng.normal(size=4) * 3
            phase = np.exp(1j * sum(coeff[j] * coords[j] * coords[j + 1] for j in range(4)))
            after = [b * phase for b in branches]
            for fragment in ((2,), (1, 2, 3), (0, 1), (3, 4)):
                expanded = tuple(j for j in range(5) if any(abs(j - k) <= 1 for k in fragment))
                interior = tuple(j for j in fragment if all(k in fragment for k in range(max(0, j - 1), min(5, j + 2))))
                current = distance(*after, fragment)
                self.assertLessEqual(current, distance(*branches, expanded) + 2e-14)
                self.assertLessEqual(distance(*branches, interior), current + 2e-14)

    def test_cross_boundary_phase_can_create_nearby_records(self):
        # Source at site zero and receiver at one: this is not an onsite phase.
        state = np.ones((2, 2), dtype=complex) / 2
        x, y = np.indices(state.shape)
        branches = [conditioned(state, x == s) for s in (0, 1)]
        after = [b * (-1.) ** (x * y) for b in branches]
        self.assertAlmostEqual(distance(*branches, (1,)), 0)
        self.assertAlmostEqual(distance(*after, (1,)), 1)

    def test_invalid_inputs(self):
        for d in (2, 3, 9):
            with self.assertRaises(ValueError):
                prime_example(d)
        with self.assertRaises(ValueError):
            collective_coordinates(np.ones((2, 2)))
        with self.assertRaises(ValueError):
            conditioned(np.ones(3), np.zeros(3))
        with self.assertRaises(ValueError):
            reduced_state(np.ones((2, 2)), (0, 0))


if __name__ == "__main__":
    unittest.main()
