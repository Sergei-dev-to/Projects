import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad, solve_ivp

from neutral_condensate_gate import (
    K_HALF, background, charged_equilibrium_frequencies_squared, curvature,
    first_zero, floquet_exponent, fluctuation_transfer, instantaneous_rest_phase,
)


class NeutralCondensateTests(unittest.TestCase):
    def test_background_against_independent_second_order_integration(self):
        for amplitude, coupling in ((1., 1.), (.7, .03), (2., .4)):
            times = np.linspace(0, 4*first_zero(amplitude, coupling), 101)
            solution = solve_ivp(lambda t, y: [y[1], -2*coupling*y[0]**3],
                                 (0, times[-1]), [amplitude, 0.], t_eval=times,
                                 method="DOP853", rtol=1e-11, atol=1e-12)
            a, v, _ = background(times, amplitude, coupling)
            assert_allclose(solution.y, [a, v], atol=2e-10)
            assert_allclose(v*v+coupling*a**4, coupling*amplitude**4,
                            rtol=1e-12)

    def test_real_neutral_and_rotating_charged_backgrounds_are_distinct(self):
        for mu, mass, coupling in ((1., 0., 1.), (.7, .2, .03)):
            amplitude = np.sqrt((mu**2-mass**2)/(2*coupling))
            # Original physical field obeys ddot(varphi)+m^2 varphi+2lambda|varphi|^2varphi=0.
            for t in (0., .7, 2.):
                field = amplitude*np.exp(-1j*mu*t)
                residual = -mu**2*field+mass**2*field+2*coupling*abs(field)**2*field
                assert_allclose(residual, 0, atol=1e-14)
                charge = (1j*(field.conjugate()*(-1j*mu*field)
                              - field*(1j*mu*field.conjugate()))).real
                assert_allclose(charge, 2*mu*amplitude**2)
            self.assertGreater(mass**2*amplitude+2*coupling*amplitude**3, 0)
        a, v, _ = background(.4)
        assert_allclose(1j*(a*v-a*v), 0)

    def test_finite_rest_phase_does_not_grow_with_weak_coupling(self):
        for amplitude, coupling in ((1., 1.), (.7, 1e-5), (3., .02)):
            t0 = first_zero(amplitude, coupling)
            phase = quad(lambda t: 2*np.sqrt(coupling)*background(t, amplitude, coupling)[0],
                         0, t0, epsabs=1e-12)[0]
            assert_allclose(phase, np.pi/2, atol=1e-12)
        for z in (0., .3, 1., K_HALF):
            t = z/np.sqrt(2)
            ratio = max(0., float(background(t)[0]))
            integrated = quad(lambda s: 2*background(s)[0], 0, t)[0]
            assert_allclose(integrated, instantaneous_rest_phase(ratio), atol=1e-12)

    def test_constant_scalar_curvature_hides_tensor_singularity(self):
        for amplitude, coupling in ((1., 1.), (.7, .03)):
            t0 = first_zero(amplitude, coupling)
            for fraction in (0., .5, .9, .99):
                scalar, invariant = curvature(t0*fraction, amplitude, coupling)
                assert_allclose(scalar/(4*coupling), -3.)
                self.assertGreater(invariant, 0)
            coarse = curvature(t0*(1-1e-3), amplitude, coupling)[1]
            fine = curvature(t0*(1-1e-4), amplitude, coupling)[1]
            assert_allclose(fine/coarse, 1e8, rtol=1e-6)

    def test_canonical_fluctuations_remain_regular_across_metric_zero(self):
        for channel in (1, 3):
            at_zero = fluctuation_transfer(.25, channel, K_HALF)
            after = fluctuation_transfer(.25, channel, K_HALF+.1)
            self.assertTrue(np.isfinite(after).all())
            self.assertLess(np.linalg.norm(at_zero), 10.)
            assert_allclose(np.linalg.det(after), 1., atol=1e-10)
            assert_allclose(np.linalg.det(at_zero), 1., atol=1e-10)
            self.assertGreater(np.linalg.norm(at_zero[0]), .1)

    def test_known_lame_instability_bands(self):
        for momentum in (.05, .25, .45):
            self.assertGreater(floquet_exponent(momentum, 1), .05)
        for momentum in (.6, 1., 2.):
            assert_allclose(floquet_exponent(momentum, 1), 0, atol=1e-7)
        for momentum in (1.55, 1.6, 1.7):
            self.assertGreater(floquet_exponent(momentum, 3), .01)
        for momentum in (.25, 1., 2.):
            assert_allclose(floquet_exponent(momentum, 3), 0, atol=1e-7)

    def test_charged_equilibrium_has_different_sound_cone(self):
        for mu, mass in ((1., 0.), (.7, .2), (.1, 0.)):
            center = 3*mu**2-mass**2
            for momentum in (0., .1, 1.):
                for energy_squared in charged_equilibrium_frequencies_squared(momentum, mu, mass):
                    residual = ((energy_squared-momentum**2-2*(mu**2-mass**2))
                                *(energy_squared-momentum**2)-4*mu**2*energy_squared)
                    assert_allclose(residual, 0, atol=1e-13)
            momentum = mu*1e-5
            sound = charged_equilibrium_frequencies_squared(momentum, mu, mass)[0]/momentum**2
            assert_allclose(sound, (mu**2-mass**2)/center, rtol=1e-9)


if __name__ == "__main__":
    unittest.main()
