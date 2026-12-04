import unittest
import numpy as np
from scipy.linalg import block_diag
from recoil_sector_audit import recoil_sector, entropy, ball_packet_overlap, uniform_ball_purity_bound


class RecoilSectorTests(unittest.TestCase):
    def test_explicit_partial_trace_matches_packet_autocorrelation(self):
        amplitudes = np.array([1., 2j, -.5])
        amplitudes /= np.linalg.norm(amplitudes)
        result = recoil_sector(7, [-3, 0, 2], amplitudes)
        np.testing.assert_allclose(result['density'], result['predicted'], atol=1e-15)
        self.assertAlmostEqual(np.linalg.norm(result['joint']), 1.)
        self.assertAlmostEqual(entropy(result['density']), entropy(result['joint'] @ result['joint'].conj().T))

    def test_total_momentum_distribution_is_preserved(self):
        result = recoil_sector(5, [-2, 1, 4])
        total = result['source_momenta'][:, None]+result['radiation_momenta'][None, :]
        probabilities = np.abs(result['joint'])**2
        for momentum in np.unique(total):
            self.assertAlmostEqual(probabilities[total == momentum].sum(), .2 if 0 <= momentum < 5 else 0.)

    def test_one_count_sector_need_not_be_pure(self):
        result = recoil_sector(2, [0, 2])
        np.testing.assert_allclose(result['density'], np.eye(2)/2, atol=1e-15)
        self.assertAlmostEqual(entropy(result['density']), np.log(2.))
        self.assertAlmostEqual(np.trace(result['density'] @ result['density']).real, .5)

    def test_binary_overlap_spectrum(self):
        result = recoil_sector(8, [0, 2])
        np.testing.assert_allclose(np.linalg.eigvalsh(result['density']), [.125, .875], atol=1e-15)

    def test_energy_and_momentum_windows_both_survive_the_trace(self):
        energies, momenta = np.arange(20, 23), np.arange(5)
        emitted_energy, emitted_momentum = [1, 2], [0, 2]
        source_basis = [(e, p) for e in range(18, 22) for p in range(-2, 5)]
        index = {label: i for i, label in enumerate(source_basis)}
        joint = np.zeros((len(source_basis), 2))
        for e in energies:
            for p in momenta:
                for q in range(2):
                    joint[index[e-emitted_energy[q], p-emitted_momentum[q]], q] += 1/np.sqrt(30.)
        reduced = joint.T @ joint
        overlap = (2/3)*(3/5)
        np.testing.assert_allclose(reduced, np.array([[1., overlap], [overlap, 1.]])/2, atol=1e-15)
        totals = {}
        for i, (e, p) in enumerate(source_basis):
            for q in range(2):
                key = (e+emitted_energy[q], p+emitted_momentum[q])
                totals[key] = totals.get(key, 0.)+joint[i, q]**2
        for (e, p), probability in totals.items():
            self.assertAlmostEqual(probability, 1/15 if e in energies and p in momenta else 0.)

    def test_number_sector_entropy_and_purity_decompose(self):
        rho = recoil_sector(2, [0, 2])['density']
        p = .3
        full = block_diag(np.array([[1-p]]), p*rho)
        count = -(1-p)*np.log(1-p)-p*np.log(p)
        self.assertAlmostEqual(entropy(full), count+p*np.log(2.))
        self.assertAlmostEqual(np.trace(full @ full).real, (1-p)**2+p*p/2)

    def test_ball_overlap_matches_elementary_dimensions(self):
        r = np.array([0., .2, 1., 1.9, 2., 3.])
        np.testing.assert_allclose(ball_packet_overlap(r, dimension=1), np.maximum(1-r/2, 0), atol=1e-14)
        expected = np.where(r <= 2, 1-3*r/4+r**3/16, 0.)
        np.testing.assert_allclose(ball_packet_overlap(r, dimension=3), expected, atol=1e-14)
        self.assertEqual(float(ball_packet_overlap(2., dimension=9)), 0.)

    def test_purity_bound_against_direct_one_dimensional_quadrature(self):
        # Midpoint Nyström discretization of uniform radiation on [-10,10].
        q = (np.arange(800)+.5)*20/800-10
        kernel = ball_packet_overlap(np.abs(q[:, None]-q[None, :]), dimension=1)
        purity = np.mean(kernel**2)
        self.assertLessEqual(purity, uniform_ball_purity_bound(10., 1., 1)['purity_upper_bound'])
        result = uniform_ball_purity_bound(10., 1., 9)
        self.assertAlmostEqual(result['purity_upper_bound'], 5.12e-7)
        self.assertAlmostEqual(result['entropy_lower_bound_nats'], 9*np.log(5.))


if __name__ == '__main__':
    unittest.main()
