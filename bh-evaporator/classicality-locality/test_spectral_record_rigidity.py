import unittest

import numpy as np

from spectral_record_rigidity import (
    bipartite_otoc, conditional_record_budget, eigen_purity_sum, finite_mean_d2,
    finite_uniform_bound, gap_coefficients,
    gap_gram, global_gaps, graph_basis, hadamard_basis, minimum_gap_spacing,
    nrc_mean_d2, nrc_otoc_mean, product_spectra, ready_preserving_basis, record_d2,
    reduced_cross, shannon, spectral_budget, states_at,
)


class SpectralRecordTests(unittest.TestCase):
    def test_bases_share_ready_state(self):
        for n in (2, 3, 4):
            m = 2**n
            ready = np.eye(m)[:, 0]
            for v in (hadamard_basis(n), graph_basis(n), ready_preserving_basis(n, n)):
                np.testing.assert_allclose(v.conj().T@v, np.eye(m), atol=2e-14)
                np.testing.assert_allclose(v@np.ones(m)/np.sqrt(m), ready, atol=2e-14)

    def test_saturation_every_qubit(self):
        for n in (2, 3, 4):
            m = 2**n
            for j in range(n):
                v = graph_basis(n)
                self.assertAlmostEqual(eigen_purity_sum(v, j), m/2)
                self.assertAlmostEqual(nrc_mean_d2([v, v], j), 3/(2*m))
                v = hadamard_basis(n)
                self.assertAlmostEqual(eigen_purity_sum(v, j), m)
                self.assertAlmostEqual(nrc_mean_d2([v, v], j), 1/m)

    def test_exact_average_against_periodic_dynamics(self):
        e = (2.**np.arange(8)).reshape(2, 4)
        self.assertGreater(minimum_gap_spacing(e), 0)
        grid = 2*np.pi*np.arange(512)/512
        for bases in ([graph_basis(2)]*2,
                      [ready_preserving_basis(2, 6), ready_preserving_basis(2, 8)]):
            for j in range(2):
                direct = np.mean([record_d2(e, bases, t, j) for t in grid])
                self.assertAlmostEqual(direct, nrc_mean_d2(bases, j), places=12)
                self.assertAlmostEqual(direct, finite_mean_d2(e, bases, 2*np.pi, j), places=12)
            source = np.mean([abs(np.vdot(*states_at(e, bases, t)))**2 for t in grid])
            self.assertAlmostEqual(source, .25, places=12)

    def test_fourier_reconstruction_complex_bases(self):
        bases = [ready_preserving_basis(2, 4), ready_preserving_basis(2, 5)]
        e = np.random.default_rng(81).normal(size=(2, 4))
        for j in range(2):
            gaps, c = gap_coefficients(e, bases, j)
            for t in (.13, 1.7, 9.):
                a, b = states_at(e, bases, t)
                direct = reduced_cross(a, a, 2, j)-reduced_cross(b, b, 2, j)
                fourier = (np.exp(-1j*gaps*t) @ c).reshape(2, 2)
                np.testing.assert_allclose(fourier, direct, atol=2e-14)

    def test_finite_gram_against_midpoint_integration(self):
        e = np.random.default_rng(29).normal(size=(2, 4))
        bases = [ready_preserving_basis(2, 2), ready_preserving_basis(2, 3)]
        duration = 3.7
        grid = (np.arange(4096)+.5)*duration/4096
        direct = np.mean([record_d2(e, bases, t, 1) for t in grid])
        exact = finite_mean_d2(e, bases, duration, 1)
        self.assertAlmostEqual(direct, exact, places=7)
        self.assertLessEqual(exact, finite_uniform_bound(e, duration)["mean_d2_bound"]+1e-13)
        k = gap_gram(global_gaps(e), duration)
        self.assertGreater(np.linalg.eigvalsh(k).min(), -1e-12)

    def test_product_record_resonant_control(self):
        a, b = np.array([.17, .43]), np.array([1.17, 1.43])
        e = np.array([product_spectra(a), .083+product_spectra(b)])
        self.assertEqual(len(np.unique(e)), 8)
        self.assertLess(abs(minimum_gap_spacing(e)), 1e-13)
        v = hadamard_basis(2)
        for j in range(2):
            for t in (.1, .9, 2.8):
                self.assertAlmostEqual(record_d2(e, [v, v], t, j), np.sin((a[j]-b[j])*t)**2)
            duration = 100.
            self.assertAlmostEqual(finite_mean_d2(e, [v, v], duration, j),
                                   .5-np.sin(2*duration)/(4*duration))

    def test_small_perturbation_finite_time_continuity(self):
        e = np.array([product_spectra([.17, .43]), .083+product_spectra([1.17, 1.43])])
        perturbation = np.random.default_rng(91).uniform(-1, 1, e.shape)
        epsilon = 1e-5
        perturbed = e + epsilon*perturbation
        self.assertGreater(minimum_gap_spacing(perturbed), 1e-9)
        v = hadamard_basis(2)
        for t in (1., 10., 100.):
            d0 = np.sqrt(record_d2(e, [v, v], t, 0))
            d1 = np.sqrt(record_d2(perturbed, [v, v], t, 0))
            self.assertLessEqual(abs(d1-d0), 2*epsilon*t+1e-14)
        self.assertGreater(finite_mean_d2(perturbed, [v, v], 100., 0), .49)
        self.assertAlmostEqual(nrc_mean_d2([v, v], 0), .25)

    def test_otoc_formula_independent_period_check(self):
        e = 2.**np.arange(4)
        grid = 2*np.pi*np.arange(64)/64
        for v in (hadamard_basis(2), graph_basis(2), ready_preserving_basis(2, 94)):
            direct = np.mean([bipartite_otoc((v*np.exp(-1j*e*t))@v.conj().T)
                              for t in grid])
            self.assertAlmostEqual(direct, nrc_otoc_mean(v), places=12)
        self.assertAlmostEqual(nrc_otoc_mean(hadamard_basis(2)), .25)
        self.assertAlmostEqual(nrc_otoc_mean(graph_basis(2)), .5625)

    def test_otoc_normalization_against_pauli_twirl(self):
        paulis = [np.eye(2), np.array([[0, 1], [1, 0]]),
                  np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
        v = ready_preserving_basis(2, 2)
        u = (v*np.exp(-1j*np.arange(4)**2))@v.conj().T
        commutators = []
        for p in paulis:
            for q in paulis:
                a, b = np.kron(p, np.eye(2)), u@np.kron(np.eye(2), q)@u.conj().T
                commutators.append(np.linalg.norm(a@b-b@a)**2/8)
        self.assertAlmostEqual(np.mean(commutators), bipartite_otoc(u))

    def test_entropy_budget_noisy_classical_saturation(self):
        # Static sharpness control, not creation from a common ready state.
        for noise in (.0, .07, .3, .5):
            states = []
            for s in range(2):
                bit = np.diag([1-noise, noise] if s == 0 else [noise, 1-noise])
                states.append(np.kron(np.kron(bit, bit), bit))
            result = conditional_record_budget(states, [.5, .5])
            target = 3*(1-shannon([noise, 1-noise]))
            self.assertAlmostEqual(result["conditional_entropy_deficit_bits"], target)
            self.assertAlmostEqual(sum(result["holevo_each_fragment_bits"]), target)
            np.testing.assert_allclose(result["helstrom_error_each_fragment"], noise, atol=1e-14)

    def test_entropy_bound_all_spectral_binary_partitions_small_control(self):
        from itertools import combinations
        rng = np.random.default_rng(181)
        p = rng.exponential(size=8)
        p /= p.sum()
        for sector0 in combinations(range(8), 4):
            sectors = [list(sector0), [j for j in range(8) if j not in sector0]]
            spectral = spectral_budget(p, sectors)
            priors = spectral["pointer_probabilities"]
            states = []
            for s in range(2):
                z = rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4))
                v, _ = np.linalg.qr(z)
                states.append((v*(p[sectors[s]]/priors[s]))@v.conj().T)
            result = conditional_record_budget(states, priors)
            self.assertAlmostEqual(result["conditional_entropy_deficit_bits"],
                                   spectral["conditional_entropy_deficit_bits"])
            self.assertGreaterEqual(result["unused_budget_bits"], -1e-13)
            self.assertLessEqual(result["conditional_entropy_deficit_bits"],
                                 spectral["global_spectral_entropy_deficit_bits"]+1e-13)
            for chi, error in zip(result["holevo_each_fragment_bits"],
                                  result["helstrom_error_each_fragment"]):
                self.assertGreaterEqual(chi+1e-13, shannon(priors)-shannon([error, 1-error]))


if __name__ == "__main__":
    unittest.main()
