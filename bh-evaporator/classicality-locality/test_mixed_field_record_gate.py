import unittest

import numpy as np

from mixed_field_record_gate import phase_packet_example, quantum_source_example, quadrature_readout


class MixedFieldRecordGateTests(unittest.TestCase):
    def test_quantum_source_not_only_controlled_classical_histories(self):
        row = quantum_source_example()
        self.assertAlmostEqual(*row["branch_probabilities"], delta=1e-14)
        self.assertLess(row["scalar_only_distance"], 1e-13)
        self.assertLess(row["tensor_only_distance"], 1e-13)
        self.assertGreater(row["joint_distance"], .05)
        self.assertLess(row["source_purity"], .99)

    def test_environment_vertex_breaks_only_one_of_the_two_symmetries(self):
        row = quantum_source_example(.3)
        self.assertLess(row["tensor_only_distance"], 1e-13)
        self.assertGreater(row["scalar_only_distance"], .001)

    def test_gaussian_joint_overlap_and_marginal_blindness(self):
        for g in (.1, .4, 1.):
            row = phase_packet_example(g, 0., 100)
            self.assertAlmostEqual(row["source_coherence"], row["analytic_source_coherence"], delta=1e-12)
            self.assertAlmostEqual(row["joint_distance"], row["analytic_joint_distance"], delta=1e-12)
            self.assertLess(row["scalar_only_distance"], 1e-13)
            self.assertLess(row["tensor_only_distance"], 1e-13)

    def test_records_can_change_without_changing_decoherence(self):
        base = phase_packet_example(.4, 0., 100)
        row = phase_packet_example(.4, .2, 100)
        self.assertAlmostEqual(row["source_coherence"], base["source_coherence"], delta=1e-14)
        self.assertAlmostEqual(row["joint_distance"], base["joint_distance"], delta=1e-14)
        self.assertGreater(row["scalar_only_distance"], .01)
        self.assertLess(row["tensor_only_distance"], 1e-13)

    def test_packet_refinement(self):
        lower = phase_packet_example(.4, .2, 60)
        higher = phase_packet_example(.4, .2, 100)
        self.assertAlmostEqual(lower["scalar_only_distance"], higher["scalar_only_distance"], delta=1e-7)

    def test_weak_scalar_signal_coefficient(self):
        g = .002
        row = phase_packet_example(g, g, 60)
        self.assertAlmostEqual(row["scalar_only_distance"] / g**2,
                               4 * np.sqrt(3 + np.sqrt(3)), delta=.002)

    def test_explicit_quadrature_reader_and_moment(self):
        lower = quadrature_readout(nodes=100)
        higher = quadrature_readout(nodes=140)
        self.assertAlmostEqual(lower["total_variation"], higher["total_variation"], delta=1e-8)
        self.assertAlmostEqual(higher["plus_branch_third_moment"], higher["analytic_plus_third_moment"], delta=1e-13)
        self.assertGreater(higher["total_variation"], .01)
        self.assertLess(higher["total_variation"], phase_packet_example(.4, .2, 100)["scalar_only_distance"])
        for angle in (0., np.pi / 2):
            self.assertLess(quadrature_readout(angle=angle)["total_variation"], 1e-12)


if __name__ == "__main__":
    unittest.main()
