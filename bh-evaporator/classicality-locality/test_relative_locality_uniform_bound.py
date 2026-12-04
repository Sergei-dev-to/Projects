"""Checks of the conditional finite-window bound and its distinct preparation."""
from dataclasses import replace
import json
import math
import unittest

import numpy as np

from relative_locality_rigidity import HartreeModel
from relative_locality_uniform_bound import (
    UniformBound, bound_from_model, circuit_alpha, example_report, prepare_unitary_circuit,
    volume_bound,
)


class UniformBoundTests(unittest.TestCase):
    def setUp(self):
        self.bound = UniformBound(1e-4, .001, 12., .5, 2, .5, .5,
                                  coupling=.2, quartic=.1, source_norm=.3)

    def test_constants_and_log_bound(self):
        b = self.bound
        self.assertAlmostEqual(b.K, 16 * .2 * .5**4)
        self.assertAlmostEqual(b.yT, b.y0 * math.exp(16 * b.K * b.time))
        self.assertAlmostEqual(b.A, (1 - b.yT)**-.5)
        self.assertAlmostEqual(b.Cmix, 8 * b.A + 16 * b.A**2)
        self.assertAlmostEqual(b.B, 8 * .3 * b.Cmix * .5**4 * b.V**2)
        exact = .2 * b.C0 * math.exp(b.B * b.time - b.beta * 3)
        self.assertAlmostEqual(b.response_bound(.2, 3), exact)
        self.assertAlmostEqual(b.trace_distance_bound(.2, 3), min(1., exact / 2))

    def test_comparison_saturates_differential_identity(self):
        b, step = self.bound, 1e-7
        earlier, later = replace(b, time=b.time-step), replace(b, time=b.time+step)
        derivative = (later.jT - earlier.jT) / (2 * step)
        self.assertAlmostEqual(derivative, 16 * b.jT * (b.K + b.jT), places=10)
        derivative_integral = (later.integrated_j - earlier.integrated_j) / (2 * step)
        self.assertAlmostEqual(derivative_integral, b.jT, places=10)
        self.assertAlmostEqual(b.jT, b.K * math.expm1(16 * (b.alpha + b.integrated_j)))

    def test_domain_and_zero_cases(self):
        b = self.bound
        critical = -b.log_y0 / (16 * b.K)
        self.assertGreater(replace(b, time=.999 * critical).A, 1)
        with self.assertRaises(ValueError):
            replace(b, time=1.001 * critical)
        zero = replace(b, alpha=0., time=1e6)
        self.assertEqual(zero.jT, 0.)
        self.assertEqual(zero.A, 1.)
        self.assertEqual(zero.log_response_bound(0., 2), -math.inf)
        self.assertEqual(replace(b, coupling=0., time=1e6).jT, 0.)

    def test_validation_and_volume_growth(self):
        for changes in ({"time": -1}, {"alpha": math.nan}, {"beta": 3},
                        {"mu": 0}, {"max_degree": 2.5}, {"qnorm": -1},
                        {"source_norm": complex(1)}, {"quartic": math.inf}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                replace(self.bound, **changes)
        self.assertEqual(volume_bound(0, .1), 1.)
        self.assertAlmostEqual(volume_bound(1, .1), 1 + math.exp(-.1))
        with self.assertRaises(ValueError):
            volume_bound(3, math.log(2))
        self.assertTrue(math.isfinite(volume_bound(3, math.log(2) + 1e-6)))

    def test_log_report_does_not_overflow_or_claim_nonvacuity(self):
        b = replace(self.bound, alpha=0., time=200.)
        self.assertGreater(b.log_response_bound(.2, 1), 709)
        self.assertEqual(b.response_bound(.2, 1), math.inf)
        self.assertEqual(b.trace_distance_bound(.2, 1), 1.)
        self.assertTrue(math.isfinite(b.report(.2, 1)["log_response_bound"]))
        self.assertEqual(b.response_bound(0., 1), 0.)

    def test_matching_layer_budget_not_extensive(self):
        one = [[(0, 1, .2)]]
        wide = [[(0, 1, .2), (2, 3, -.1), (4, 5, .15)]]
        self.assertEqual(circuit_alpha(one, 2., 3., 1., 2),
                         circuit_alpha(wide, 2., 3., 1., 6))
        layers = [wide[0], [(1, 2, .3), (3, 4, .25)]]
        self.assertAlmostEqual(circuit_alpha(layers, 2., 3., 1., 6), .5 * 6 * math.e)

    def test_gate_validation(self):
        model = HartreeModel(3, 3)
        for layers in ([[(0, 1, .1), (1, 2, .1)]], [[(0, 0, .1)]],
                       [[(0, 3, .1)]], [[(0, 1, math.nan)]], [[(0, 1, 1j)]],
                       [[(.5, 1, .1)]]):
            with self.subTest(layers=layers), self.assertRaises(ValueError):
                prepare_unitary_circuit(model, layers)
        with self.assertRaises(ValueError):
            prepare_unitary_circuit(model, [], theta=math.inf)
        with self.assertRaises(ValueError):
            prepare_unitary_circuit(model, [], source=3)

    def test_gate_norm_parity_and_matching_order(self):
        model = HartreeModel(4, 3)
        layer = [(0, 1, .12), (2, 3, -.08)]
        state = prepare_unitary_circuit(model, [layer], theta=.3)
        reversed_state = prepare_unitary_circuit(model, [list(reversed(layer))], theta=.3)
        self.assertLess(np.linalg.norm(state - reversed_state), 1e-13)
        self.assertAlmostEqual(np.linalg.norm(state), 1.)
        parity = np.array([(-1)**sum(np.unravel_index(i, (3,) * 4))
                           for i in range(model.dimension)])
        self.assertLess(np.linalg.norm((parity-1) * state), 1e-13)

    def test_cut_autonomy_and_non_gaussian_evolution(self):
        model = HartreeModel(3, 6, non_gaussian=.2)
        layers = [[(0, 1, .04)]]
        states = [model.evolve(prepare_unitary_circuit(model, layers, theta=angle), .05)
                  for angle in (0., .2)]
        values = [model.moments(state)[0][model.diagonal] for state in states]
        self.assertLess(abs(values[1][2] - values[0][2]), 1e-10)
        cumulant = np.vdot(states[0], model.fourth[2] @ states[0]).real - 3 * values[0][2]**2
        self.assertGreater(abs(cumulant), 1e-4)

    def test_model_norms_guards_and_small_response(self):
        model = HartreeModel(2, 3, non_gaussian=.2)
        layers = [[(0, 1, 1e-6)]]
        bound = bound_from_model(model, layers, 1e-5, 6., .4, 1)
        self.assertAlmostEqual(bound.qnorm, math.sqrt(1.5))
        self.assertAlmostEqual(bound.pnorm, math.sqrt(1.5))
        self.assertAlmostEqual(bound.source_norm, .75)
        final = [model.evolve(prepare_unitary_circuit(model, layers, theta=angle), bound.time)
                 for angle in (0., .01)]
        response = abs(model.moments(final[1])[0][-1] - model.moments(final[0])[0][-1])
        self.assertLessEqual(response / bound.qnorm**2, bound.response_bound(.01, 1))
        with self.assertRaises(ValueError):
            bound_from_model(model, layers, 0., 6., .4, 0)
        model.density = 1e-20
        with self.assertRaises(ValueError):
            bound_from_model(model, layers, 0., 6., .4, 1)

    def test_modified_model_cannot_reuse_native_certificate(self):
        from relative_locality_square_model import SquareHartreeModel
        model = SquareHartreeModel(2, 3)
        with self.assertRaisesRegex(ValueError, "modified subclasses"):
            bound_from_model(model, [[(0, 1, 1e-6)]], 1e-5, 6., .4, 1)

    def test_reproducible_example_reports_scope_and_nonvacuity(self):
        report = example_report()
        json.dumps(report, allow_nan=False)
        self.assertEqual(report["parameters"]["depth"], 2)
        self.assertEqual(report["parameters"]["max_gate_angle_per_layer"], 1e-8)
        self.assertEqual([row["distance"] for row in report["responses"]], [1, 4, 8])
        self.assertEqual(report["responses"][0]["trace_distance_bound"], 1.)
        self.assertLess(report["responses"][1]["trace_distance_bound"], 1.)
        self.assertLess(report["responses"][2]["trace_distance_bound"],
                        report["responses"][1]["trace_distance_bound"])
        old = report["earlier_parameter_comparison"]
        self.assertFalse(old["comparison_domain_available"])
        self.assertGreater(old["log_yT_lower_bound_over_mu_positive"], 0.)


if __name__ == "__main__":
    unittest.main()
