from itertools import combinations
import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from branching_record_gate import (
    sector_basis, occupations, gaussian_couplings, hamiltonian, injection_isometry,
    empty_response, sample_dynamics, summarize,
    reference_fragment_state, reference_information,
)


def jw_annihilator(bit, count):
    factors = [np.diag([1, -1]) if k < bit else
               np.array([[0, 1], [0, 0]]) if k == bit else np.eye(2)
               for k in reversed(range(count))]
    result = np.ones((1, 1))
    for factor in factors:
        result = np.kron(result, factor)
    return result


class BranchingRecordTests(unittest.TestCase):
    def test_basis_counts_charge_and_exhaustive_small_case(self):
        for modes, sites, size in ((3, 5, 43), (4, 4, 176), (5, 4, 1165)):
            basis = sector_basis(modes, sites)
            self.assertEqual(len(basis), size)
            assert_allclose(occupations(basis, modes, sites) @ (3**np.arange(sites-1, -1, -1)), 3**(sites-1))
        brute = [state for state in range(64) if 3*(state & 7).bit_count()+(state >> 3).bit_count() == 3]
        self.assertEqual(list(sector_basis(3, 2)), brute)

    def test_independent_jordan_wigner_hamiltonian_and_vacuum(self):
        modes, sites = 3, 2
        coupling = gaussian_couplings(modes, sites, 7)
        annihilators = [jw_annihilator(bit, 6) for bit in range(6)]
        full = sum(.23*a.T @ a for a in annihilators).astype(complex)
        for mode in range(modes):
            term = coupling[0, 0, mode]*annihilators[3].T @ annihilators[4].T @ annihilators[5].T @ annihilators[mode]
            full += term+term.conj().T
        basis = sector_basis(modes, sites)
        assert_allclose(hamiltonian(modes, sites, coupling, .23).toarray(), full[np.ix_(basis, basis)], atol=1e-14)
        assert_allclose(full[:, 0], 0)
        self.assertLess(np.linalg.norm(full-full.conj().T), 1e-13)

    def test_block_evolution_and_response_against_dense(self):
        data = sample_dynamics(4, 2, stop=1.5, samples=4)
        initial = injection_isometry(data['basis'], 4)
        expected = expm(-1.5j*data['hamiltonian'].toarray()) @ initial
        assert_allclose(data['states'][-1], expected, atol=1e-13)
        for state in data['states']:
            assert_allclose(state.conj().T @ state, np.eye(4), atol=1e-13)
        response = empty_response(expected, data['occupation'], [1])
        rng = np.random.default_rng(1)
        vector = rng.normal(size=4)+1j*rng.normal(size=4)
        vector /= np.linalg.norm(vector)
        empty = data['occupation'][:, 1] == 0
        self.assertAlmostEqual((vector.conj() @ response @ vector).real,
                               np.sum(abs((expected @ vector)[empty])**2))

    def test_dark_inputs_and_two_site_singular_channel(self):
        for modes in (3, 4, 5):
            data = sample_dynamics(modes, 2, chemical_potential=.3, stop=1.7, samples=3)
            coupling = data['couplings'][0]
            _, singular, right = np.linalg.svd(coupling, full_matrices=True)
            lambdas = np.zeros(modes)
            lambdas[:len(singular)] = singular
            transfer = lambdas**2/(lambdas**2+.3**2)*np.sin(np.sqrt(lambdas**2+.3**2)*1.7)**2
            effect = data['effects'][-1, 0]
            assert_allclose(right @ effect @ right.conj().T, np.diag(1-transfer), atol=1e-12)
            if modes == 3:
                assert_allclose(np.linalg.eigvalsh(effect)[-2:], 1, atol=1e-12)

    def test_vacuum_helstrom_formula_with_reduced_density(self):
        data = sample_dynamics(4, 2, stop=1.4, samples=2)
        full_state = np.zeros(256, dtype=complex)
        full_state[list(data['basis'])] = data['states'][-1, :, 0]
        amplitudes = full_state.reshape(16, 16)
        density = amplitudes @ amplitudes.conj().T
        vacuum = np.zeros_like(density)
        vacuum[0, 0] = 1
        assert_allclose(density[0, 1:], 0, atol=1e-13)
        error = (1-np.sum(abs(np.linalg.eigvalsh(density-vacuum)))/2)/2
        self.assertAlmostEqual(error, data['effects'][-1, 0, 0, 0].real/2)

    def test_summaries_use_fixed_input_and_operator_worst_case(self):
        data = sample_dynamics(4, 3, stop=2., samples=5)
        result = summarize(data)
        best = np.array(result['late_best_input_errors'])
        fixed = np.array(result['late_fixed_input_errors'])
        worst = np.array(result['late_worst_input_errors'])
        self.assertTrue(np.all(best <= fixed+1e-13))
        self.assertTrue(np.all(fixed <= worst+1e-13))
        self.assertTrue(np.all(worst <= .5+1e-13))
        self.assertLess(result['isometry_error'], 1e-12)
        self.assertGreaterEqual(result['late_worst_joint_failure'], result['late_fixed_joint_failure']-1e-13)

    def test_reference_channel_initial_and_complement_purity(self):
        data = sample_dynamics(4, 2, stop=1.3, samples=2)
        left0 = reference_fragment_state(data['states'][0], data['basis'], 4, 0)
        right0 = reference_fragment_state(data['states'][0], data['basis'], 4, 1)
        self.assertAlmostEqual(reference_information(left0, 4), 4.)
        self.assertAlmostEqual(reference_information(right0, 4), 0.)
        informations = []
        for site in (0, 1):
            rho = reference_fragment_state(data['states'][-1], data['basis'], 4, site)
            self.assertAlmostEqual(np.trace(rho).real, 1.)
            reference = np.trace(rho.reshape(4, 16, 4, 16), axis1=1, axis2=3)
            assert_allclose(reference, np.eye(4)/4, atol=1e-13)
            informations.append(reference_information(rho, 4))
        self.assertAlmostEqual(sum(informations), 4., places=11)


if __name__ == '__main__':
    unittest.main()
