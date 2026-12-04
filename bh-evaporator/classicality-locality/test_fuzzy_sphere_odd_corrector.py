import unittest
import numpy as np
from numpy.testing import assert_allclose
from fuzzy_sphere_odd_corrector import (full_cubic, cubic_vacuum_action, amplitudes_at,
    radial_tadpole_amplitude, radial_recentering)
from fuzzy_sphere_initial_residual import cubic_gaussian_variance
from fuzzy_sphere_physical_modes import potential


class OddCorrectorTests(unittest.TestCase):
    def test_full_physical_tensor_and_wick_norm(self):
        for n in (2, 3):
            data = full_cubic(n)
            t, omega = data['tensor'], data['omega']
            self.assertEqual(len(omega), 2*(n*n-1))
            assert_allclose(t, t.transpose(1, 0, 2), atol=1e-12)
            assert_allclose(t, t.transpose(0, 2, 1), atol=1e-12)
            action = cubic_vacuum_action(t, omega)
            assert_allclose(action['amplitudes'][:len(omega)],
                            data['radial_mode']*radial_tadpole_amplitude(n), atol=2e-12)
            variance = cubic_gaussian_variance(t, np.diag(1/(2*omega)))
            self.assertAlmostEqual(np.linalg.norm(action['amplitudes'])**2, variance, places=11)
            vector = np.random.default_rng(814).normal(size=len(omega))
            vector /= np.linalg.norm(vector)
            direction = np.einsum('p,pijk->ijk', vector, data['basis'])
            step = .05
            odd = (potential(data['background']+step*direction, 1.)-
                   potential(data['background']-step*direction, 1.))/(2*step**3)
            self.assertAlmostEqual(odd, np.einsum('ijk,i,j,k->', t, vector, vector, vector)/6, places=9)

    def test_one_mode_against_oscillator_operator(self):
        omega = np.asarray([1.7])
        tensor = np.asarray([[[2.3]]])
        a = np.diag(np.sqrt(np.arange(1, 6)), 1)
        q = (a+a.T)/np.sqrt(2*omega[0])
        exact = tensor[0, 0, 0]*q @ q @ q @ np.eye(6)[0]/6
        action = cubic_vacuum_action(tensor, omega)
        assert_allclose(action['amplitudes'], exact[[1, 3]], atol=1e-14)

    def test_two_mode_multiplicities_against_full_operator(self):
        from itertools import permutations, product
        raw = np.random.default_rng(130).normal(size=(2, 2, 2))
        tensor = sum(raw.transpose(p) for p in permutations(range(3)))/6
        omega = np.asarray([.8, 1.3])
        a = np.diag(np.sqrt(np.arange(1, 5)), 1)
        positions = [np.kron((a+a.T)/np.sqrt(2*omega[0]), np.eye(5)),
                     np.kron(np.eye(5), (a+a.T)/np.sqrt(2*omega[1]))]
        operator = sum(tensor[i, j, k]*positions[i] @ positions[j] @ positions[k]/6
                       for i, j, k in product(range(2), repeat=3))
        exact = operator @ np.eye(25)[0]
        action = cubic_vacuum_action(tensor, omega)
        reconstructed = np.zeros(25)
        for indices, amplitude in zip(action['indices'], action['amplitudes']):
            occupation = np.bincount(indices, minlength=2)
            reconstructed[5*occupation[0]+occupation[1]] = amplitude
        assert_allclose(reconstructed, exact, atol=1e-14)

    def test_forced_schrodinger_equation_and_short_time_limit(self):
        data = full_cubic(2)
        action = cubic_vacuum_action(data['tensor'], data['omega'])
        time, step = .6, 1e-6
        derivative = (amplitudes_at(action, time+step)-amplitudes_at(action, time-step))/(2*step)
        assert_allclose(1j*derivative, action['frequencies']*amplitudes_at(action, time)+action['amplitudes'], atol=1e-9)
        assert_allclose(amplitudes_at(action, 1e-7)/1e-7, -1j*action['amplitudes'], atol=1e-6)
        self.assertLessEqual(np.linalg.norm(amplitudes_at(action, time)), time*np.linalg.norm(action['amplitudes']))

    def test_radial_recentering_matches_the_single_quantum_component(self):
        omega, h, time = np.sqrt(2), .001, .6
        amplitude = radial_tadpole_amplitude(3)*np.expm1(-1j*omega*time)/omega
        center = radial_recentering(3, time, h)
        self.assertAlmostEqual(center['position'], h*np.sqrt(2/omega)*amplitude.real)
        self.assertAlmostEqual(center['momentum'], h*np.sqrt(2*omega)*amplitude.imag)
        self.assertEqual(radial_recentering(3, 0., h)['position'], 0.)
        step = 1e-5
        derivative = (radial_recentering(3, time+step, h)['momentum']-
                      radial_recentering(3, time-step, h)['momentum'])/(2*step)
        self.assertAlmostEqual(derivative, -omega**2*center['position']-
                               h*np.sqrt(2*omega)*radial_tadpole_amplitude(3), places=10)


if __name__ == '__main__':
    unittest.main()
