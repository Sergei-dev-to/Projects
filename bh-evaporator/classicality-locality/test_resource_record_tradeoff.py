"""Independent checks of a known measurement/resource tradeoff."""

import unittest

import numpy as np
from scipy.linalg import expm

from central_record_recovery import X, Y, Z
from record_geometry_gate import partial_trace, pure_reduced
from record_graph_null import entropy
from resource_record_tradeoff import encoding, instrument, diagnostics, corrected_fidelity


class ResourceRecordTests(unittest.TestCase):
    def test_exponential_and_changed_code_projector(self):
        bell = np.array([1, 0, 0, 1])/np.sqrt(2)
        v0 = np.kron(np.eye(2), bell[:, None])
        for theta in (0., .1, .3, np.pi/4):
            v = encoding(theta)
            expected = expm(1j*theta*np.kron(Z, np.kron(X, Y))) @ v0
            np.testing.assert_allclose(v, expected, atol=1e-14)
            np.testing.assert_allclose(v.conj().T @ v, np.eye(2), atol=1e-14)
            if theta:
                self.assertGreater(np.linalg.norm(v @ v.conj().T-v0 @ v0.conj().T), .1)

    def test_instrument_for_arbitrary_inputs(self):
        rng = np.random.default_rng(504)
        for theta in (.03, .2, np.pi/4):
            v = encoding(theta)
            for _ in range(5):
                m = rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2))
                rho = m @ m.conj().T
                rho /= np.trace(rho)
                expected = sum(np.kron(k @ rho @ k.conj().T, np.diag([1-i, i]))
                               for i, k in enumerate(instrument(theta)))
                np.testing.assert_allclose(partial_trace(v @ rho @ v.conj().T,
                                                        (2, 2, 2), (0, 1)),
                                           expected, atol=1e-14)

    def test_records_have_correlated_errors(self):
        for theta in (0., .1, .3, np.pi/4):
            v = encoding(theta)
            for label in (0, 1):
                cd = pure_reduced(v[:, label], (2, 2, 2), (1, 2))
                outcomes = np.diag(cd).real.reshape(2, 2)
                self.assertAlmostEqual(outcomes[0, 1]+outcomes[1, 0], 0.)
                np.testing.assert_allclose(partial_trace(cd, (2, 2), (0,)),
                                           partial_trace(cd, (2, 2), (1,)))
                self.assertAlmostEqual(outcomes[1-label, 1-label],
                                       (1-np.sin(2*theta))/2)

    def test_entanglement_and_information_identities(self):
        for theta in (0., .1, .3, np.pi/4):
            d = diagnostics(theta)
            p = (1+np.sin(2*theta))/2
            h = entropy(np.diag([p, 1-p]))
            self.assertAlmostEqual(d['record_distance']**2+np.cos(2*theta)**2, 1.)
            self.assertAlmostEqual(d['conditional_resource_entanglement'], h)
            self.assertAlmostEqual(d['record_information']+h, 1.)
            plus = encoding(theta) @ (np.ones(2)/np.sqrt(2))
            cd = pure_reduced(plus, (2, 2, 2), (1, 2))
            expected = np.zeros((4, 4))
            expected[0, 0] = expected[3, 3] = .5
            expected[0, 3] = expected[3, 0] = np.cos(2*theta)/2
            np.testing.assert_allclose(cd, expected, atol=1e-14)

    def test_recovery_bound_and_distinct_coherent_information(self):
        rng = np.random.default_rng(29)
        for theta in (0., .1, .3, np.pi/4):
            d = diagnostics(theta)
            bound = np.cos(theta)**2
            self.assertAlmostEqual(d['optimal_entanglement_fidelity'], bound)
            self.assertAlmostEqual(d['whole_A_coherent_information'],
                                   d['conditional_resource_entanglement'])
            self.assertAlmostEqual(d['discard_C_coherent_information'],
                                   1-entropy(np.diag([np.cos(theta)**2, np.sin(theta)**2])))
            for _ in range(10):
                corrections = []
                for _ in range(2):
                    m = rng.normal(size=(8, 2))+1j*rng.normal(size=(8, 2))
                    q, _ = np.linalg.qr(m)
                    corrections.append(list(q.reshape(4, 2, 2)))
                self.assertLessEqual(corrected_fidelity(theta, corrections), bound+1e-12)

    def test_validation(self):
        for theta in (-.1, 1., np.nan):
            with self.assertRaises(ValueError):
                encoding(theta)
        with self.assertRaises(ValueError):
            corrected_fidelity(.1, ([2*np.eye(2)], [np.eye(2)]))

    def test_nonseparating_record_union_does_not_track_source_information(self):
        mismatch = np.kron(np.eye(2), np.diag([0., 1., 1., 0.]))
        self.assertAlmostEqual(np.linalg.norm(mismatch, 2), 1.)
        for theta in (0., .1, .3, np.pi/4):
            np.testing.assert_allclose(mismatch @ encoding(theta), 0., atol=1e-14)
        self.assertAlmostEqual(diagnostics(0.)['record_information'], 0.)
        self.assertAlmostEqual(diagnostics(np.pi/4)['record_information'], 1.)

    def test_overlapping_region_phase_access_is_ordinary_complementarity(self):
        for theta in (0., .1, .3, np.pi/4):
            v = encoding(theta)
            plus = v @ (np.array([1, 1])/np.sqrt(2))
            minus = v @ (np.array([1, -1])/np.sqrt(2))
            difference = np.outer(plus, plus.conj())-np.outer(minus, minus.conj())
            self.assertAlmostEqual(np.linalg.norm(difference, 'nuc')/2, 1.)
            for region in ((0, 1), (0, 2)):
                regional = partial_trace(difference, (2, 2, 2), region)
                distance = np.linalg.norm(regional, 'nuc')/2
                self.assertAlmostEqual(distance, np.cos(2*theta))
                self.assertAlmostEqual(distance**2+
                                       diagnostics(theta)['record_distance']**2, 1.)


if __name__ == '__main__':
    unittest.main()
