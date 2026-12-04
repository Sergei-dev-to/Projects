import itertools
import unittest

import numpy as np
from numpy.testing import assert_allclose

from dressed_graph_transport import (
    defect_radial, dressed_shortcut_coefficient, matching_ground,
    thermodynamic_coefficient_bounds, thermodynamic_coefficient_prediction, two_channel_residual_certificate,
)
from virtual_graph_shortcut import graph_sector


def vertex_charges(vertices, candidates, state):
    edges, particles = state
    charge = np.array([bool(particles & (1 << i)) for i in range(vertices)], dtype=int)
    for bit, (i, j) in enumerate(candidates):
        if edges & (1 << bit):
            charge[i] += 1
            charge[j] += 1
    return charge


def defect_isometry(vertices, candidates, basis, charges, centre):
    indices = [i for i, state in enumerate(basis)
               if np.array_equal(vertex_charges(vertices, candidates, state), charges)]
    n = int(sum(charges))
    _, radial_basis = defect_radial(n, 1., 1.)
    w = np.zeros((len(basis), len(radial_basis)))
    for row in indices:
        edges, particles = basis[row]
        kind = "A" if particles & (1 << centre) else "B"
        s = edges.bit_count()-(1 if kind == "A" else 2)
        w[row, radial_basis.index((kind, s))] = 1
    w /= np.linalg.norm(w, axis=0)
    return w, indices


def matching_state(vertices, candidates, basis, occupied, gap, conversion):
    n = len(occupied)
    _, radial = matching_ground(n, gap, conversion)
    charges = np.array([int(i in occupied) for i in range(vertices)])
    w = np.zeros((len(basis), len(radial)))
    for row, state in enumerate(basis):
        if np.array_equal(vertex_charges(vertices, candidates, state), charges):
            w[row, state[0].bit_count()] = 1
    w /= np.linalg.norm(w, axis=0)
    return w@radial


def hop_operator(basis, source, target, candidates, conditional=False):
    h = np.zeros((len(basis), len(basis)))
    index = {state: i for i, state in enumerate(basis)}
    edge = candidates.index(tuple(sorted((source, target))))
    mask = (1 << source) | (1 << target)
    for col, (edges, particles) in enumerate(basis):
        if conditional and not edges & (1 << edge):
            continue
        if particles & (1 << source) and not particles & (1 << target):
            h[index[(edges, particles ^ mask)], col] = 1
    return h


