import unittest
import numpy as np
from scipy.sparse.linalg import expm_multiply
from relative_locality_parity import (
    two_site_hamiltonian, initial_state, vacuum_cross_tangent,
    odd_probability, parity_rate, source_energy_cost, chirped_vacuum,
    radial_phase_changes,
    symmetric_cross_excitation,
)


class RelativeLocalityParityTests(unittest.TestCase):
    def test_native_hamiltonian_is_hermitian(self):
        h, cross = two_site_hamiltonian(3, 3)
        self.assertLess(np.linalg.norm((h - h.getH()).data), 1e-12)
        self.assertLess(np.linalg.norm((cross - cross.getH()).data), 1e-12)

    def test_exact_vacuum_tangent_and_pair_count(self):
        for flavors in [2, 3, 4]:
            h, cross = two_site_hamiltonian(flavors, 2, coupling=.7)
            state = initial_state(flavors, 2)
            predicted = vacuum_cross_tangent(flavors, 2, coupling=.7)
            np.testing.assert_allclose(cross @ state, predicted, atol=1e-14)
            for accessed in range(1, flavors + 1):
                self.assertAlmostEqual(
                    odd_probability(h @ state, flavors, 2, accessed),
                    parity_rate(flavors, coupling=.7, accessed=accessed), places=12)

    def test_source_unitary_leaves_receiver_initially_identical(self):
        for phase in [0., .3, -.3]:
            state = initial_state(2, 10, phase).reshape(100, 100)
            rho = state.T @ state.conj()
            vacuum = np.zeros((100, 100))
            vacuum[0, 0] = 1
            np.testing.assert_allclose(rho, vacuum, atol=1e-14)

    def test_chirped_tangent_cutoff_convergence(self):
        errors = []
        for cutoff in [6, 8, 10]:
            h, _ = two_site_hamiltonian(2, cutoff)
            derivative = h @ initial_state(2, cutoff, .3)
            measured = odd_probability(derivative, 2, cutoff)
            errors.append(abs(measured - parity_rate(2, .3)))
        self.assertLess(errors[2], errors[1])
        self.assertLess(errors[1], errors[0])
        self.assertLess(errors[2], 2e-6)
        _, missing = chirped_vacuum(10, .3)
        self.assertLess(missing, 2e-9)

    def test_local_terms_do_not_change_parity_tangent(self):
        for kinetic, quartic in [(0., 0.), (.7, 1.3), (2., .2)]:
            h, cross = two_site_hamiltonian(2, 8, kinetic=kinetic, quartic=quartic)
            state = initial_state(2, 8, .3)
            self.assertAlmostEqual(odd_probability(h @ state, 2, 8),
                                   odd_probability(cross @ state, 2, 8), places=12)

    def test_source_energy_cost(self):
        h, _ = two_site_hamiltonian(2, 12)
        states = [initial_state(2, 12, phase) for phase in [0., .3]]
        energies = [np.vdot(state, h @ state).real for state in states]
        self.assertAlmostEqual(energies[1] - energies[0], source_energy_cost(2, .3), places=6)

    def test_receiver_total_number_also_carries_the_signal(self):
        flavors, cutoff = 2, 10
        h, _ = two_site_hamiltonian(flavors, cutoff)
        index = np.arange(cutoff**flavors)
        occupations = index // cutoff + index % cutoff
        coefficients = []
        parity_coefficients = []
        for phase in [0., .3]:
            derivative = h @ initial_state(flavors, cutoff, phase)
            probabilities = np.abs(derivative.reshape(cutoff**flavors, cutoff**flavors))**2
            coefficients.append(np.sum(probabilities * occupations[None, :]))
            parity_coefficients.append(odd_probability(derivative, flavors, cutoff))
        self.assertAlmostEqual(coefficients[1] - coefficients[0],
                               2 * (parity_coefficients[1] - parity_coefficients[0]), places=11)

    def test_unitary_short_time_signal(self):
        h, _ = two_site_hamiltonian(2, 8)
        target = parity_rate(2, .3) - parity_rate(2)
        errors = []
        for time in [.001, .0005, .00025]:
            probabilities = []
            for phase in [0., .3]:
                state = expm_multiply(-1j * time * h, initial_state(2, 8, phase))
                self.assertAlmostEqual(np.linalg.norm(state), 1., places=12)
                probabilities.append(odd_probability(state, 2, 8))
            errors.append(abs((probabilities[1] - probabilities[0]) / time**2 - target))
        self.assertLess(errors[2], errors[1])
        self.assertLess(errors[1], errors[0])
        self.assertLess(errors[2], 5e-4)

    def test_fixed_energy_and_fixed_fragment_suppress_signal(self):
        for flavors in [8, 32, 128]:
            theta = np.sqrt(4 / flavors)
            self.assertAlmostEqual(source_energy_cost(flavors, theta), 1.)
            difference = parity_rate(flavors, theta) - parity_rate(flavors)
            self.assertAlmostEqual(difference, 2 / (flavors - 1), places=13)
            one = parity_rate(flavors, .3, accessed=1) - parity_rate(flavors, accessed=1)
            self.assertAlmostEqual(one, .09 / (flavors - 1), places=13)

    def test_radial_formula_reproduces_gaussian_chirp(self):
        for flavors in [2, 4, 16]:
            result = radial_phase_changes(flavors, [.15])
            self.assertAlmostEqual(result["total_energy"], source_energy_cost(flavors, .3))
            self.assertAlmostEqual(result["signal_rate"], parity_rate(flavors, .3) - parity_rate(flavors))

    def test_fluctuation_seed_matrix_elements_not_a_limit_proof(self):
        for flavors in [2, 3, 4]:
            h, _ = two_site_hamiltonian(flavors, 4)
            vacuum = initial_state(flavors, 4)
            one = symmetric_cross_excitation(flavors, 4, 1)
            two = symmetric_cross_excitation(flavors, 4, 2)
            self.assertAlmostEqual((np.vdot(one, h @ one) - np.vdot(vacuum, h @ vacuum)).real,
                                   3 + 4 / flavors, places=11)
            self.assertAlmostEqual(np.vdot(two, h @ vacuum).real,
                                   np.sqrt(flavors / (2 * (flavors - 1))), places=11)

    def test_zero_net_energy_is_not_zero_resource(self):
        from scipy.special import roots_genlaguerre, gamma
        strength = .1
        result = radial_phase_changes(4, [-2 * strength, strength])
        self.assertAlmostEqual(result["total_energy"], 0.)
        self.assertAlmostEqual(result["kinetic"], 32 * strength**2)
        self.assertAlmostEqual(result["signal_rate"], 64 / 3 * strength**2)
        # Independent radial integration with the normalized Gaussian measure.
        s, weights = roots_genlaguerre(16, 1.)
        weights /= gamma(2.)
        derivative2 = strength**2 * (s - 2)**2
        self.assertAlmostEqual(4 * np.dot(weights, s * derivative2), result["kinetic"])
        self.assertAlmostEqual(8 / 18 * np.dot(weights, s**2 * derivative2), result["signal_rate"])


if __name__ == "__main__":
    unittest.main()
