import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import toeplitz

from chiral_fluid_records import FermionFluid, classical_harmonics
from chiral_local_readouts import current_moments, local_filter, local_readouts


class ChiralLocalReadoutTests(unittest.TestCase):
    def test_support_source_rejection_and_normalization(self):
        filters = [local_filter(c, target="classical_difference")
                   for c in np.arange(3)*2*np.pi/3]
        for f in filters:
            displacement = (f["x"]-f["center"]+np.pi) % (2*np.pi)-np.pi
            assert_allclose(f["values"][abs(displacement) >= f["half_width"]], 0)
            assert_allclose(np.mean(f["values"]**2), 1, atol=1e-13)
            self.assertLess(f["source_leakage"], 1e-12)
        for i in range(3):
            for j in range(i):
                assert_allclose(filters[i]["values"]*filters[j]["values"], 0)
                n = np.arange(1, 4096)
                # Central current commutator vanishes for disjoint supports.
                commutator = 2j*np.imag(np.sum(n*filters[i]["fourier"][n]
                                               *np.conj(filters[j]["fourier"][n])))
                self.assertLess(abs(commutator), 1e-12)

    def test_toeplitz_moments_against_dense_wick_contraction(self):
        fluid = FermionFluid(35)
        c = fluid.state(6, .02)
        f = local_filter(.4)
        q = toeplitz(f["fourier"][:len(c)])
        vacuum = np.diag(fluid.momenta <= 0)
        mean = np.trace((c-vacuum) @ q).real
        variance = np.trace(c @ q @ (np.eye(len(c))-c) @ q).real
        assert_allclose(current_moments(c, f["fourier"]), (mean, variance), atol=2e-12)

    def test_initial_branch_null_and_vacuum_noise(self):
        fluid = FermionFluid(80)
        first, second = fluid.state(12), fluid.state(6)
        f = local_filter(1.3)
        n = np.arange(1, len(f["fourier"])//2)
        variance = np.dot(n, abs(f["fourier"][n])**2)
        for c in (first, second):
            mean, actual = current_moments(c, f["fourier"])
            assert_allclose(mean, 0, atol=2e-10)
            assert_allclose(actual, variance, atol=2e-9)
        # Fundamental phase rotation cannot evade the two-component null.
        phase = np.exp(-.7j*fluid.momenta)
        translated = phase[:, None]*first*phase.conj()[None, :]
        assert_allclose(current_moments(translated, f["fourier"]),
                        current_moments(first, f["fourier"]), atol=2e-10)

    def test_spatial_means_against_moving_classical_profile(self):
        n = np.arange(1, 97)
        errors = []
        for amplitude in (50, 100):
            fluid = FermionFluid(3*amplitude+40)
            time = .2/amplitude
            first, second = fluid.state(amplitude, time), fluid.state(amplitude/2, time)
            beta = classical_harmonics(amplitude, time, 96)-classical_harmonics(amplitude/2, time, 96)
            differences = []
            for center in np.arange(3)*2*np.pi/3:
                f = local_filter(center, target="classical_difference")
                mean = current_moments(first, f["fourier"])[0]-current_moments(second, f["fourier"])[0]
                reference = 2*np.real(np.dot(np.sqrt(n)*beta, np.conj(f["fourier"][n])))
                differences.append(abs(mean-reference)/amplitude)
            errors.append(max(differences))
        self.assertLess(errors[1], 1e-5)
        self.assertLess(errors[1], errors[0]/3)

    def test_band_and_filter_grid_refinement(self):
        first = local_readouts()
        second = local_readouts(half_band=420, samples=16384)
        self.assertEqual(first["maximum_support_overlap"], 0)
        for a, b in zip(first["readouts"], second["readouts"]):
            for key in ("first_mean", "second_mean", "first_variance", "second_variance"):
                assert_allclose(a[key], b[key], atol=2e-9)
            self.assertGreater(a["error_upper_bound"], .1)
        self.assertLess(first["readouts"][1]["error_upper_bound"], .15)

    def test_constant_rejection_is_optional_extra_constraint(self):
        ordinary = local_filter(.4)
        extra = local_filter(.4, reject_constant=True)
        self.assertGreater(abs(ordinary["constant_component"]), 1e-3)
        self.assertLess(abs(extra["constant_component"]), 1e-11)
        self.assertLess(extra["source_leakage"], 1e-11)


if __name__ == "__main__":
    unittest.main()
