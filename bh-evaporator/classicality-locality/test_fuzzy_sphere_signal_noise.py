import unittest
import numpy as np
from numpy.testing import assert_allclose

from fuzzy_sphere_signal_noise import vacuum_data, estimate
from fuzzy_sphere_mixed_response import setup, variational


class SignalNoiseTests(unittest.TestCase):
    def test_native_vacuum_scaling_and_overlap_calibration(self):
        base = vacuum_data()
        for k in (2., 4., 8.):
            scaled = vacuum_data(k)
            assert_allclose(scaled['source_precision'], base['source_precision']*k**3, rtol=1e-12)
            assert_allclose(scaled['emitter_precision'], base['emitter_precision']*k**3, rtol=1e-12)
            assert_allclose(scaled['receiver_variance'], base['receiver_variance']*k, rtol=1e-12)
            assert_allclose(np.exp(-2*scaled['epsilon']**2*scaled['source_precision']), np.exp(-1), atol=1e-14)

    def test_native_classical_response_scaling(self):
        times = np.asarray([0., .2, .4, .6])
        base = variational(setup(), times=times)
        scaled = variational(setup(kappa=4.), times=times/4)
        assert_allclose(scaled['mixed'], np.asarray(base['mixed'])*16, atol=2e-10, rtol=1e-6)

    def test_estimated_snr_scaling_and_fixed_emitter_control(self):
        response = .0014531718769072225
        base = estimate(vacuum_data(), response, .6)
        for k in (4., 8.):
            scaled = estimate(vacuum_data(k), response, .6)
            assert_allclose(scaled['incremental_mean_snr'], base['incremental_mean_snr']/k**1.5, rtol=1e-12)
            fixed = estimate(vacuum_data(k), response, .6, emitter_parameter=.03)
            fixed_base = estimate(vacuum_data(), response, .6, emitter_parameter=.03)
            assert_allclose(fixed['incremental_mean_snr'], fixed_base['incremental_mean_snr'], rtol=1e-12)
        self.assertGreater(base['gaussian_error_estimate'], .499)


if __name__ == '__main__':
    unittest.main()
