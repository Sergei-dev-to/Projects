"""Controls for joint versus regional recovery criteria."""

import unittest

import numpy as np
from scipy.linalg import expm

from central_record_recovery import I, X, Y, Z
from record_geometry_gate import partial_trace
from record_graph_null import entropy
from regional_recovery_gate import diagnostics, mixing_unitary, resource_encoding


class RegionalRecoveryTests(unittest.TestCase):
    def test_unitary_and_independent_exponential(self):
        for angle in (0., .1, .7):
            u = mixing_unitary(angle)
            np.testing.assert_allclose(u.conj().T @ u, np.eye(4), atol=1e-14)
            np.testing.assert_allclose(u, expm(1j*angle*np.kron(X, X)), atol=1e-14)

    def test_global_score_misses_regional_error(self):
        for angle in (.01, .1, .3, np.pi/4):
            d = diagnostics(angle)
            binary = entropy(np.diag([np.cos(angle)**2, np.sin(angle)**2]))
            self.assertAlmostEqual(d['joint_coherent_information'], 2., places=12)
            self.assertAlmostEqual(d['regional_coherent_information'], 1-binary, places=12)
            self.assertAlmostEqual(d['entanglement_fidelity'], np.cos(angle)**2, places=12)
            self.assertAlmostEqual(d['output_regional_entropy'], binary, places=12)

    def test_inverse_signalling_witness_and_bound(self):
        for angle in (.02, .1, .4):
            d = diagnostics(angle)
            self.assertAlmostEqual(d['inverse_signalling_distance'], abs(np.sin(2*angle)))
            self.assertAlmostEqual(d['local_decoder_half_diamond_lower_bound'],
                                   abs(np.sin(2*angle))/2)

    def test_code_space_unchanged_but_logical_regions_rotate(self):
        reference = resource_encoding(0.)
        for angle in (.1, .3):
            v = resource_encoding(angle)
            np.testing.assert_allclose(v @ v.conj().T,
                                       reference @ reference.conj().T, atol=1e-14)
            u = mixing_unitary(angle)
            physical_z = u @ np.kron(Z, I) @ u.conj().T
            expected = (np.cos(2*angle)*np.kron(Z, I)
                        + np.sin(2*angle)*np.kron(Y, X))
            np.testing.assert_allclose(physical_z, expected, atol=1e-14)

    def test_entangled_resource_does_not_make_entropy_a_geometry_test(self):
        rng = np.random.default_rng(82)
        for angle in (0., .1, .4):
            v = resource_encoding(angle)
            np.testing.assert_allclose(v.conj().T @ v, np.eye(4), atol=1e-14)
            for _ in range(4):
                m = rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4))
                rho = m @ m.conj().T
                rho /= np.trace(rho)
                encoded = v @ rho @ v.conj().T
                boundary = partial_trace(encoded, (2, 2, 2, 2), (0, 2))
                matter = partial_trace(encoded, (2, 2, 2, 2), (0,))
                self.assertAlmostEqual(entropy(boundary)-entropy(matter), 1., places=12)

    def test_validation(self):
        with self.assertRaises(ValueError):
            mixing_unitary(np.nan)


if __name__ == '__main__':
    unittest.main()
