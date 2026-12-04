import unittest

import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.sparse.linalg import eigsh

from multimode_resource_bound import (field_trace_distance_from_vacuum,
                                     rabi_hamiltonian, resource_bound,
                                     sine_pulse_isometries,
                                     vacuum_isometries)


class MultimodeResourceBoundTests(unittest.TestCase):
    def test_full_spin_uniform_isometry_bound(self):
        # The spectral norm controls all spin inputs, including a reference.
        for modes, energy, spin, time in ((1, .02, 1.3, .7),
                                           (2, .03, -1.1, 1.4),
                                           (3, .04, .9, 2.)):
            exact, free = vacuum_isometries(modes, 7, 1., spin, energy, time)
            result = resource_bound(modes, 1., spin, energy, time)
            self.assertLess(np.linalg.norm(exact-free, 2), result["vector_bound"])
            self.assertLessEqual(result["vector_bound"], result["simple_bound"])
            np.testing.assert_allclose(exact.conj().T @ exact, np.eye(2), atol=1e-11)

    def test_independent_dense_evolution(self):
        args = (2, 5, 1.2, .7, .06)
        exact, _ = vacuum_isometries(*args, .8)
        hamiltonian = rabi_hamiltonian(*args).toarray()
        np.testing.assert_allclose(hamiltonian, hamiltonian.conj().T, atol=1e-14)
        dense = expm(-.8j * hamiltonian)[:, [0, 25]]
        np.testing.assert_allclose(exact, dense, atol=1e-12)

    def test_reference_entangled_input_and_field_bound(self):
        exact, free = vacuum_isometries(2, 7, 1., 1.2, .02, 1.5)
        # A complex maximally entangled spin-reference state, axes S,F,R.
        coefficients = np.array([[1., 1j], [1j, 1.]]) / 2
        evolved = np.einsum("sfi,ir->sfr", exact.reshape(2, 49, 2), coefficients)
        reference = np.einsum("sfi,ir->sfr", free.reshape(2, 49, 2), coefficients)
        bound = resource_bound(2, 1., 1.2, .02, 1.5)
        self.assertLess(np.linalg.norm(evolved-reference), bound["vector_bound"])
        field_state = evolved.transpose(0, 2, 1).reshape(4, 49)
        self.assertLess(field_trace_distance_from_vacuum(field_state),
                        bound["field_trace_bound"])

    def test_fock_convergence_on_nontrivial_observable(self):
        results = []
        for cutoff in (5, 7, 9):
            exact, _ = vacuum_isometries(2, cutoff, 1., 1.1, .08, 2.1)
            state = (exact @ np.array([1., 1j]) / np.sqrt(2)).reshape(2, -1)
            results.append(field_trace_distance_from_vacuum(state))
        self.assertLess(abs(results[2]-results[1]), 1e-8)
        self.assertLess(abs(results[2]-results[1]), abs(results[1]-results[0]))
        self.assertGreater(results[2], .01)

    def test_qnd_conditional_overlap(self):
        modes, cutoff, energy, time = 3, 7, .04, 1.2
        exact, _ = vacuum_isometries(modes, cutoff, 1., 0., energy, time)
        branches = []
        for sign in (1, -1):
            spin = np.array([1., sign]) / np.sqrt(2)
            state = (exact @ spin).reshape(2, -1)
            branches.append(spin @ state)
        overlap = abs(np.vdot(*branches))
        n = np.arange(1, modes+1)
        expected = np.exp(-4*energy/modes*np.sum((1-np.cos(n*time))/n))
        self.assertAlmostEqual(overlap, expected, delta=1e-10)

    def test_preparation_energy_is_bounded_not_identified_with_S(self):
        hamiltonian = rabi_hamiltonian(2, 8, 1., 1.2, .08)
        ground = eigsh(hamiltonian, k=1, which="SA", return_eigenvectors=False)[0]
        self.assertGreaterEqual(ground, -.6-1e-10)
        for initial_spin_energy in (-.6, .6):
            preparation = .08 + initial_spin_energy - ground
            self.assertGreaterEqual(preparation, 0)
            self.assertLessEqual(preparation, .08+1.2)

    def test_fixed_energy_sequence_and_vanishing_coupling(self):
        values = [resource_bound(n, 1., 1., 1., 2.) for n in (10, 100, 1000, 10000)]
        self.assertTrue(all(a["vector_bound"] > b["vector_bound"]
                            for a, b in zip(values, values[1:])))
        self.assertLess(values[-1]["vector_bound"], .13)
        exact, free = vacuum_isometries(2, 3, 1., 1.2, 0., 2.)
        np.testing.assert_allclose(exact, free, atol=1e-12)

    def test_invalid_inputs(self):
        for args in ((0, 1., 1., 1., 1.), (1, 0., 1., 1., 1.),
                     (1, 1., 1., -1., 1.), (1, 1., np.nan, 1., 1.)):
            with self.assertRaises(ValueError):
                resource_bound(*args)

    def test_decoupled_pulse_full_spin_bound(self):
        for modes in (1, 2, 3):
            time, spin, energy = 1.5, 1.1, .03
            exact, free = sine_pulse_isometries(modes, 6, 1., spin, energy, time)
            a = resource_bound(modes, 1., spin, energy, time)["displacement_squared"]
            bound = (2+abs(spin)*time/2)*np.sqrt(a)
            self.assertLess(np.linalg.norm(exact-free, 2), bound)
            np.testing.assert_allclose(exact.conj().T @ exact, np.eye(2), atol=1e-10)

    def test_pulse_qnd_outgoing_coherent_overlap(self):
        time, modes, energy = 1.7, 2, .04
        exact, _ = sine_pulse_isometries(modes, 7, 1., 0., energy, time)
        branches = []
        for sign in (1, -1):
            spin = np.array([1., sign])/np.sqrt(2)
            branches.append(spin @ (exact @ spin).reshape(2, -1))
        displacement = 0.
        for n in range(1, modes+1):
            real = quad(lambda t: np.sin(np.pi*t/time)**2*np.cos(n*t), 0, time)[0]
            imag = quad(lambda t: np.sin(np.pi*t/time)**2*np.sin(n*t), 0, time)[0]
            displacement += energy/modes*n*(real**2+imag**2)
        self.assertAlmostEqual(abs(np.vdot(*branches)), np.exp(-2*displacement),
                               delta=1e-10)

    def test_pulse_integration_and_fock_convergence(self):
        values = []
        for cutoff, rtol in ((5, 1e-9), (7, 1e-10), (9, 1e-11)):
            exact, _ = sine_pulse_isometries(2, cutoff, 1., 1.2, .05, 2., rtol=rtol)
            state = (exact @ np.array([1., 1j])/np.sqrt(2)).reshape(2, -1)
            values.append(field_trace_distance_from_vacuum(state))
        self.assertLess(abs(values[-1]-values[-2]), 1e-8)
        self.assertGreater(values[-1], .01)


if __name__ == "__main__":
    unittest.main()
