import unittest

import numpy as np
from scipy.integrate import quad

from spectral_record_typicality import (binary_entropy, haar_moments,
                                       record_probability_bound, sample_moments)
from spectral_record_rigidity import conditional_record_budget, entropy, shannon


class SpectralRecordTypicalityTests(unittest.TestCase):
    def test_structured_preexisting_records_saturate_budget(self):
        p = np.zeros(16)
        p[0] = p[-1] = .5
        states = [np.diag(np.eye(8)[index]) for index in (0, 7)]
        result = conditional_record_budget(states, [.5, .5])
        self.assertAlmostEqual(sum(result["holevo_each_fragment_bits"]), 4-shannon(p))
        np.testing.assert_allclose(result["helstrom_error_each_fragment"], 0, atol=1e-14)

    def test_nonstationary_source_pinching_budget(self):
        rng = np.random.default_rng(317)
        for _ in range(24):
            p = rng.dirichlet(np.ones(8))
            u, _ = np.linalg.qr(rng.normal(size=(8, 8))+1j*rng.normal(size=(8, 8)))
            omega = (u*p)@u.conj().T
            blocks = [omega[:4, :4], omega[4:, 4:]]
            q = np.array([np.trace(b).real for b in blocks])
            conditional = [b/weight for b, weight in zip(blocks, q)]
            budget = conditional_record_budget(conditional, q)
            spectral_upper = 3-shannon(p)-1+shannon(q)
            self.assertLessEqual(sum(budget["holevo_each_fragment_bits"]),
                                 spectral_upper+1e-12)
            pinched_entropy = shannon(q)+sum(weight*entropy(b)
                                            for weight, b in zip(q, conditional))
            self.assertGreater(pinched_entropy-shannon(p), 1e-5)

    def test_two_dimensional_entropy_moments_by_quadrature(self):
        mean = quad(lambda p: 1-binary_entropy(p), 0, 1)[0]
        variance = quad(lambda p: (1-binary_entropy(p)-mean)**2, 0, 1)[0]
        exact = haar_moments(2)
        self.assertAlmostEqual(mean, exact["deficit_mean_bits"], places=11)
        self.assertAlmostEqual(variance, exact["deficit_variance_bits2"], places=11)

    def test_purity_fourth_moments(self):
        for d in (2, 16, 4096):
            fourth = (24+4*(d-1))/((d+1)*(d+2)*(d+3))
            self.assertAlmostEqual(fourth-(2/(d+1))**2,
                                   haar_moments(d)["purity_variance"], places=14)

    def test_independent_dirichlet_sampling(self):
        for d in (16, 64):
            exact, observed = haar_moments(d), sample_moments(d)
            for key, variance in (("deficit_mean_bits", "deficit_variance_bits2"),
                                  ("purity_mean", "purity_variance")):
                self.assertLess(abs(observed[key]-exact[key]),
                                6*np.sqrt(exact[variance]/observed["samples"]))
                self.assertLess(abs(observed[variance]/exact[variance]-1), .08)

    def test_probability_scaling_and_dynamic_penalty(self):
        small = record_probability_bound(4096)
        large = record_probability_bound(65536)
        self.assertLess(large["existence_probability_upper_bound"],
                        small["existence_probability_upper_bound"]/10)
        dynamic = record_probability_bound(65536, fragment_dimension=2)
        self.assertGreater(dynamic["existence_probability_upper_bound"],
                           large["existence_probability_upper_bound"])
        self.assertLess(dynamic["existence_probability_upper_bound"], .0001)

    def test_uninformative_conditions_are_vacuous(self):
        for kwargs in ({"error": .5}, {"source_entropy_min": .1},
                       {"fragment_dimension": 100},
                       {"fragment_dimension": 2, "purity_cap_factor": .5}):
            self.assertEqual(record_probability_bound(256, **kwargs)
                             ["existence_probability_upper_bound"], 1.)

    def test_keeps_pointer_entropy_deficit(self):
        row = record_probability_bound(4096, records=1)
        self.assertAlmostEqual(row["required_deficit_bits"], 1-binary_entropy(.05))

    def test_invalid_inputs(self):
        for args in ({"dimension": 3}, {"dimension": 4, "records": 0},
                     {"dimension": 4, "error": -.1},
                     {"dimension": 4, "fragment_dimension": 1}):
            with self.assertRaises(ValueError):
                record_probability_bound(**args)


if __name__ == "__main__":
    unittest.main()
