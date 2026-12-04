"""Reproduction controls for energy-sector versus microstate dephasing."""

import unittest

import numpy as np
from scipy.linalg import expm


def tfd(probabilities):
    return np.diag(np.sqrt(probabilities)).ravel()


def density(vector):
    return np.outer(vector, vector.conj())


def distance(left, right):
    return np.abs(np.linalg.eigvalsh(left-right)).sum()/2


def dephase_copy(rho, labels):
    dimension = len(labels)
    expanded = np.repeat(labels, dimension)
    return rho*(expanded[:, None] == expanded[None, :])


def condition_ground(rho, degeneracy):
    dimension = degeneracy+1
    indices = [i*dimension+j for i in range(degeneracy)
               for j in range(degeneracy)]
    block = rho[np.ix_(indices, indices)]
    return block/np.trace(block)


class DegenerateThermofieldAccessTests(unittest.TestCase):
    def test_true_spin_gibbs_ground_block_is_mixed(self):
        pauli = [np.array([[0, 1], [1, 0]], dtype=complex),
                 np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])]
        angular = [(np.kron(s, np.eye(2))+np.kron(np.eye(2), s))/2
                   for s in pauli]
        casimir = sum(j@j for j in angular)
        ground = casimir/2
        np.testing.assert_allclose(ground@ground, ground, atol=1e-14)
        for scale in (1., 3.):
            shifted_hamiltonian = scale**2*(2*np.eye(4)-casimir)
            gibbs = expm(-shifted_hamiltonian)
            gibbs /= np.trace(gibbs)
            projected = ground@gibbs@ground
            projected /= np.trace(projected)
            np.testing.assert_allclose(projected, ground/3, atol=1e-14)
            representative = np.array([1., 0., 0., 0.])
            self.assertAlmostEqual(distance(projected, density(representative)), 2/3)

    def test_ground_projection_does_not_hide_microstate_dephasing(self):
        for degeneracy in (2, 3, 5):
            for gap in (1., 10., 100.):
                p = np.r_[np.ones(degeneracy), np.exp(-gap)]
                p /= p.sum()
                pure = density(tfd(p))
                fine = dephase_copy(pure, np.arange(degeneracy+1))
                left = condition_ground(pure, degeneracy)
                right = condition_ground(fine, degeneracy)
                self.assertAlmostEqual(distance(left, right), 1-1/degeneracy)
                projector = left
                self.assertAlmostEqual(np.trace(projector@right).real, 1/degeneracy)

    def test_low_energy_local_fourier_readouts_distinguish_fine_dephasing(self):
        for degeneracy in (2, 3, 5):
            pure = density(tfd(np.ones(degeneracy)/degeneracy))
            fine = dephase_copy(pure, np.arange(degeneracy))
            indices = np.arange(degeneracy)
            fourier = np.exp(2j*np.pi*np.outer(indices, indices)/degeneracy)/np.sqrt(degeneracy)
            compare = sum(density(np.kron(fourier[:, j], fourier[:, j].conj()))
                          for j in range(degeneracy))
            self.assertAlmostEqual(np.trace(compare@pure).real, 1.)
            self.assertAlmostEqual(np.trace(compare@fine).real, 1/degeneracy)
            self.assertAlmostEqual(np.trace(compare@(pure-fine)).real, distance(pure, fine))

    def test_energy_dephasing_preserves_ground_entanglement(self):
        degeneracy = 3
        p = np.array([1., 1., 1., .2])/3.2
        pure = density(tfd(p))
        coarse = dephase_copy(pure, [0, 0, 0, 1])
        projected = condition_ground(coarse, degeneracy)
        np.testing.assert_allclose(projected, condition_ground(pure, degeneracy))
        transpose = projected.reshape(3, 3, 3, 3).transpose(0, 3, 2, 1).reshape(9, 9)
        self.assertAlmostEqual(np.abs(np.linalg.eigvalsh(transpose)).sum(), 3.)
        fine = condition_ground(dephase_copy(pure, np.arange(4)), degeneracy)
        transpose = fine.reshape(3, 3, 3, 3).transpose(0, 3, 2, 1).reshape(9, 9)
        self.assertAlmostEqual(np.abs(np.linalg.eigvalsh(transpose)).sum(), 1.)

    def test_coarse_record_copy_count_does_not_change_system_channel(self):
        p = np.array([1., 1., 1., 3.])/6
        labels = np.array([0, 0, 0, 1])
        expected = dephase_copy(density(tfd(p)), labels)
        for copies in (1, 2, 4):
            memory_dimension = 2**copies
            # The isometry is the restriction of source-controlled bit flips
            # to an initially all-zero memory; no measurement is postulated.
            isometry = np.zeros((16*memory_dimension, 16))
            for i in range(16):
                memory = labels[i//4]*(memory_dimension-1)
                isometry[i*memory_dimension+memory, i] = 1
            np.testing.assert_equal(isometry.T@isometry, np.eye(16))
            joint = (isometry@tfd(p)).reshape(16, memory_dimension)
            np.testing.assert_allclose(joint@joint.conj().T, expected)
            for bit in range(copies):
                error = sum(abs(joint[i, m])**2 for i in range(16)
                            for m in range(memory_dimension)
                            if ((m >> bit) & 1) != labels[i//4])
                self.assertEqual(error, 0.)


if __name__ == "__main__":
    unittest.main()
