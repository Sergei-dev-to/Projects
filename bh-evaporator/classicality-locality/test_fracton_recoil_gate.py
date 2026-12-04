import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from fracton_recoil_gate import (
    analytic_coefficients, initial_states, model, short_time_variance,
)


class FractonRecoilGateTests(unittest.TestCase):
    def test_open_chain_conserves_real_dipole(self):
        h, dipole, _ = model(3)
        assert_allclose((h-h.T).toarray(), 0)
        assert_allclose((h @ dipole-dipole @ h).toarray(), 0)

    def test_same_full_diagonal_and_no_external_dipole_reference(self):
        rho, diagonal = initial_states(3)
        _, dipole, _ = model(3)
        assert_allclose(np.diag(rho), np.diag(diagonal))
        assert_allclose(np.trace(rho), 1)
        self.assertGreaterEqual(np.linalg.eigvalsh(rho).min(), -1e-14)
        assert_allclose(dipole @ rho-rho @ dipole, 0)
        self.assertGreater(np.linalg.norm(rho-diagonal), .1)

    def test_density_does_not_fix_short_time_motion(self):
        for count, sites in ((1, 3), (2, 3), (3, 3), (2, 5)):
            h, _, x = model(count, sites)
            rho, diagonal = initial_states(count, sites)
            measured = [short_time_variance(s, h, x) for s in (rho, diagonal)]
            assert_allclose(measured, analytic_coefficients(count, sites),
                            atol=2e-13)
        enhanced, incoherent = analytic_coefficients(64)
        assert_allclose(enhanced/incoherent, 43)

    def test_independent_unitary_evolution_checks_variance(self):
        h, _, x = model(2)
        time = 1e-4
        u = expm(-1j*time*h.toarray())
        x2 = (x @ x).toarray()
        for rho, expected in zip(initial_states(2), analytic_coefficients(2)):
            evolved = u @ rho @ u.conj().T
            assert_allclose(np.trace(evolved @ x2).real/time**2,
                            expected, rtol=1e-7)
            assert_allclose(np.trace(evolved @ x.toarray()), 0, atol=1e-13)


if __name__ == "__main__":
    unittest.main()
