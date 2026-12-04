import unittest

import numpy as np
from numpy.testing import assert_allclose

from scale_frame_source_gate import exchange, vacuum_data


class ScaleFrameSourceTests(unittest.TestCase):
    def test_massless_physical_mode_has_positive_norm_but_zero_source(self):
        for radius, xi, zeta in ((.4, .1, 0.), (1., .7, .2), (3., 2., .8)):
            data = vacuum_data(radius=radius, xi=xi, zeta=zeta)
            v, k, h = data['fields'], data['kinetic'], data['hessian']
            self.assertGreater(np.linalg.eigvalsh(k)[0], 0)
            self.assertGreater(v@k@v, 0)
            assert_allclose(h@v, 0, atol=1e-13)
            assert_allclose(data['eigenvalues'][0], 0, atol=1e-13)
            assert_allclose(data['current']@v, 0, atol=1e-14)
            self.assertLess(data['residues'][0], 1e-26)
            self.assertGreater(data['residues'][1], 0)

    def test_exchange_matches_full_generalized_spectrum(self):
        for explicit_mass in (0., .2):
            data = vacuum_data(explicit_mass=explicit_mass)
            for p2 in np.geomspace(1e-5, 10., 17):
                spectral = np.sum(data['residues']/(p2+data['eigenvalues']))
                assert_allclose(exchange(p2, data), spectral, rtol=1e-10)

    def test_invertible_field_redefinition_preserves_exchange(self):
        data = vacuum_data()
        transform = np.array([[2., .3], [-.4, .7]])
        transformed = dict(kinetic=transform.T@data['kinetic']@transform,
                           hessian=transform.T@data['hessian']@transform,
                           current=transform.T@data['current'])
        for p2 in (.0001, .01, 1., 10.):
            assert_allclose(exchange(p2, transformed), exchange(p2, data), rtol=1e-11)

    def test_explicit_mass_restores_scale_pole_and_scale_dependence(self):
        for m0 in (.1, .2, .4):
            data = vacuum_data(explicit_mass=m0)
            v = data['fields']
            projected = -m0/np.sqrt(data['f'])
            assert_allclose(data['current']@v, projected)
            predicted = projected**2/(v@data['kinetic']@v)
            assert_allclose(data['residues'][0], predicted)
        for radius in (.3, 1., 5.):
            assert_allclose(vacuum_data(radius=radius)['mass'], vacuum_data()['mass'])
        self.assertNotAlmostEqual(vacuum_data(radius=.3, explicit_mass=.2)['mass'],
                                  vacuum_data(radius=5., explicit_mass=.2)['mass'])


if __name__ == '__main__':
    unittest.main()
