import unittest

import numpy as np

from matrix_quantum_radius import evolve, grid_and_packet, kinetic, momentum


class QuantumRadiusTests(unittest.TestCase):
    def test_discrete_operators_and_plane_wave(self):
        count, spacing, wave_number = 64, 0.1, 0.7
        p = momentum(count, spacing).toarray()
        t = kinetic(count, spacing, 2).toarray()
        np.testing.assert_allclose(p, p.conj().T, atol=1e-13)
        np.testing.assert_allclose(t, t.conj().T, atol=1e-13)
        wave = np.exp(1j * wave_number * spacing * np.arange(count))
        np.testing.assert_allclose((p @ wave)[3:-3], wave_number * wave[3:-3], atol=1e-9)
        np.testing.assert_allclose((t @ wave)[3:-3], wave_number**2 / 4 * wave[3:-3], atol=1e-10)

    def test_packet_and_invalid_parameters(self):
        grid, spacing, packet = grid_and_packet(16, 1, 160)
        self.assertGreater(spacing, 0)
        self.assertAlmostEqual(np.sum(packet**2), 1)
        self.assertAlmostEqual(grid @ packet**2, 16, places=6)
        with self.assertRaises(ValueError):
            grid_and_packet(16, 0, 160)
        with self.assertRaises(ValueError):
            evolve(model="unknown")

    def test_fixed_and_moving_basis_agreement(self):
        moving = evolve(16, points=160, fraction=0.85, model="moving")
        fixed = evolve(16, points=160, fraction=0.85, model="full", cutoff=10)
        self.assertAlmostEqual(moving["pair_transfer_probability"],
                               fixed["pair_transfer_probability"], delta=1e-8)
        self.assertAlmostEqual(moving["mean_radius"], fixed["mean_radius"], delta=1e-5)
        self.assertLess(moving["edge_probability"], 1e-8)
        self.assertLess(fixed["norm_error"], 1e-10)
        self.assertLess(fixed["relative_energy_error"], 1e-10)

    def test_projected_no_coupling_and_geometric_exchange(self):
        absent = evolve(16, points=120, model="projected", interaction=False, geometric=False)
        geometric = evolve(16, points=120, model="projected", interaction=False)
        quartic = evolve(16, points=120, model="projected", geometric=False)
        self.assertEqual(absent["pair_transfer_probability"], 0)
        self.assertGreater(geometric["pair_transfer_probability"], 1e-6)
        self.assertAlmostEqual(geometric["pair_transfer_probability"],
                               quartic["pair_transfer_probability"], places=12)


if __name__ == "__main__":
    unittest.main()
