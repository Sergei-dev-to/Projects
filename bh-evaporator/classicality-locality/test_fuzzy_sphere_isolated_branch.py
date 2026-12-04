import unittest
import numpy as np

from fuzzy_sphere_force_kernel import mode_data
from fuzzy_sphere_isolated_branch import (
    bath, boundaries, branch, entropy_at_energy, fluctuation_diagnostic,
)
from fuzzy_sphere_physical_modes import thermal_force, thermal_spinodal


class FuzzySphereIsolatedBranchTests(unittest.TestCase):
    def test_bath_first_law_and_existing_force(self):
        for y in (.1, .7, 4.):
            e, s, c = bath(y)
            eps = 1e-5*y
            ep, sp, _ = bath(y+eps)
            em, sm, _ = bath(y-eps)
            self.assertAlmostEqual((ep-em)/(2*eps), c, delta=2e-9)
            self.assertAlmostEqual((sp-sm)/(2*eps), c/y, delta=2e-8)
            self.assertAlmostEqual(e, thermal_force(1.3, 1.3*y)[0], places=12)
            self.assertGreater(s, 0.)
        self.assertEqual(bath(0), (2/3, 0., 0.))

    def test_fixed_energy_entropy_curvature(self):
        for alpha, ratio in ((3., .69), (3., .8), (4., .64)):
            k = alpha*ratio
            b = branch(alpha, k)
            eps = 2e-4
            sp = entropy_at_energy(b['energy'], k+eps, alpha)
            sm = entropy_at_energy(b['energy'], k-eps, alpha)
            self.assertAlmostEqual((sp-sm)/(2*eps), 0., delta=1e-7)
            self.assertAlmostEqual((sp+sm-2*b['entropy'])/eps**2,
                                   b['entropy_radial_curvature'], delta=3e-6)

    def test_boundary_matches_canonical_and_isolated_identities(self):
        for alpha in (2.2, 3., 10.):
            b = boundaries(alpha)
            isolated, canonical = b['isolated'], b['canonical']
            self.assertAlmostEqual(isolated['kappa'], 2*alpha/3)
            self.assertAlmostEqual(isolated['energy'], 2*alpha**4/81, places=10)
            self.assertAlmostEqual(isolated['isolated_curvature'], 0., places=12)
            self.assertAlmostEqual(canonical['canonical_curvature'], 0., delta=2e-9)
            direct = thermal_spinodal(canonical['temperature'])
            self.assertAlmostEqual(direct['alpha'], alpha, delta=2e-10)
            self.assertAlmostEqual(direct['kappa'], canonical['kappa'], delta=2e-10)

    def test_negative_heat_segment_is_entropy_stable(self):
        for alpha in (2.2, 3., 10.):
            b = boundaries(alpha)
            k = (b['isolated']['kappa']+b['canonical']['kappa'])/2
            m = branch(alpha, k)
            self.assertLess(m['branch_heat'], 0.)
            self.assertLess(m['entropy_radial_curvature'], 0.)
            self.assertLess(m['canonical_curvature'], 0.)
            eps = 1e-5
            left, right = branch(alpha, k-eps), branch(alpha, k+eps)
            self.assertAlmostEqual((right['energy']-left['energy'])
                                   /(right['temperature']-left['temperature']),
                                   m['branch_heat'], delta=1e-6)

    def test_high_temperature_ratios(self):
        b = boundaries(30.)
        i, c = b['isolated'], b['canonical']
        self.assertAlmostEqual(i['temperature']/c['temperature'], 2048/2187, delta=2e-7)
        self.assertAlmostEqual(i['energy']/c['energy'], 4096/3645, delta=2e-7)
        self.assertAlmostEqual(c['kappa']/30, 3/4, delta=2e-7)

    def test_physical_mode_sum_approaches_continuum(self):
        kappa, alpha, temperature = 2.2, 3., 1.7
        e, s, _ = bath(temperature/kappa)
        errors = []
        for n in (64, 128, 256):
            rows = mode_data(n, kappa*n**(-1/3), alpha*n**(-1/3))
            omega = np.sqrt(rows[:, 3])
            z = omega/(temperature*n**(2/3))
            occ = np.exp(-z)/(-np.expm1(-z))
            energy = rows[:, 2] @ (omega*(occ+.5))/n**(8/3)
            entropy = rows[:, 2] @ (z*occ-np.log(-np.expm1(-z)))/n**2
            errors.append(np.linalg.norm([energy-kappa*e, entropy-s]))
        self.assertLess(errors[1], errors[0])
        self.assertLess(errors[2], errors[1])
        self.assertLess(errors[2], .003)

    def test_nonradial_size_small_but_radial_window_remains(self):
        alpha = 3.
        endpoint = boundaries(alpha)['isolated']
        ratios = [fluctuation_diagnostic(n, alpha, endpoint['kappa'],
                                        endpoint['temperature'])['nonradial_relative_trace']
                  for n in (16, 32, 64, 128)]
        self.assertTrue(all(a > b for a, b in zip(ratios, ratios[1:])))
        self.assertLess(ratios[-1], .001)
        a = branch(alpha, 2.05)
        b = branch(alpha, 2.025)
        d1 = fluctuation_diagnostic(64, alpha, a['kappa'], a['temperature'])
        d2 = fluctuation_diagnostic(64, alpha, b['kappa'], b['temperature'])
        self.assertGreater(d2['width_to_fold_distance'], d1['width_to_fold_distance'])
        d3 = fluctuation_diagnostic(128, alpha, a['kappa'], a['temperature'])
        self.assertAlmostEqual(d1['thermal_radial_width'], 2*d3['thermal_radial_width'])


if __name__ == '__main__':
    unittest.main()
