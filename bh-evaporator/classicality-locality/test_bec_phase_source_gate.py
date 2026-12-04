import unittest

import numpy as np
from numpy.testing import assert_allclose

from bec_phase_source_gate import Condensate, bogoliubov, source_contrast


class BECPhaseSourceTests(unittest.TestCase):
    def test_physical_nambu_adjoint_and_global_phase_similarity(self):
        model = Condensate()
        z = np.diag([1]*3+[-1]*3)
        for phase in (0., .31, 1.7):
            q = np.diag(np.exp(1j*phase*np.array([1]*3+[-1]*3)))
            k = model.dynamical_matrix(.7, phase)
            assert_allclose(k.conj().T@z, z@k, atol=1e-14)
            assert_allclose(k, q@model.dynamical_matrix(.7)@q.conj().T,
                            atol=1e-14)

    def test_monometric_spectrum_has_massive_matter(self):
        model = Condensate()
        for p in (.1, .7, 2.):
            a = p*p/2+1.4
            energies = [np.sqrt(a*a-1.4**2)]+[np.sqrt(a*a-.8**2)]*2
            expected = np.sort(energies+[-x for x in energies])
            actual = np.linalg.eigvals(model.dynamical_matrix(p))
            assert_allclose(actual.imag, 0, atol=1e-14)
            assert_allclose(np.sort(actual.real), expected, atol=1e-13)

    def test_bogoliubov_normalization_and_eigenvector(self):
        for a, b in ((1.4, .8), (2., -.3), (1., 0.)):
            energy, u, v = bogoliubov(a, b)
            assert_allclose(u*u-v*v, 1.)
            assert_allclose(2*u*v, -b/energy, atol=1e-15)
            assert_allclose(np.array([[a, b], [-b, -a]])@[u, v],
                            energy*np.array([u, v]), atol=1e-14)

    def test_direct_cubic_occupation_contrast(self):
        for model in (Condensate(), Condensate(4, 1.3, .9, .15, .25)):
            for number in (1, 2, 3):
                state = np.eye(9, dtype=complex)[:, number]
                for phase in (0., .4):
                    direct, covariance = source_contrast(model, state, .7, phase)
                    assert_allclose(direct, covariance, atol=2e-14)
                    assert_allclose((np.exp(-1j*phase)*direct).imag, 0,
                                    atol=2e-14)

    def test_common_density_source_formula_not_zero(self):
        model = Condensate()
        energy, u, v = bogoliubov(*model.massive_block(0))
        direct, _ = source_contrast(model, np.eye(8)[:, 1])
        expected = ((2*model.kappa+(model.colors-2)*model.sigma)*(u*u+v*v)
                    +(model.kappa-model.sigma)*2*u*v)/model.colors
        assert_allclose(direct.mean(), expected, atol=1e-14)
        assert_allclose(expected, 2.44/(3*np.sqrt(1.32)))
        self.assertGreater(expected, .7)
        self.assertGreater(energy, 1.)

    def test_stationary_real_standing_mode_inhomogeneous_source(self):
        model = Condensate()
        state = np.eye(8)[:, 1]
        base, _ = source_contrast(model, state, momentum=.7)
        for x in np.linspace(0, 2*np.pi/.7, 17):
            f = np.cos(.7*x)
            direct, covariance = source_contrast(model, state, .7, profile=f)
            assert_allclose(direct, base*f*f, atol=1e-14)
            assert_allclose(direct, covariance, atol=1e-14)
            assert_allclose(direct.imag, 0, atol=1e-14)

    def test_pair_coherence_sources_phase_but_oscillates(self):
        model = Condensate()
        energy, _, _ = bogoliubov(*model.massive_block(0))
        source = []
        for t in np.linspace(0, np.pi/energy, 32, endpoint=False):
            state = np.zeros(8, dtype=complex)
            state[0] = 1/np.sqrt(2)
            state[2] = 1j*np.exp(-2j*energy*t)/np.sqrt(2)
            direct, covariance = source_contrast(model, state)
            assert_allclose(direct, covariance, atol=1e-14)
            expected = (model.kappa-model.sigma)*np.cos(2*energy*t)/(3*np.sqrt(2))
            assert_allclose(direct.mean().imag, expected, atol=1e-14)
            source.append(direct.mean().imag)
        self.assertGreater(source[0], .18)
        assert_allclose(np.mean(source), 0, atol=1e-14)

    def test_phase_perturbation_has_no_diagonal_energy_vertex(self):
        for p in (0., .7, 2.):
            a, b = Condensate().massive_block(p)
            _, u, v = bogoliubov(a, b)
            derivative = 2j*b*np.array([[0, 1], [1, 0]])
            assert_allclose(np.array([u, -v])@derivative@[u, v], 0,
                            atol=1e-14)


if __name__ == "__main__":
    unittest.main()
