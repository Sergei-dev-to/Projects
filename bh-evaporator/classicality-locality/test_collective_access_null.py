import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from collective_access_null import (
    diagonal_input_bound, pure_collective_distance, quarter_receiver_comparison, ring_evolve,
)


class CollectiveAccessNullTests(unittest.TestCase):
    def test_fft_against_independent_dense_hamiltonian(self):
        n = 9
        shift = np.roll(np.eye(n), 1, axis=0)
        h = -.7*(shift+shift.T)-1.3*np.ones((n, n))/n
        rng = np.random.default_rng(706)
        state = rng.normal(size=n)+1j*rng.normal(size=n)
        state /= np.linalg.norm(state)
        assert_allclose(ring_evolve(state, .7, 1.3, .83), expm(-.83j*h)@state, atol=2e-15)

    def test_exact_pure_distance_and_diagonal_mixed_bound(self):
        rng = np.random.default_rng(708)
        for n in (5, 12):
            u = np.ones(n)/np.sqrt(n)
            projector = np.outer(u, u)
            for phase in (.3, np.pi, 7.8):
                unitary = np.eye(n)+(np.exp(1j*phase)-1)*projector
                state = rng.normal(size=n)+1j*rng.normal(size=n)
                state /= np.linalg.norm(state)
                evolved = unitary@state
                difference = np.outer(evolved, evolved.conj())-np.outer(state, state.conj())
                distance = np.abs(np.linalg.eigvalsh(difference)).sum()/2
                p = abs(u@state)**2
                assert_allclose(distance, pure_collective_distance(p, phase), atol=1e-14)
                weights = rng.random(n)
                weights /= weights.sum()
                rho = np.diag(weights)
                distance = np.abs(np.linalg.eigvalsh(unitary@rho@unitary.conj().T-rho)).sum()/2
                self.assertLessEqual(distance, diagonal_input_bound(n, phase)+1e-14)

    def test_extended_input_and_same_support_incoherent_control(self):
        for n in (64, 256, 1024):
            result = quarter_receiver_comparison(n)
            assert_allclose(result["coherent_full_receiver"], .25, atol=1e-12)
            self.assertLess(result["coherent_local_receiver"], 1e-20)
            self.assertLess(result["coherent_dark_receiver"], 1e-20)
            assert_allclose(result["mixed_full_receiver"], 1/n, atol=1e-12)
            self.assertLess(result["mixed_local_receiver"], 1e-20)

    def test_a_record_copy_is_not_needed_for_the_same_reduced_state(self):
        n = 5
        initial = np.ones(n)/np.sqrt(n)
        # Two explicit registers hold identical labels. This is the output
        # of controlled modular addition on initially blank registers.
        joint = np.zeros((n, n, n), dtype=complex)
        for i in range(n):
            joint[i, i, i] = initial[i]
        copy = np.zeros((n**3, n**3))
        for i in range(n):
            for a in range(n):
                for b in range(n):
                    copy[i*n*n+((a+i) % n)*n+(b+i) % n, i*n*n+a*n+b] = 1
        blank_input = np.zeros((n, n, n))
        blank_input[:, 0, 0] = initial
        assert_allclose(copy.T@copy, np.eye(n**3), atol=0)
        assert_allclose(copy@blank_input.ravel(), joint.ravel(), atol=0)
        flat = joint.reshape(n, -1)
        reduced = flat@flat.conj().T
        assert_allclose(reduced, np.eye(n)/n, atol=1e-15)
        # Either register alone reads the label without error.
        joint_probabilities = abs(joint)**2
        self.assertEqual(np.count_nonzero(joint_probabilities), n)
        # Ignoring the records gives exactly the independently prepared mixture.
        point_columns = np.column_stack([ring_evolve(np.eye(n)[:, i], 1., 2., .7)
                                        for i in range(n)])
        assert_allclose(point_columns@reduced@point_columns.conj().T,
                        point_columns@(np.eye(n)/n)@point_columns.conj().T, atol=1e-15)
        # Fourier outcomes on BOTH records, followed by a phase correction,
        # recover the coherent system state. No nonunitary fundamental law.
        for a in range(n):
            for b in range(n):
                fourier_a = np.exp(-2j*np.pi*a*np.arange(n)/n)/np.sqrt(n)
                fourier_b = np.exp(-2j*np.pi*b*np.arange(n)/n)/np.sqrt(n)
                conditional = np.einsum("ijk,j,k->i", joint, fourier_a, fourier_b)
                probability = np.vdot(conditional, conditional).real
                corrected = conditional*np.exp(2j*np.pi*(a+b)*np.arange(n)/n)/np.sqrt(probability)
                assert_allclose(corrected, initial, atol=1e-14)


if __name__ == "__main__":
    unittest.main()
