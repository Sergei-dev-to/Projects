import unittest

import numpy as np
from scipy.special import logsumexp

from holographic_charge_weights import (charge_log_mgf, log_binomial,
                                        posterior_log_mgf, record_distribution,
                                        solve_complex)
from syk_thermal_kernels import solve


class ChargeWeightTests(unittest.TestCase):
    def test_hot_exact_distribution(self):
        n, m = 18, 8
        weights = np.exp(log_binomial(n, np.arange(n+1))-n*np.log(2))
        rows = record_distribution(weights, m)
        self.assertAlmostEqual(logsumexp([r["log_probability"] for r in rows]), 0, places=13)
        for row in rows:
            self.assertAlmostEqual(row["log_specific"], -m*np.log(2), places=12)
            self.assertAlmostEqual(row["mean"], row["occupied"]-m/2, places=12)
            self.assertAlmostEqual(row["variance"], (n-m)/4, places=12)

    def test_canonical_support_and_no_charge_shift(self):
        weights = np.zeros(13)
        weights[6] = 1
        rows = record_distribution(weights, 8)
        for row in rows:
            if row["mean"] is not None:
                self.assertEqual(row["mean"], 0)
                self.assertEqual(row["variance"], 0)
        self.assertIsNone(rows[-1]["mean"])
        self.assertEqual(rows[-1]["log_probability"], -np.inf)

    def test_convex_order_and_total_variance(self):
        rng = np.random.default_rng(3042)
        for n in (6, 14, 25):
            weights = rng.dirichlet(np.ones(n+1))
            charge = np.arange(n+1)-n/2
            mean = weights @ charge
            variance = weights @ (charge-mean)**2
            for m in (0, n//2, n):
                rows = record_distribution(weights, m)
                conditioned = sum(np.exp(r["log_probability"])*
                                  (r["variance"]+(r["mean"]-mean)**2) for r in rows)
                self.assertAlmostEqual(conditioned, variance, places=10)
                for tilt in (-2, -0.3, 0.3, 2):
                    self.assertLessEqual(posterior_log_mgf(rows, tilt),
                                         charge_log_mgf(weights, tilt)+1e-12)

    def test_coarsening_and_hot_posterior_mgf(self):
        n = 20
        weights = np.exp(log_binomial(n, np.arange(n+1))-n*np.log(2))
        for tilt in (-1, 0.4, 1.3):
            previous = -np.inf
            for m in range(n+1):
                value = posterior_log_mgf(record_distribution(weights, m), tilt)
                self.assertAlmostEqual(value, m*np.log(np.cosh(tilt/2)), places=12)
                self.assertGreaterEqual(value+1e-12, previous)
                previous = value

    def test_gibbs_mgf_identity(self):
        charge = np.arange(13)-6
        beta, mu, tilt = 3, 0.04, 0.8
        log_degeneracy = log_binomial(12, np.arange(13))
        energy = 0.17*charge**2+0.007*charge**4
        logz = logsumexp(log_degeneracy-beta*(energy-mu*charge))
        weights = np.exp(log_degeneracy-beta*(energy-mu*charge)-logz)
        shifted_logz = logsumexp(log_degeneracy-beta*(energy-(mu+tilt/beta)*charge))
        self.assertAlmostEqual(charge_log_mgf(weights, tilt), shifted_logz-logz, places=12)

    def test_coherent_records_without_exchangeability(self):
        # Thermal state with pair transfer |0011><1100|, conserving total Q.
        n, dimension = 4, 16
        occupations = np.array([[(b >> k) & 1 for k in range(n)] for b in range(dimension)])
        charge = occupations.sum(axis=1)-n/2
        h = np.diag(occupations @ np.array([0.2, -0.4, 0.1, 0.5])).astype(complex)
        h[3, 12] = 0.7j
        h[12, 3] = -0.7j
        self.assertGreater(np.linalg.norm(h @ np.diag(occupations[:, 0])-
                                         np.diag(occupations[:, 0]) @ h), 0.9)
        np.testing.assert_allclose(h @ np.diag(charge), np.diag(charge) @ h)
        energy, vectors = np.linalg.eigh(h)
        thermal = np.exp(-2*energy-logsumexp(-2*energy))
        rho = (vectors*thermal) @ vectors.conj().T
        transcript = occupations[:, 0]+2*occupations[:, 1]
        v = np.zeros((dimension*4, dimension))
        v[4*np.arange(dimension)+transcript, np.arange(dimension)] = 1
        joint = (v @ rho @ v.T).reshape(dimension, 4, dimension, 4)
        rows = []
        for r in range(4):
            diagonal = joint[:, r, :, r].diagonal().real
            probability = diagonal.sum()
            rows.append(dict(log_probability=np.log(probability), mean=float(diagonal @ charge/probability)))
        for tilt in (-1, 0.5, 1.2):
            initial_mgf = np.log(rho.diagonal().real @ np.exp(tilt*charge))
            self.assertLessEqual(posterior_log_mgf(rows, tilt), initial_mgf+1e-12)
        # Averaging records preserves the original charge law, even with coherences.
        reduced = np.trace(joint, axis1=1, axis2=3)
        np.testing.assert_allclose(reduced.diagonal(), rho.diagonal(), atol=1e-14)

    def test_free_saddle_and_charge(self):
        for mu in (-0.7, 0, 0.7):
            result = solve_complex(3, mu, count=128, coupling=0)
            self.assertAlmostEqual(result["charge"], 0.5*np.tanh(1.5*mu), places=14)
            self.assertAlmostEqual(result["logz_per_site"], np.logaddexp(1.5*mu, -1.5*mu), places=14)

    def test_neutral_reduction_and_charge_reflection(self):
        neutral = solve_complex(12, count=1024)
        np.testing.assert_allclose(neutral["g"], solve(12, count=1024)["g"], atol=1e-11)
        plus = solve_complex(12, 0.03, count=1024)
        minus = solve_complex(12, -0.03, count=1024)
        self.assertAlmostEqual(plus["charge"], -minus["charge"], places=12)
        np.testing.assert_allclose(plus["g"], minus["g"][::-1], atol=1e-11)
        self.assertAlmostEqual(plus["logz_per_site"], minus["logz_per_site"], places=11)

    def test_action_derivative_and_grid(self):
        beta, mu, delta = 12, 0.03, 1e-4
        plus = solve_complex(beta, mu+delta, count=4096)
        minus = solve_complex(beta, mu-delta, count=4096)
        middle = solve_complex(beta, mu, count=4096)
        derivative = (plus["logz_per_site"]-minus["logz_per_site"])/(2*delta*beta)
        self.assertAlmostEqual(derivative, middle["charge"], delta=1e-4)
        coarse = solve_complex(beta, mu, count=2048)
        self.assertAlmostEqual(coarse["charge"], middle["charge"], delta=2e-6)


if __name__ == "__main__":
    unittest.main()
