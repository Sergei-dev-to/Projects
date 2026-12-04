import itertools
import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm

from matching_graph_limit import (
    evolved_dimer_distribution, fragment_count_distribution, full_charge_energy_bounds, ground_statistics,
    limiting_ground, matching_tridiagonal, mean_field_occupation, sender_receiver_distance,
)
from virtual_graph_shortcut import graph_sector


def matching_indices(vertices, candidates, basis):
    indices = []
    for row, (edge_mask, particles) in enumerate(basis):
        degree = [0]*vertices
        for bit, (i, j) in enumerate(candidates):
            if edge_mask & (1 << bit):
                degree[i] += 1
                degree[j] += 1
        if all(degree[i]+bool(particles & (1 << i)) == 1 for i in range(vertices)):
            indices.append(row)
    return indices


class MatchingGraphLimitTests(unittest.TestCase):
    def test_full_sector_invariance_no_hopping_and_radial_reduction(self):
        for n in (3, 4, 5):
            candidates = list(itertools.combinations(range(n), 2))
            h, basis = graph_sector(n, [], candidates, n, 3., .7, .3)
            no_hop, _ = graph_sector(n, [], candidates, n, 3., 0., .3)
            indices = matching_indices(n, candidates, basis)
            outside = [i for i in range(len(basis)) if i not in indices]
            assert_allclose(h[np.ix_(outside, indices)], 0)
            assert_allclose(h[:, indices], no_hop[:, indices])
            radial = np.zeros((len(basis), n//2+1))
            for i in indices:
                radial[i, basis[i][0].bit_count()] = 1
            radial /= np.linalg.norm(radial, axis=0)
            diagonal, off = matching_tridiagonal(n, 3., .3)
            expected = np.diag(diagonal)+np.diag(off, 1)+np.diag(off, -1)
            assert_allclose(h@radial, radial@expected, atol=2e-15)
            # The radial ground is also the full matching-component ground.
            assert_allclose(np.linalg.eigvalsh(h[np.ix_(indices, indices)])[0],
                            np.linalg.eigvalsh(expected)[0], atol=1e-14)

    def test_independent_atom_molecule_fock_matrix(self):
        for n in (2, 5, 12):
            a = np.diag(np.sqrt(np.arange(1, n+1)), 1)
            b = np.diag(np.sqrt(np.arange(1, n//2+1)), 1)
            convert = np.kron(a@a, b.T)
            full = 2.3*np.kron(np.eye(n+1), b.T@b)+.4/np.sqrt(2)*(convert+convert.T)
            indices = [(n-2*r)*len(b)+r for r in range(n//2+1)]
            d, e = matching_tridiagonal(n, 2.3, .4)
            assert_allclose(full[np.ix_(indices, indices)], np.diag(d)+np.diag(e, 1)+np.diag(e, -1))

    def test_full_charge_block_norm_and_energy_bounds(self):
        for n in (3, 4, 5):
            candidates = list(itertools.combinations(range(n), 2))
            for hopping in (.8, 6.):
                h, basis = graph_sector(n, [], candidates, n, 3., hopping, .7)
                _, off = matching_tridiagonal(n, 3., .7)
                edge_counts = np.array([edge_mask.bit_count() for edge_mask, _ in basis])
                for r, limit in enumerate(off):
                    block = h[np.ix_(edge_counts == r+1, edge_counts == r)]
                    self.assertLessEqual(np.linalg.norm(block, 2), limit+2e-14)
                bounds = full_charge_energy_bounds(n, 3., hopping, .7)
                energy = np.linalg.eigvalsh(h)[0]/n
                self.assertLessEqual(bounds["lower_energy_density"], energy+2e-14)
                self.assertLessEqual(energy, bounds["upper_energy_density"]+2e-14)

    def test_energy_density_and_edge_dilution(self):
        target = limiting_ground(1., 5.)
        errors = []
        for n in (100, 400, 1600):
            result = ground_statistics(n, 5., 1/np.sqrt(n))
            self.assertLessEqual(result["gershgorin_energy_density_lower"], result["energy_density"]+1e-14)
            errors.append(abs(result["energy_density"]-target["energy_density"]))
            assert_allclose(result["single_edge_probability"]*(n-1), 2*result["dimer_density"])
        self.assertLess(errors[-1], errors[0]/12)
        self.assertLess(abs(result["dimer_density"]-target["dimer_density"]), 2e-5)
        self.assertLess(result["all_edges_off_probability"], 1e-10)
        self.assertLess(result["single_edge_probability"], 3e-5)

    def test_count_readout_matches_full_unitary_matter_trace(self):
        n, size = 4, 2
        candidates = list(itertools.combinations(range(n), 2))
        h, basis = graph_sector(n, [], candidates, n, 2., 1., .6)
        initial = np.zeros(len(basis))
        initial[basis.index((0, (1 << n)-1))] = 1
        state = expm(-.73j*h)@initial
        amplitudes = np.zeros((1 << len(candidates), 1 << n), dtype=complex)
        for amplitude, (edges, particles) in zip(state, basis):
            amplitudes[edges, particles] = amplitude
        matter = amplitudes.T@amplitudes.conj()
        assert_allclose(matter, np.diag(np.diag(matter)), atol=1e-15)
        observed = np.zeros(size+1)
        for mask, probability in enumerate(np.diag(matter).real):
            observed[(mask & ((1 << size)-1)).bit_count()] += probability
        p = evolved_dimer_distribution(n, 2., .6, .73)
        assert_allclose(fragment_count_distribution(n, size, p), observed, atol=1e-14)
        assert_allclose(fragment_count_distribution(n, 0, p), [1.], atol=1e-14)

    def test_short_time_sender_response_and_finite_time_scaling(self):
        n, removed, t, kappa = 20, 3, 1e-4, .7
        distance = sender_receiver_distance(n, removed, 1, 4., kappa, t)
        assert_allclose(distance/t**2, removed*kappa**2/n, rtol=2e-5)
        single = [sender_receiver_distance(n, 1, 1, 5., 1., 1.) for n in (100, 400, 1600)]
        self.assertLess(single[-1], single[0]/10)
        extensive = [sender_receiver_distance(n, n//2, 1, 5., 1., 1.) for n in (100, 400, 1600)]
        expected = abs(mean_field_occupation(1., 5., 1.)
                       -mean_field_occupation(1/np.sqrt(2), 5., 1.))
        self.assertGreater(expected, .002)
        assert_allclose(extensive[-1], expected, rtol=.005)
        self.assertLess(abs(extensive[-1]-expected), abs(extensive[0]-expected)/10)
        bigger = sender_receiver_distance(400, 200, 20, 5., 1., 1.)
        self.assertGreater(bigger, extensive[1])

    def test_invalid_inputs_and_one_particle(self):
        assert_allclose(evolved_dimer_distribution(1, 3., .2, 2.), [1.])
        self.assertEqual(ground_statistics(1, 3., .2)["energy_density"], 0.)
        self.assertEqual(limiting_ground(0., 0.)["dimer_density"], 0.)
        for operation in (
            lambda: matching_tridiagonal(0, 1., 1.),
            lambda: limiting_ground(1., -1.),
            lambda: fragment_count_distribution(4, 5, [1., 0., 0.]),
            lambda: fragment_count_distribution(4, 2, [1., .1, 0.]),
            lambda: sender_receiver_distance(4, 4, 1, 1., 1., 1.),
        ):
            with self.assertRaises(ValueError):
                operation()


if __name__ == "__main__":
    unittest.main()
