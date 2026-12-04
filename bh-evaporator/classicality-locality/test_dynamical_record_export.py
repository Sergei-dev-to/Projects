import unittest

import numpy as np

from dynamical_record_export import fock_meter_state, meter_state, one_meter, receiver_error, source_moments


class DynamicalRecordTests(unittest.TestCase):
    def test_exact_magnus_against_direct_unitary(self):
        for records in (1, 2, 3):
            analytic = meter_state(2, 0.7, 2, 1.2, 0.8, records)
            numerical = fock_meter_state(2, 0.7, 2, 1.2, 0.8, records)
            np.testing.assert_allclose(analytic, numerical, atol=1e-12)

    def test_local_error_from_density_matrices(self):
        for records in (1, 3, 5):
            a = one_meter(meter_state(0, 0.4, 3, 2, 1.2, records))
            b = one_meter(meter_state(1, 0.4, 3, 2, 1.2, records))
            direct = 0.5 - np.sum(np.abs(np.linalg.eigvalsh(a - b))) / 4
            self.assertAlmostEqual(direct, receiver_error(1, 0.4, 3, 2, 1.2, records), places=12)

    def test_twisting_recovery_requires_collective_access(self):
        records, kappa, mass = 3, 2, 1
        duration = 6*np.pi*mass/kappa**2
        a = meter_state(0, 0.5, mass, duration, kappa, records)
        b = meter_state(np.pi/kappa, 0.5, mass, duration, kappa, records)
        np.testing.assert_allclose(one_meter(a), one_meter(b), atol=1e-13)
        self.assertGreater(np.linalg.norm(a-b), 1e-8)
        n = np.array([i.bit_count() for i in range(2**records)])
        undo = np.diag(np.exp(-1j * (np.pi/2) * n**2))
        self.assertGreater(np.linalg.norm(one_meter(undo@a@undo.conj().T)
                                         - one_meter(undo@b@undo.conj().T)), 1e-8)

    def test_source_recoil_and_width_optimum(self):
        mass, duration, kappa = 3, 2, 0.8
        width = np.sqrt(duration/(4*mass))
        baseline = receiver_error(1, width, mass, duration, kappa, 1)
        for factor in (0.5, 2):
            self.assertLess(baseline, receiver_error(1, width*factor, mass, duration, kappa, 1))
        moments = source_moments(10, width, mass, duration, kappa, 4)
        self.assertAlmostEqual(moments["mean_momentum"], -1.6)
        self.assertAlmostEqual(moments["momentum_variance"] - 1/(4*width**2), kappa**2)


if __name__ == "__main__":
    unittest.main()
