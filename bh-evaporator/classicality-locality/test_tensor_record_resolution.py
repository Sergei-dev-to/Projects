import unittest

import numpy as np

from tensor_record_resolution import velocity_reader
from tensor_triad_record_gate import commuting_readout


class ResolutionTests(unittest.TestCase):
    def test_noisy_reader_is_weaker(self):
        ideal = commuting_readout([.2, 0], [.15, 0])['total_variation']
        noisy = velocity_reader(1.)['total_variation']
        self.assertGreater(noisy, 0)
        self.assertLess(noisy, ideal)

    def test_fixed_velocity_resolution_asymptote(self):
        predicted = 2/np.pi*np.sqrt(2/np.pi)*.03/.01
        actual = velocity_reader(100.)['total_variation']*100.**4
        self.assertAlmostEqual(actual, predicted, delta=2e-6)

    def test_threshold_resolution_scaling(self):
        coarse = velocity_reader(100., 0.)['total_variation']
        matched = velocity_reader(100., 2.)['total_variation']
        fine = velocity_reader(100., 3.)['total_variation']
        self.assertLess(coarse, 1e-7)
        self.assertGreater(matched, .3)
        self.assertGreater(fine, matched)
        self.assertAlmostEqual(matched, velocity_reader(1000., 2.)['total_variation'], delta=.001)


if __name__ == '__main__':
    unittest.main()
