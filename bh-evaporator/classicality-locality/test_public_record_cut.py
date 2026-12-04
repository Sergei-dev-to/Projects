import unittest

import numpy as np

from public_record_cut import (binary_entropy, broadcast_state, cut_data,
                               decoder_cut_budget, noisy_record_data, optimal_pair_cut)
from record_geometry_gate import pure_reduced


class PublicRecordCutTests(unittest.TestCase):
    def test_pure_record_defect_for_every_cut(self):
        p = .3
        h = -p*np.log2(p)-(1-p)*np.log2(1-p)
        for sites in (3, 4, 5, 6):
            state, dims = broadcast_state([np.ones(1), np.ones(1)], [p, 1-p], (1,)*sites)
            result = cut_data(state, dims)
            for subset, defect in result["defect"].items():
                m = len(subset)
                self.assertAlmostEqual(defect, (m*(sites-m)/2-1)*h, delta=1e-12)

    def test_adding_records_to_exact_pair_entanglement_geometry(self):
        pair = np.array([np.sqrt(.3), 0., 0., np.sqrt(.7)])
        geometry = np.kron(pair, pair)
        baseline = cut_data(geometry, (2,)*4)
        self.assertLess(max(abs(x) for x in baseline["defect"].values()), 1e-12)
        state, dims = broadcast_state([geometry, geometry], [.5, .5], (2,)*4)
        recorded = cut_data(state, dims)
        for subset, defect in recorded["defect"].items():
            m = len(subset)
            self.assertAlmostEqual(defect, m*(4-m)/2-1, delta=1e-12)
        np.testing.assert_allclose(recorded["pair_mi"]-baseline["pair_mi"],
                                   np.ones((4, 4))-np.eye(4), atol=1e-12)

    def test_general_branch_dependent_defect_identity(self):
        rng = np.random.default_rng(7319)
        branches = []
        for _ in range(2):
            vector = rng.normal(size=16)+1j*rng.normal(size=16)
            branches.append(vector/np.linalg.norm(vector))
        probabilities = [.27, .73]
        h = -sum(p*np.log2(p) for p in probabilities)
        conditional = [cut_data(branch, (2,)*4) for branch in branches]
        state, dims = broadcast_state(branches, probabilities, (2,)*4)
        result = cut_data(state, dims)
        for subset, defect in result["defect"].items():
            m = len(subset)
            average = sum(p*x["defect"][subset] for p, x in zip(probabilities, conditional))
            self.assertAlmostEqual(defect, average+(m*(4-m)/2-1)*h, delta=1e-11)

    def test_conditioning_preserves_different_branch_geometries(self):
        bell = np.array([1., 0., 0., 1.])/np.sqrt(2)
        first = np.kron(bell, bell)
        second = first.reshape((2,)*4).transpose(0, 2, 1, 3).ravel()
        conditional = [cut_data(branch, (2,)*4) for branch in (first, second)]
        self.assertAlmostEqual(conditional[0]["pair_mi"][0, 2], 0., delta=1e-12)
        self.assertAlmostEqual(conditional[1]["pair_mi"][0, 2], 2.)
        for data in conditional:
            self.assertLess(max(abs(x) for x in data["defect"].values()), 1e-12)
        state, dims = broadcast_state([first, second], [.5, .5], (2,)*4)
        tensor = state.reshape(dims)
        for label, expected in enumerate((first, second)):
            selection = tuple(slice(label*2, (label+1)*2) for _ in range(4))
            recovered = tensor[selection].ravel()*np.sqrt(2)
            np.testing.assert_allclose(recovered, expected, atol=1e-12)

    def test_noisy_unitary_broadcast_against_full_density_matrices(self):
        for probability, overlaps in ((.5, [0., .2, .3, .4]),
                                       (.27, [0., .8, .5, .3])):
            zero = np.ones(1)
            one = np.ones(1)
            for overlap in overlaps:
                zero = np.kron(zero, [1., 0.])
                one = np.kron(one, [overlap, np.sqrt(1-overlap**2)])
            state = np.sqrt(probability)*zero+np.sqrt(1-probability)*one
            exact = cut_data(state, (2,)*len(overlaps))
            analytic = noisy_record_data(overlaps, probability)
            for subset in exact["entropy"]:
                self.assertAlmostEqual(exact["entropy"][subset], analytic["entropy"][subset], delta=1e-12)
                self.assertAlmostEqual(exact["defect"][subset], analytic["defect"][subset], delta=1e-12)

    def test_decoders_are_actual_helstrom_measurements(self):
        probability, overlaps = .4, [0., .2, .7, .9]
        analytic = noisy_record_data(overlaps, probability)
        for overlap, error in zip(overlaps, analytic["decoder_errors"]):
            left = np.array([1., 0.])
            right = np.array([overlap, np.sqrt(1-overlap**2)])
            helstrom = probability*np.outer(left, left)-(1-probability)*np.outer(right, right)
            values, vectors = np.linalg.eigh(helstrom)
            measurement0 = vectors[:, values >= 0] @ vectors[:, values >= 0].T
            success = probability*left @ measurement0 @ left
            success += (1-probability)*right @ (np.eye(2)-measurement0) @ right
            self.assertAlmostEqual(1-success, error, delta=1e-12)

    def test_noisy_lower_bound_with_heterogeneous_records(self):
        rng = np.random.default_rng(145)
        for _ in range(12):
            overlaps = np.r_[0., rng.uniform(.05, .7, 5)]
            result = noisy_record_data(overlaps, rng.uniform(.1, .9))
            for subset, actual in result["defect"].items():
                self.assertGreaterEqual(actual+1e-12, result["defect_lower"][subset])
        readable = noisy_record_data([0., .2, .2, .2])
        self.assertLess(max(readable["decoder_errors"]), .011)
        self.assertGreater(min(readable["defect_lower"].values()), .4)

    def test_coarse_graining_multiplies_overlap(self):
        overlaps = [0., .7, .8, .6, .9, .5]
        groups = [(0,), (1, 2), (3,), (4, 5)]
        fine = noisy_record_data(overlaps, .3)
        coarse = noisy_record_data([np.prod(np.array(overlaps)[list(g)]) for g in groups], .3)
        for subset, value in coarse["entropy"].items():
            fine_subset = tuple(sorted(i for j in subset for i in groups[j]))
            self.assertAlmostEqual(value, fine["entropy"][fine_subset], delta=1e-12)

    def test_best_pair_fit_does_not_have_quadratic_error(self):
        probability = .3
        h = binary_entropy(probability)
        for sites in (3, 4, 5, 6, 8):
            data = noisy_record_data([0.]*sites, probability)
            fit = optimal_pair_cut(data["entropy"], sites)
            max_crossing = sites**2//4
            expected = h*(max_crossing-(sites-1))/(max_crossing+(sites-1))
            self.assertAlmostEqual(fit["error"], expected, delta=1e-10)
            self.assertLess(fit["error"], h)

    def test_bad_record_inputs(self):
        for overlaps in ([.1, .2, .3], [0., 1.1, .3], [0., np.nan, .3]):
            with self.assertRaises(ValueError):
                noisy_record_data(overlaps)

    def test_decoder_certificate_for_general_complex_pure_states(self):
        rng = np.random.default_rng(913)
        for _ in range(8):
            state = rng.normal(size=16)+1j*rng.normal(size=16)
            state /= np.linalg.norm(state)
            conditional = state.reshape(2, 8)
            probabilities = np.sum(abs(conditional)**2, axis=1)
            errors = []
            for site in range(3):
                # Unnormalized conditional density matrices contain the priors.
                delta = (pure_reduced(conditional[0], (2,)*3, (site,))
                         - pure_reduced(conditional[1], (2,)*3, (site,)))
                errors.append((1-sum(abs(np.linalg.eigvalsh(delta))))/2)
            data = cut_data(state, (2,)*4)
            bound = decoder_cut_budget(data["entropy"][(0,)], probabilities, errors)
            self.assertGreaterEqual(data["defect"][(0,)]+1e-12,
                                    bound["singleton_defect_lower"])
            np.testing.assert_array_less(bound["pair_info_lower"]-1e-12,
                                         data["pair_mi"][0, 1:])

    def test_readable_records_force_entropy_correction_budget(self):
        data = noisy_record_data([0., .2, .2, .2])
        bound = decoder_cut_budget(data["entropy"][(0,)], [.5, .5],
                                    data["decoder_errors"][1:])
        fit = optimal_pair_cut(data["entropy"], 4)
        self.assertGreater(bound["singleton_defect_lower"], .37)
        self.assertGreater(bound["uniform_entropy_fit_error_lower"], .06)
        self.assertLessEqual(bound["uniform_entropy_fit_error_lower"], fit["error"])


if __name__ == "__main__":
    unittest.main()
