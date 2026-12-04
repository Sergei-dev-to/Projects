import unittest

import numpy as np
from scipy.linalg import expm

from record_geometry_gate import partial_trace, pure_reduced
from symmetry_reference_access import excluded_charge_estimate, phase_access


class SymmetryReferenceAccessTests(unittest.TestCase):
    def test_symmetric_mixed_state_has_large_purification_response(self):
        for n in range(1, 6):
            charges = np.array([x.bit_count() for x in range(2**n)])
            rho = np.eye(2**n)/2**n
            result = phase_access(rho, np.diag(charges))
            self.assertAlmostEqual(result["purification_zeta"], n/2)
            self.assertAlmostEqual(result["accessible_qfi"], 0)
            # A symmetric mixture can even have quadratic charge variance.
            rho = np.zeros_like(rho)
            rho[0, 0] = rho[-1, -1] = .5
            self.assertAlmostEqual(phase_access(rho, np.diag(charges))["purification_zeta"], n*n/2)

    def test_coherent_purification_and_public_charge_copy(self):
        probabilities = np.array([.2, .3, .5])
        charge = np.diag([-1, 0, 2])
        purification = np.diag(np.sqrt(probabilities)).reshape(-1)
        pure = np.outer(purification, purification)
        joint_charge = np.kron(charge, np.eye(3))
        local = phase_access(np.diag(probabilities), charge)
        coherent = phase_access(pure, joint_charge)
        self.assertAlmostEqual(coherent["accessible_qfi"], 2*local["purification_zeta"])
        copied = np.zeros((3, 3, 3))
        for x, p in enumerate(probabilities):
            copied[x, x, x] = np.sqrt(p)
        public_pair = pure_reduced(copied, copied.shape, (0, 1))
        self.assertAlmostEqual(phase_access(public_pair, joint_charge)["accessible_qfi"], 0)
        rotation = expm(-.27j*joint_charge)
        np.testing.assert_allclose(rotation @ public_pair @ rotation.conj().T, public_pair)
        self.assertGreater(np.linalg.norm(rotation @ pure @ rotation.conj().T-pure), .2)

    def test_native_charge_conserving_evolution_preserves_local_symmetry(self):
        n = 4
        charges = np.array([x.bit_count() for x in range(2**n)])
        h = np.diag(np.linspace(-.2, .4, 2**n)).astype(complex)
        for x in range(2**n):
            for y in range(x):
                if charges[x] == charges[y] and (x ^ y).bit_count() == 2:
                    h[x, y] = (.1+.03j)*(1+x+y)
                    h[y, x] = h[x, y].conjugate()
        bath = np.zeros((8, 8))
        bath[1, 1] = 1
        rho = np.kron(np.eye(2)/2, bath)
        u = expm(-.43j*h)
        evolved = u @ rho @ u.conj().T
        remaining = partial_trace(evolved, (2,)*n, (0, 1, 2))
        q = np.diag([x.bit_count() for x in range(8)])
        result = phase_access(remaining, q)
        self.assertLess(result["commutator_norm"], 1e-13)
        self.assertLess(result["accessible_qfi"], 1e-13)
        self.assertGreater(result["purification_zeta"], .1)

    def test_charge_record_estimator_bounds_phase_sensitivity(self):
        rng = np.random.default_rng(141)
        for s, e in ((2, 2), (3, 4), (5, 3), (4, 1)):
            state = rng.normal(size=(s, e)) + 1j*rng.normal(size=(s, e))
            state /= np.linalg.norm(state)
            charges = np.linspace(-2, 1, s)
            result = excluded_charge_estimate(state, charges)
            self.assertLessEqual(result["accessible_qfi"], result["qfi_upper"]+1e-12)
            self.assertLessEqual(result["qfi_upper"], 4*result["variance"]+1e-12)
            residual = (charges[:, None]-result["estimate"][None, :])*state
            self.assertAlmostEqual(np.vdot(state, residual).real, 0)
            self.assertAlmostEqual(np.vdot(residual, residual).real, result["mse"])

    def test_perfect_charge_record_zero_and_absent_record_saturates(self):
        p = np.array([.2, .3, .5])
        charges = [-1, 0, 2]
        recorded = excluded_charge_estimate(np.diag(np.sqrt(p)), charges)
        self.assertAlmostEqual(recorded["qfi_upper"], 0)
        self.assertAlmostEqual(recorded["accessible_qfi"], 0)
        unrecorded = excluded_charge_estimate(np.sqrt(p)[:, None], charges)
        self.assertAlmostEqual(unrecorded["qfi_upper"], unrecorded["accessible_qfi"])

    def test_partial_records_reduce_access_not_global_variance(self):
        for overlap in (0, .2, .6, 1):
            state = np.array([[1, 0], [overlap, np.sqrt(1-overlap**2)]])/np.sqrt(2)
            result = excluded_charge_estimate(state, [0, 1])
            self.assertAlmostEqual(result["purification_zeta"], .5)
            self.assertAlmostEqual(result["accessible_qfi"], overlap**2)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            phase_access(np.eye(2), np.eye(2))
        with self.assertRaises(ValueError):
            phase_access(np.eye(2)/2, [[0, 1], [0, 0]])
        with self.assertRaises(ValueError):
            excluded_charge_estimate(np.eye(2), [0, 1])


if __name__ == "__main__":
    unittest.main()
