import unittest

import numpy as np

from spectral_record_optimum import (expected_haar_error, limiting_haar_error,
                                     optimum_error, readouts, saturating_frame,
                                     score_spectrum)


class SpectralRecordOptimumTests(unittest.TestCase):
    def test_constructive_minimax_saturation(self):
        rng = np.random.default_rng(198)
        for records, d in ((1, 4), (1, 12), (2, 8), (2, 24), (3, 16), (4, 32)):
            p = rng.dirichlet(np.ones(d))
            frame = saturating_frame(p, records)
            rho = (frame*p)@frame.conj().T
            np.testing.assert_allclose(frame.conj().T@frame, np.eye(d), atol=2e-14)
            np.testing.assert_allclose(np.linalg.eigvalsh(rho), np.sort(p), atol=2e-14)
            result = readouts(rho, records)
            np.testing.assert_allclose(result["source_priors"], [.5, .5], atol=2e-14)
            np.testing.assert_allclose(result["helstrom_errors"], optimum_error(p, records), atol=2e-14)
            np.testing.assert_allclose(result["computational_readout_errors"],
                                       result["helstrom_errors"], atol=2e-14)

    def test_random_balanced_frames_do_not_beat_bound(self):
        rng = np.random.default_rng(84)
        hadamard = np.array([[1., 1.], [1., -1.]])/np.sqrt(2)
        for records, d in ((1, 8), (2, 16), (3, 16)):
            p = rng.dirichlet(np.ones(d))
            for _ in range(25):
                u, _ = np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))
                rho = (u*p)@u.conj().T
                source = np.trace(rho.reshape(2, d//2, 2, d//2), axis1=1, axis2=3)
                _, eigenvectors = np.linalg.eigh(source)
                balance = np.kron(hadamard@eigenvectors.conj().T, np.eye(d//2))
                rho = balance@rho@balance.conj().T
                result = readouts(rho, records)
                np.testing.assert_allclose(result["source_priors"], [.5, .5], atol=2e-14)
                self.assertGreaterEqual(max(result["helstrom_errors"])+2e-14,
                                        optimum_error(p, records))

    def test_witness_spectrum_from_independent_bit_enumeration(self):
        for records in range(1, 5):
            d = 2**(records+1)
            actual = [sum(((i >> j) & 1) == (i >> records) for j in range(records))
                      for i in range(d)]
            np.testing.assert_equal(np.sort(actual)[::-1], score_spectrum(d, records))

    def test_agreement_is_unitarily_equivalent_to_target_cooling(self):
        rng = np.random.default_rng(721)
        for records, spectator in ((1, 1), (2, 3), (3, 2)):
            d = 2**(records+1)*spectator
            indices = np.arange(d)
            strings, ancillary = np.divmod(indices, spectator)
            source = strings >> records
            reader_bits = strings & (2**records-1)
            disagreement_bits = reader_bits ^ (source*(2**records-1))
            destination = ((source << records)+disagreement_bits)*spectator+ancillary
            change = np.eye(d)[destination].T
            np.testing.assert_equal(change@change, np.eye(d))
            errors = np.array([int(bits).bit_count() for bits in disagreement_bits])
            excitations = np.array([int(bits).bit_count() for bits in reader_bits])
            np.testing.assert_equal(change@np.diag(errors)@change.T, np.diag(excitations))
            p = rng.dirichlet(np.ones(d))
            frame = saturating_frame(p, records)
            cooled = change@((frame*p)@frame.conj().T)@change.T
            populations = [sum(cooled[i, i].real for i in indices
                               if (reader_bits[i] >> bit) & 1)
                           for bit in range(records)]
            np.testing.assert_allclose(populations, optimum_error(p, records), atol=2e-14)

    def test_uniform_pure_and_rank_threshold(self):
        for records in range(1, 5):
            d = 2**(records+2)
            self.assertAlmostEqual(optimum_error(np.ones(d)/d, records), .5)
            p = np.zeros(d)
            p[:4] = .25
            self.assertAlmostEqual(optimum_error(p, records), 0)
            p[:5] = .2
            self.assertGreater(optimum_error(p, records), 0)
            p[:] = 0
            p[0] = 1
            self.assertAlmostEqual(optimum_error(p, records), 0)

    def test_known_one_and_two_receiver_limits(self):
        self.assertAlmostEqual(limiting_haar_error(1), (1-np.log(2))/2)
        self.assertAlmostEqual(limiting_haar_error(2),
                               .5+(.25*np.log(.25)+.75*np.log(.75))/2)

    def test_haar_means_against_independent_sampling(self):
        rng = np.random.default_rng(85)
        d = 256
        ordered = np.sort(rng.dirichlet(np.ones(d), size=4000), axis=1)[:, ::-1]
        for records in (1, 2, 4):
            errors = 1-ordered@score_spectrum(d, records)/records
            self.assertLess(abs(errors.mean()-expected_haar_error(d, records)),
                            6*errors.std(ddof=1)/np.sqrt(len(errors)))
            self.assertLess(expected_haar_error(d, records)-limiting_haar_error(records), .002)

    def test_unitary_orbit_fixed_readout_period_mean(self):
        rng = np.random.default_rng(32)
        p = rng.dirichlet(np.ones(8))
        frame = saturating_frame(p, 2)
        energies = 2.**np.arange(8)
        errors = []
        for t in 2*np.pi*np.arange(512)/512:
            state = frame@(np.sqrt(p)*np.exp(-1j*energies*t))
            errors.append(readouts(np.outer(state, state.conj()), 2)["computational_readout_errors"])
        np.testing.assert_allclose(np.mean(errors, axis=0), optimum_error(p, 2), atol=2e-13)

    def test_invalid_inputs(self):
        for p, records in (([.5, .5], 1), (np.ones(8)/8, 0), ([-.1, .1, .5, .5], 1)):
            with self.assertRaises(ValueError):
                optimum_error(p, records)


if __name__ == "__main__":
    unittest.main()
