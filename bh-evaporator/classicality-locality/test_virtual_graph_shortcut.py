import itertools
import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.special import gammaln, roots_genlaguerre

from virtual_graph_shortcut import (
    bath_bridge_kernel, bridge_kernel, feshbach_kernel, graph_sector,
    network_virtual_kernel, ohmic_bridge_kernel, ohmic_ground_overlap_squared,
    ohmic_inverse_moment,
)


def local_operator(operator, site, count):
    result = np.ones((1, 1))
    # Rightmost tensor factor has bit index zero.
    for i in reversed(range(count)):
        result = np.kron(result, operator if i == site else np.eye(2))
    return result


class VirtualGraphShortcutTests(unittest.TestCase):
    def test_independent_full_spin_hamiltonian_and_conserved_charge(self):
        background, candidates = [(0, 1), (2, 3)], [(1, 2)]
        gap, hopping, conversion = 7., .8, .12
        h, basis = graph_sector(4, background, candidates, 3, gap, hopping, conversion)
        annihilator = np.array([[0., 1.], [0., 0.]])
        b = [local_operator(annihilator, i, 5) for i in range(5)]
        n = [a.T@a for a in b]
        full = gap*n[4]
        for i, j in background:
            full -= hopping*(b[i].T@b[j]+b[j].T@b[i])
        full -= hopping*n[4]@(b[1].T@b[2]+b[2].T@b[1])
        create = b[4].T@b[1]@b[2]
        full += conversion*(create+create.T)
        charge = sum(n[:4])+2*n[4]
        assert_allclose(full@charge-charge@full, 0, atol=1e-14)
        indices = [particles+(edges << 4) for edges, particles in basis]
        assert_allclose(full[np.ix_(indices, indices)], h, atol=1e-14)

    def test_pair_only_virtual_sector_has_no_hopping(self):
        for hopping in [0, .7, 2]:
            h, basis = graph_sector(4, [(0, 1), (2, 3)], [(1, 2)], 2, 9, hopping, .2)
            sigma, p = feshbach_kernel(h, basis)
            target = np.zeros_like(sigma)
            occupied = [basis[i][1] for i in p].index((1 << 1) | (1 << 2))
            target[occupied, occupied] = -.2**2/9
            assert_allclose(sigma, target, atol=1e-15)

    def test_exact_virtual_bridge_and_short_time_path(self):
        for gap in [5., 10., 20.]:
            h, basis = graph_sector(4, [(0, 1), (2, 3)], [(1, 2)], 3, gap, 1, .1)
            sigma, p = feshbach_kernel(h, basis)
            masks = [basis[i][1] for i in p]
            initial, final = masks.index(7), masks.index(14)
            assert_allclose(sigma[final, initial], bridge_kernel(gap, 1, .1), rtol=2e-14)
            for power in range(5):
                self.assertEqual(np.linalg.matrix_power(h, power)[p[final], p[initial]], 0)
            assert_allclose(np.linalg.matrix_power(h, 5)[p[final], p[initial]], -.1**2)
        ratios = [bridge_kernel(gap, 1, .1)/(-.1**2/gap**4) for gap in [10, 20, 40]]
        self.assertLess(abs(ratios[2]-1), .3*abs(ratios[1]-1))

    def test_low_energy_splitting_and_all_four_candidate_bridges(self):
        gap, hopping = 8., 1.
        errors = []
        for conversion in [.08, .04, .02]:
            h, _ = graph_sector(4, [(0, 1), (2, 3)], [(1, 2)], 3, gap, hopping, conversion)
            eigenvalues = np.linalg.eigvalsh(h)
            splitting = eigenvalues[1]-eigenvalues[0]
            prediction = abs(bridge_kernel(gap, hopping, conversion, energy=-hopping))
            errors.append(abs(splitting/prediction-1))
        self.assertLess(errors[2], .3*errors[1])
        candidates = [(0, 2), (0, 3), (1, 2), (1, 3)]
        h, basis = graph_sector(4, [(0, 1), (2, 3)], candidates, 3, gap, hopping, .1)
        sigma, p = feshbach_kernel(h, basis, energy=-hopping)
        masks = [basis[i][1] for i in p]
        left = [masks.index(15 ^ (1 << i)) for i in [0, 1]]
        right = [masks.index(15 ^ (1 << i)) for i in [2, 3]]
        block = sigma[np.ix_(left, right)]
        assert_allclose(block, np.full((2, 2), bridge_kernel(gap, hopping, .1, -hopping)))
        self.assertLess(np.array([1, 1])@block@np.array([1, 1]), 0)

    def test_bath_spectral_formula_against_full_resolvent(self):
        # Finite oscillator is used only as an independently diagonalizable bath.
        size, frequency, coupling = 18, .7, .4
        b = np.diag(np.sqrt(np.arange(1, size)), 1)
        h_bath = frequency*b.T@b+coupling*(b+b.T)+coupling**2/frequency*np.eye(size)
        energies, vectors = np.linalg.eigh(h_bath)
        weights = abs(vectors[0])**2
        gap, hopping, conversion = 5., .8, .13
        chain = -hopping*(np.diag(np.ones(3), 1)+np.diag(np.ones(3), -1))
        virtual = np.kron(chain, np.eye(size))+np.kron(np.eye(4), h_bath+gap*np.eye(size))
        initial, final = np.eye(4*size)[:, 0], np.eye(4*size)[:, 3*size]
        exact = -conversion**2*final@np.linalg.solve(virtual, initial)
        predicted = bath_bridge_kernel(gap, hopping, conversion, energies, weights)
        assert_allclose(exact, predicted, rtol=2e-13)
        lower = conversion**2*hopping**3/(gap+np.dot(weights, energies))**4
        self.assertGreaterEqual(abs(exact), lower)

    def test_ohmic_spectral_moments_and_positive_kernel(self):
        gap, cutoff = 5., 1.
        for exponent in [.3, 1, 2, 10]:
            nodes, weights = roots_genlaguerre(128, exponent-1)
            weights *= np.exp(-gammaln(exponent))
            moment = ohmic_inverse_moment(gap, exponent, cutoff)
            assert_allclose(moment, np.dot(weights, (gap+cutoff*nodes)**-4), rtol=2e-11)
            self.assertGreaterEqual(moment+1e-15, (gap+exponent*cutoff)**-4)
            self.assertLessEqual(moment, gap**-4)
            kernel = ohmic_bridge_kernel(gap, 1, .1, exponent, cutoff)
            assert_allclose(kernel, ohmic_bridge_kernel(gap, 1, .1, exponent, cutoff, 128), rtol=2e-10)
            self.assertGreaterEqual(abs(kernel), .1**2*moment)
        assert_allclose(ohmic_inverse_moment(gap, 0, cutoff), gap**-4, rtol=2e-12)
        overlaps = [ohmic_ground_overlap_squared(2, infrared) for infrared in [1e-3, 1e-6, 1e-12]]
        self.assertGreater(overlaps[0], 1e5*overlaps[1])
        self.assertLess(overlaps[2], 1e-22)

    def test_uniform_density_term_is_not_automatically_nonlocal_signalling(self):
        n, particles = 7, 3
        local_edges = {(i, i+1) for i in range(n-1)}
        for occupied in itertools.combinations(range(n), particles):
            occupied = set(occupied)
            all_pairs = particles*(particles-1)//2
            local = sum(i in occupied and j in occupied for i, j in local_edges)
            absent = sum(i in occupied and j in occupied
                         for i in range(n) for j in range(i+1, n) if (i, j) not in local_edges)
            self.assertEqual(absent, all_pairs-local)

    def test_conditional_fermion_hopping_has_a_uniform_quench_bound(self):
        sites = 6
        annihilator = np.array([[0., 1.], [0., 0.]])
        parity = np.diag([1., -1.])
        fermions = []
        for site in range(sites):
            c = local_operator(annihilator, site, sites)
            for earlier in range(site):
                c = c@local_operator(parity, earlier, sites)
            fermions.append(c)
        full_h0 = -sum(fermions[i].T@fermions[i+1]+fermions[i+1].T@fermions[i]
                       for i in range(sites-1))
        sector = [mask for mask in range(1 << sites) if mask.bit_count() == 3]
        h0 = full_h0[np.ix_(sector, sector)]
        eig0, vec0 = np.linalg.eigh(h0)
        initial = vec0[:, 0]
        strength, gap, hopping, conversion = .8, 5., 1., .1
        for endpoint in range(1, sites):
            v = -strength*(fermions[0].T@fermions[endpoint]+fermions[endpoint].T@fermions[0])
            v = v[np.ix_(sector, sector)]
            self.assertLessEqual(np.linalg.norm(v, 2), strength+2e-14)
            energies, vectors = np.linalg.eigh(h0+v)
            energies -= eig0[0]
            weights = abs(vectors.T@initial)**2
            assert_allclose(weights@energies, initial@v@initial, atol=2e-14)
            kernel = bath_bridge_kernel(gap, hopping, conversion, energies, weights)
            uniform_lower = conversion**2*hopping**3/(gap+strength)**4
            self.assertGreaterEqual(abs(kernel), uniform_lower)

    def test_local_bond_control_changes_remote_particle_number(self):
        gap, hopping, conversion = 5., 1., .1
        time = np.pi/abs(bridge_kernel(gap, hopping, conversion, energy=-hopping))
        probabilities = []
        for background in [[(0, 1), (2, 3)], [(2, 3)]]:
            h, basis = graph_sector(4, background, [(1, 2)], 3, gap, hopping, conversion)
            initial = np.eye(len(basis))[:, basis.index((0, 7))]
            values, vectors = np.linalg.eigh(h)
            evolved = vectors@(np.exp(-1j*time*values)*(vectors.T@initial))
            receiver = [i for i, (_, particles) in enumerate(basis) if particles & 12 == 12]
            probabilities.append(float(np.sum(abs(evolved[receiver])**2)))
            assert_allclose(np.vdot(evolved, evolved), 1, atol=2e-14)
            if len(background) == 2:
                virtual = [i for i, (edges, _) in enumerate(basis) if edges]
                low_projector = vectors[:, :4]@vectors[:, :4].T
                subspace_angle = np.linalg.norm(low_projector[virtual], 2)
                separation = gap-(3+np.sqrt(5))*hopping/2
                self.assertLessEqual(subspace_angle, conversion/separation)
                self.assertLess(4*conversion**2/separation**2, .0071)
                self.assertLessEqual(np.sum(abs(evolved[virtual])**2), 4*subspace_angle**2)
        self.assertGreater(probabilities[0], .4)
        self.assertLess(probabilities[1], 1e-20)

    def test_connected_background_distance_does_not_remove_virtual_shortcut(self):
        gap, hopping, conversion = 20., 1., .1
        rows = []
        for size in [8, 16, 32, 64]:
            adjacency = np.diag(np.ones(size-1), 1)+np.diag(np.ones(size-1), -1)
            args = (adjacency, (1, size-2), 0, size-1, gap, hopping, conversion)
            shortcut = network_virtual_kernel(*args)
            local_only = network_virtual_kernel(*args, enable_candidate_hopping=False)
            self.assertGreaterEqual(abs(shortcut), conversion**2*hopping**3/gap**4)
            rows.append((abs(shortcut), abs(local_only)))
        assert_allclose(rows[-1][0], rows[-2][0], rtol=1e-12)
        self.assertLess(rows[-1][1], 1e-60*rows[0][1])
        # Independent full charge-sector check on the smallest connected case.
        size = 6
        background = [(i, i+1) for i in range(size-1)]
        candidate = (1, size-2)
        h, basis = graph_sector(size, background, [candidate], 3, gap, hopping, conversion)
        sigma, p = feshbach_kernel(h, basis)
        masks = [basis[i][1] for i in p]
        common = (1 << candidate[0]) | (1 << candidate[1])
        first, last = masks.index(common | 1), masks.index(common | (1 << (size-1)))
        adjacency = np.diag(np.ones(size-1), 1)+np.diag(np.ones(size-1), -1)
        assert_allclose(sigma[last, first], network_virtual_kernel(
            adjacency, candidate, 0, size-1, gap, hopping, conversion), rtol=2e-14)


if __name__ == "__main__":
    unittest.main()
