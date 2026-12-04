import unittest

import numpy as np

from record_geometry_gate import pure_reduced
from wilson_record_causality import (
    charge_probability, fanned_record_vectors, record_unitaries, witness,
)


class WilsonRecordCausalityTests(unittest.TestCase):
    def test_record_maps_have_unitary_extensions(self):
        for overlap in (0, .2, .8, 1):
            unitaries = record_unitaries(overlap)
            for unitary in unitaries:
                np.testing.assert_allclose(unitary.T @ unitary, np.eye(3), atol=1e-14)
            self.assertAlmostEqual(unitaries[1, :, 0] @ unitaries[2, :, 0], overlap)

    def test_direct_outputs_reproduce_source_and_weak_limits(self):
        for overlap in (0, .2, .8, 1):
            for copies in (1, 2, 3):
                result = witness(overlap, copies)
                self.assertAlmostEqual(result["charge_probabilities"][0], 0)
                self.assertAlmostEqual(result["signal"], (1-overlap**copies)/2)
                difference = result["bob_states"][1]-result["bob_states"][0]
                self.assertAlmostEqual(np.abs(np.linalg.eigvalsh(difference)).sum()/2,
                                       result["signal"])

    def test_actual_record_helstrom_measurement_and_error_relation(self):
        for overlap in (.1, .5, .9):
            u = record_unitaries(overlap)
            left, right = u[1, :, 0], u[2, :, 0]
            delta = np.outer(left, left)-np.outer(right, right)
            values, vectors = np.linalg.eigh(delta)
            effect = vectors[:, values > 0] @ vectors[:, values > 0].T
            success = .5*(left @ effect @ left+right @ (np.eye(3)-effect) @ right)
            result = witness(overlap)
            self.assertAlmostEqual(1-success, result["record_error"])
            e = result["record_error"]
            self.assertAlmostEqual(result["signal"], .5-np.sqrt(e*(1-e)))

    def test_repeated_independent_source_interactions_amplify_signal(self):
        signals = [witness(.9, copies)["signal"] for copies in (1, 2, 3, 4)]
        self.assertTrue(all(a < b for a, b in zip(signals, signals[1:])))

    def test_fanout_preserves_overlap_disturbance_and_each_readout_error(self):
        for overlap in (.1, .5, .9):
            initial = record_unitaries(overlap)[:, :, 0]
            for copies in (2, 3, 4):
                records = fanned_record_vectors(overlap, copies)
                np.testing.assert_allclose(records @ records.T,
                                           initial @ initial.T, atol=1e-14)
                self.assertAlmostEqual(charge_probability(
                    [.5, .5], records[1:] @ records[1:].T),
                    witness(overlap)["signal"])
                for fragment in range(copies):
                    states = [pure_reduced(v, (3,)*copies, (fragment,))
                              for v in records[1:]]
                    distance = np.abs(np.linalg.eigvalsh(states[0]-states[1])).sum()/2
                    self.assertAlmostEqual((1-distance)/2,
                                           witness(overlap)["record_error"])

    def test_general_class_weights_against_direct_reduction(self):
        # Three transpositions of S3: products have character 2 on equal
        # transpositions and -1 otherwise in its two-dimensional irrep.
        for overlap in (0, .3, 1):
            records = np.array([[1., 0.], [overlap, np.sqrt(1-overlap**2)]])
            state = np.zeros((3, 3, 2))
            for a in range(3):
                for b in range(3):
                    state[a, b] = records[int(a != b)]/3
            bob = pure_reduced(state, state.shape, (1,))
            uncharged = np.ones(3)/np.sqrt(3)
            direct = 1-uncharged @ bob @ uncharged
            self.assertAlmostEqual(direct, charge_probability([1/3, 2/3], records @ records.T))
            self.assertAlmostEqual(direct, 4*(1-overlap)/9)

    def test_midpoint_bound_is_tight_for_the_two_bob_outputs_only(self):
        result = witness(.4)
        rho0, rho1 = result["bob_states"]
        common = (rho0+rho1)/2
        for rho in (rho0, rho1):
            distance = np.abs(np.linalg.eigvalsh(rho-common)).sum()/2
            self.assertAlmostEqual(distance, result["causal_approximation_error_lower"])
        # This does not construct a full causal channel on arbitrary inputs.

    def test_invalid_inputs(self):
        for overlap in (-.1, 1.1, np.nan):
            with self.assertRaises(ValueError):
                witness(overlap)
        with self.assertRaises(ValueError):
            witness(.5, 0)
        with self.assertRaises(ValueError):
            charge_probability([.5, .5], [[1, 2], [2, 1]])


if __name__ == "__main__":
    unittest.main()
