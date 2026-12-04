import unittest

import numpy as np

from lapse_record_access import driven_meter_access, meter_access, ml_cost


class LapseRecordAccessTests(unittest.TestCase):
    def test_known_endpoints(self):
        self.assertEqual(ml_cost(1), (0, 0))
        self.assertEqual(ml_cost(0), (np.pi/2, .5))

    def test_optimal_positive_lapse_meters_reach_requested_error(self):
        for error in (0, .01, .1, .25, .4):
            fidelity = 4*error*(1-error)
            cost, population = ml_cost(fidelity)
            floor = .05
            lapses = [floor, floor+(1-floor)/population]
            result = meter_access(lapses, [1-population, population], cost/(1-floor))
            self.assertAlmostEqual(result["mean_elapsed"], 1)
            self.assertAlmostEqual(result["error"], error, places=7)
            self.assertAlmostEqual(result["normalized_cost"], cost)
            left, right = result["records"]
            delta = np.outer(left, left.conj())-np.outer(right, right.conj())
            direct_error = (1-np.abs(np.linalg.eigvalsh(delta)).sum()/2)/2
            self.assertAlmostEqual(direct_error, error, places=7)

    def test_random_finite_meters_respect_source_theorem(self):
        rng = np.random.default_rng(82719)
        for size in (2, 3, 7, 15):
            for _ in range(20):
                p = rng.dirichlet(np.ones(size))
                result = meter_access(rng.exponential(2, size), p, rng.uniform(-2, 2))
                self.assertGreaterEqual(result["normalized_cost"]+1e-10,
                                        result["cost_lower"])
                self.assertGreaterEqual(result["positive_cost"]+1e-10,
                                        result["cost_lower"])

    def test_rare_large_lapse_qfi_does_not_ensure_binary_access(self):
        qfis = []
        for rare_probability in (.1, .01, .001):
            floor = .1
            high = floor+(1-floor)/rare_probability
            result = meter_access([floor, high],
                                  [1-rare_probability, rare_probability], .01)
            self.assertAlmostEqual(result["mean_elapsed"], 1)
            qfis.append(result["phase_qfi"])
            distance = 1-2*result["error"]
            self.assertLessEqual(distance, 2*np.sqrt(rare_probability)+1e-12)
        self.assertTrue(all(a < b for a, b in zip(qfis, qfis[1:])))
        self.assertGreater(result["error"], .46)

    def test_positive_lapse_alone_does_not_bound_lab_duration(self):
        cost, population = ml_cost(.36)
        floor = 1.
        result = meter_access([floor, floor+cost/population],
                              [1-population, population], 1.)
        self.assertAlmostEqual(result["error"], .1)
        # The same integrated L can be run in any coordinate duration T
        # by choosing positive constant lapse N=L/T. Physical elapsed
        # time and its fluctuations do not become small with T.
        for duration in (1., .1, .001):
            instantaneous = np.array([floor, floor+cost/population])/duration
            self.assertTrue(np.all(instantaneous > 0))
            np.testing.assert_allclose(instantaneous*duration,
                                       [floor, floor+cost/population])

    def test_invalid_inputs(self):
        for fidelity in (-.1, 1.1, np.nan):
            with self.assertRaises(ValueError):
                ml_cost(fidelity)
        with self.assertRaises(ValueError):
            meter_access([-1, 1], [.5, .5], 1)
        with self.assertRaises(ValueError):
            meter_access([0, 1], [.5, .4], 1)

    def test_driven_quadrature_matches_static_case(self):
        lapses = np.array([.2, 1.1, 3.])
        p = np.array([.3, .2, .5])
        direct = meter_access(lapses, p, .7)
        driven = driven_meter_access(np.sqrt(p), [(1., np.zeros((3, 3)), np.diag(lapses))],
                                     energies=(.4, 1.1))
        self.assertAlmostEqual(driven["error"], direct["error"])
        np.testing.assert_allclose(driven["elapsed"], [p @ lapses]*2)

    def test_noncommuting_controls_respect_two_branch_bound(self):
        rng = np.random.default_rng(871239)
        for dimension in (2, 3, 5):
            for _ in range(10):
                initial = rng.normal(size=dimension)+1j*rng.normal(size=dimension)
                initial /= np.linalg.norm(initial)
                segments = []
                for _ in range(4):
                    a = rng.normal(size=(dimension, dimension))+1j*rng.normal(size=(dimension, dimension))
                    b = rng.normal(size=(dimension, dimension))+1j*rng.normal(size=(dimension, dimension))
                    segments.append((.08, a+a.conj().T, b @ b.conj().T+.01*np.eye(dimension)))
                result = driven_meter_access(initial, segments)
                self.assertGreaterEqual(result["two_branch_cost"]+1e-10, result["cost_lower"])
                for state in result["states"]:
                    self.assertAlmostEqual(np.linalg.norm(state), 1)

    def test_positive_rotating_lapse_invalidates_one_branch_static_bound(self):
        epsilon, floor, time = .1, .001, np.pi/2
        base = np.array([[epsilon, -1j], [1j, 1/epsilon]])
        zero = np.zeros((2, 2))
        for count in (400, 800):
            segments = []
            for step in range(count):
                t = (step+.5)*time/count
                rotation = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
                lapse = rotation @ base @ rotation.T+floor*np.eye(2)
                segments.append((time/count, zero, lapse))
            result = driven_meter_access([1, 0], segments)
            expected = [time*(epsilon+1/epsilon)/2+floor*time, (epsilon+floor)*time]
            np.testing.assert_allclose(result["elapsed"], expected, rtol=2e-4)
            self.assertLess(result["error"], 1e-7)
            self.assertLess(result["elapsed"][1], .2)
            self.assertLess(result["two_branch_cost"], 1.2)
            self.assertGreater(result["two_branch_cost"], result["cost_lower"])
            # Static orthogonalization cost pi/2 fails for both tau_1 and
            # the geometric mean; the weaker two-trajectory bound survives.

    def test_driven_validation_rejects_negative_lapse(self):
        with self.assertRaises(ValueError):
            driven_meter_access([1, 0], [(1, np.eye(2), np.diag([-1, 2]))])


if __name__ == "__main__":
    unittest.main()
