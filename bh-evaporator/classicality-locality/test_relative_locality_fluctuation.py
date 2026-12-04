import unittest
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from relative_locality_parity import two_site_hamiltonian, oscillator
from relative_locality_fluctuation import (
    native_rectangle, cartesian_embedding, fluctuation_trial,
    squeezed_coefficients, predicted_odd_probability, native_odd_mask,
    flavor_basis,
    fluctuation_operator, coefficient_envelope, uniform_regulator_bound,
)


class RelativeLocalityFluctuationTests(unittest.TestCase):
    def test_native_projection_matches_cartesian_operator(self):
        for flavors, cap, cutoff in [(2, 2, 5), (2, 4, 7), (3, 2, 5)]:
            basis, columns, rectangle, energy = native_rectangle(flavors, cap)
            embedding = cartesian_embedding(basis, columns, cutoff)
            h, _ = two_site_hamiltonian(flavors, cutoff)
            projected = embedding.getH() @ h @ embedding
            predicted = rectangle[columns, :] + energy * sparse.eye(len(columns))
            self.assertLess(np.linalg.norm((projected - predicted).data), 1e-10)
            np.testing.assert_allclose((embedding.getH() @ embedding).toarray(), np.eye(len(columns)), atol=1e-14)

    def test_padded_rectangle_and_hermiticity(self):
        small, cols, rectangle, _ = native_rectangle(4, 2)
        large, large_cols, large_rectangle, _ = native_rectangle(4, 6)
        lookup = {tuple(occupation): i for i, occupation in enumerate(large.occupations)}
        indices = [lookup[tuple(np.pad(occupation, (0, len(large.modes) - len(small.modes))))]
                   for occupation in small.occupations]
        np.testing.assert_allclose(rectangle.toarray(), large_rectangle[indices, :][:, np.array(indices)[cols]].toarray(), atol=1e-11)
        h = rectangle[cols, :]
        self.assertLess(np.linalg.norm((h - h.getH()).data), 1e-11)

    def test_squeezed_vacuum_matches_unitary_oscillator(self):
        for diagonal, pair in [(3., 1.), (4., 2.)]:
            q, p = oscillator(48)
            a = (q + 1j * p) / np.sqrt(2)
            h = diagonal * a.getH() @ a + pair / 2 * (a @ a + a.getH() @ a.getH())
            vacuum = np.zeros(48)
            vacuum[0] = 1
            evolved = expm_multiply(-.2j * h, vacuum)
            np.testing.assert_allclose(evolved, squeezed_coefficients(.2, diagonal, pair, 47), atol=1e-10)

    def test_trial_derivative_and_parity_projection(self):
        basis = flavor_basis(32, 16)
        time, step = .15, 1e-6
        derivative = fluctuation_trial(basis, 12, time, derivative=True)
        difference = (fluctuation_trial(basis, 12, time + step) - fluctuation_trial(basis, 12, time - step)) / (2 * step)
        np.testing.assert_allclose(derivative, difference, atol=1e-9)
        trial = fluctuation_trial(basis, 12, time)
        probability = np.sum(np.abs(trial[native_odd_mask(basis)])**2)
        self.assertLess(abs(probability - predicted_odd_probability(time)), 2e-5)

    def test_squeezed_phase_does_not_jump_at_a_square_root_branch(self):
        diagonal, pair = 4., 2.
        time = np.pi / np.sqrt(diagonal**2 - pair**2)
        left = squeezed_coefficients(time - 1e-7, diagonal, pair, 8)
        right = squeezed_coefficients(time + 1e-7, diagonal, pair, 8)
        self.assertLess(np.linalg.norm(left - right), 1e-6)

    def test_selected_columns_retain_all_native_escape(self):
        full_basis, full_columns, full, energy = native_rectangle(16, 6)
        basis, columns, selected, selected_energy = native_rectangle(16, 6, trial_only=True)
        np.testing.assert_array_equal(basis.occupations, full_basis.occupations)
        positions = {index: column for column, index in enumerate(full_columns)}
        np.testing.assert_allclose(selected.toarray(), full[:, [positions[index] for index in columns]].toarray(), atol=1e-12)
        self.assertAlmostEqual(energy, selected_energy)

    def test_full_intertwiner_defect_decreases_with_N(self):
        errors = []
        for flavors in [32, 128, 512]:
            basis, columns, native, _ = native_rectangle(flavors, 4, trial_only=True)
            fluctuation, _ = fluctuation_operator(basis)
            errors.append(np.linalg.norm((native - fluctuation[:, columns]).data))
        self.assertLess(errors[1], .6 * errors[0])
        self.assertLess(errors[2], .6 * errors[1])

    def test_envelope_bounds_trial_and_actual_residual(self):
        flavors, cap, time = 64, 6, .1
        bound = uniform_regulator_bound(flavors, cap, time)
        basis, columns, native, _ = native_rectangle(flavors, cap, trial_only=True)
        envelope = coefficient_envelope(basis, time)
        for now in np.linspace(0, time, 5):
            trial = fluctuation_trial(basis, cap, now)
            derivative = fluctuation_trial(basis, cap, now, derivative=True)
            self.assertTrue(np.all(np.abs(trial) <= envelope + 1e-14))
            residual = native @ trial[columns] - 1j * derivative
            self.assertLessEqual(np.linalg.norm(residual), bound["defect_bound"] + bound["boundary_bound"] + 1e-12)

    def test_probability_bound_against_larger_outer_projection(self):
        flavors, cap, time = 8, 4, .05
        bound = uniform_regulator_bound(flavors, cap, time)
        basis, columns, native, _ = native_rectangle(flavors, cap + 4)
        vacuum = np.zeros(len(columns))
        vacuum[0] = 1
        evolved = expm_multiply(-1j * time * native[columns, :], vacuum)
        probability = np.sum(np.abs(evolved[native_odd_mask(basis)[columns]])**2)
        self.assertLessEqual(abs(probability - bound["prediction"]), bound["probability_bound"])


if __name__ == "__main__":
    unittest.main()