class DressedGraphTransportTests(unittest.TestCase):
    def test_all_link_cubic_operator_in_one_hole_ring(self):
        vertices, n = 6, 5
        gap, conversion = 4., .3
        candidates = list(itertools.combinations(range(vertices), 2))
        h, basis = graph_sector(vertices, [], candidates, n, gap, 0., conversion)
        adjacency = np.zeros((vertices, vertices))
        bare = np.zeros_like(h)
        conditional = np.zeros_like(h)
        for i, j in candidates:
            hop = hop_operator(basis, i, j, candidates, conditional=True)
            conditional += hop+hop.T
            if (j-i) in (1, vertices-1):
                adjacency[i, j] = adjacency[j, i] = 1
                hop = hop_operator(basis, i, j, candidates)
                bare += hop+hop.T
        p = np.column_stack([matching_state(vertices, candidates, basis,
                                           set(range(vertices))-{hole}, gap, conversion)
                             for hole in range(vertices)])
        result = dressed_shortcut_coefficient(n, gap, conversion)
        _, ground = matching_ground(n, gap, conversion)
        monomer_fraction = 1-2*np.arange(len(ground))@(ground**2)/n
        assert_allclose(p.T@bare@p, monomer_fraction*adjacency, atol=2e-15)
        values, vectors = np.linalg.eigh(h)
        excited = values-result["matching_energy"] > 1e-9
        assert_allclose(conditional@p, 0, atol=1e-15)
        projected = vectors[:, excited].T@bare@p
        response = vectors[:, excited]@(projected/(values[excited]-result["matching_energy"])[:, None])
        cubic = response.T@conditional@response
        common_neighbours = adjacency@adjacency
        expected = ((2-adjacency)**2-common_neighbours)*result["coefficient"]
        off_diagonal = ~np.eye(vertices, dtype=bool)
        assert_allclose(cubic[off_diagonal], expected[off_diagonal], atol=2e-15, rtol=1e-10)
        # For the six-cycle these weights are 1, 3 and 4 at distances 1, 2, 3.
        assert_allclose(cubic[0, 1:4]/result["coefficient"], [1., 3., 4.], atol=1e-10)

    def test_full_defect_component_and_radial_invariance(self):
        for n in (3, 4, 5):
            vertices = n+1
            candidates = list(itertools.combinations(range(vertices), 2))
            h, basis = graph_sector(vertices, [], candidates, n, 4., 0., .3)
            charges = np.zeros(vertices, dtype=int)
            charges[0] = 2
            charges[1:n-1] = 1
            w, indices = defect_isometry(vertices, candidates, basis, charges, 0)
            radial, _ = defect_radial(n, 4., .3)
            assert_allclose(h@w, w@radial.toarray(), atol=3e-15)
            outside = [i for i in range(len(basis)) if i not in indices]
            assert_allclose(h[np.ix_(outside, indices)], 0)
            result = dressed_shortcut_coefficient(n, 4., .3)
            actual_gap = np.linalg.eigvalsh(h[np.ix_(indices, indices)])[0]-result["matching_energy"]
            self.assertGreaterEqual(actual_gap+1e-14, result["full_defect_gap_lower"])

    def test_independent_dressed_source_middle_hop_and_resolvent(self):
        for n in (3, 4, 5):
            vertices = n+1
            candidates = list(itertools.combinations(range(vertices), 2))
            gap, conversion = 4., .3
            h, basis = graph_sector(vertices, [], candidates, n, gap, 0., conversion)
            # j=0 -> i=1 -> ell=2 -> b=n. The middle hop needs its edge on.
            initial = matching_state(vertices, candidates, basis, set(range(n)), gap, conversion)
            final = matching_state(vertices, candidates, basis, set(range(1, n+1)), gap, conversion)
            left = hop_operator(basis, 0, 1, candidates)
            middle = hop_operator(basis, 1, 2, candidates, conditional=True)
            right = hop_operator(basis, 2, n, candidates)
            charges1 = np.zeros(vertices, dtype=int)
            charges1[1:n] = 1
            charges1[1] += 1
            charges2 = charges1.copy()
            charges2[1] -= 1
            charges2[2] += 1
            w1, ix1 = defect_isometry(vertices, candidates, basis, charges1, 1)
            w2, ix2 = defect_isometry(vertices, candidates, basis, charges2, 2)
            result = dressed_shortcut_coefficient(n, gap, conversion)
            assert_allclose(w1.T@left@initial, result["source"], atol=1e-15)
            assert_allclose(w2.T@right.T@final, result["source"], atol=1e-15)
            expected_middle = np.diag([1/(n-2) if kind == "A" else 0
                                       for kind, _ in result["radial_basis"]])
            assert_allclose(w2.T@middle@w1, expected_middle, atol=1e-15)
            e = result["matching_energy"]
            z1 = np.linalg.solve(h[np.ix_(ix1, ix1)]-e*np.eye(len(ix1)), (left@initial)[ix1])
            z2 = np.linalg.solve(h[np.ix_(ix2, ix2)]-e*np.eye(len(ix2)), (right.T@final)[ix2])
            direct = z2@middle[np.ix_(ix2, ix1)]@z1
            assert_allclose(direct, result["coefficient"], rtol=3e-13)
            # Exact conversion dressing does not create a first-order candidate hop.
            assert_allclose(middle@initial, 0, atol=1e-15)

    def test_weak_conversion_recovers_bare_shortcut(self):
        for n in (3, 7, 20):
            gap, conversion = 5., 1e-4
            result = dressed_shortcut_coefficient(n, gap, conversion)
            assert_allclose(result["coefficient"], conversion**2/gap**4, rtol=3e-6)

    def test_normalized_extensive_dressing_does_not_annul_coefficient(self):
        values = [dressed_shortcut_coefficient(n, 5., 1/np.sqrt(n)) for n in (100, 400, 1600)]
        scaled = [result["particles_times_coefficient"] for result in values]
        self.assertGreater(min(scaled), 0.)
        self.assertLess(abs(scaled[-1]-scaled[-2]), abs(scaled[1]-scaled[0]))
        for result in values:
            self.assertGreater(result["symmetric_defect_gap"], 1.)
            self.assertLess(result["source_norm_squared"], 1.)
            self.assertGreater(result["coefficient_lower"], 0.)
            self.assertLessEqual(result["coefficient_lower"], result["coefficient"])
            assert_allclose(result["source_energy"], result["source_energy_sum_rule"], rtol=2e-12)
        prediction = thermodynamic_coefficient_prediction(1., 5.)
        assert_allclose(scaled[-1], prediction, rtol=.001)
        bounds = thermodynamic_coefficient_bounds(1., 5.)
        self.assertLess(bounds["liminf_lower"], prediction)
        self.assertGreater(bounds["limsup_upper"], prediction)

    def test_finite_size_two_channel_residual_certificate(self):
        errors = []
        for n in (400, 1600, 6400):
            certificate = two_channel_residual_certificate(n, 5., 1/np.sqrt(n))
            self.assertLessEqual(certificate["scaled_coefficient_lower"], certificate["scaled_exact"])
            self.assertGreaterEqual(certificate["scaled_coefficient_upper"], certificate["scaled_exact"])
            errors.append(certificate["inverse_vector_error_upper"])
        self.assertLess(errors[-1], errors[0]/3)
        opposite = two_channel_residual_certificate(400, 5., -1/np.sqrt(400))
        assert_allclose(opposite["scaled_exact"], two_channel_residual_certificate(400, 5., .05)["scaled_exact"])
        self.assertLessEqual(opposite["scaled_coefficient_lower"], opposite["scaled_exact"])
        self.assertGreaterEqual(opposite["scaled_coefficient_upper"], opposite["scaled_exact"])


if __name__ == "__main__":
    unittest.main()
