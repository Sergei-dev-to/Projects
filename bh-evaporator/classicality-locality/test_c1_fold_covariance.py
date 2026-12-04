import unittest

import numpy as np
from numpy.testing import assert_allclose

from c1_fold_covariance import (bessel_g, connected, correlation, current, mode_g,
                                quadrature_covariance, covariance_trace_bound,
                                spatially_averaged_noise, fine_resolution_excess_limit)


class FoldCovarianceTests(unittest.TestCase):
    def test_projector_and_particle_number(self):
        c = correlation(30, 0.2, 1.7)
        assert_allclose(c @ c, c, atol=2e-14)
        self.assertAlmostEqual(np.trace(c).real, 31)

    def test_independent_bessel_and_cutoff(self):
        for harmonic in (1, 2):
            for time in (0, 0.5, 1.5, 3):
                low = correlation(40, 0.2, time, harmonic=harmonic)
                high = correlation(55, 0.2, time, harmonic=harmonic)
                for p in (1, 3, 7):
                    expected, tail = bessel_g(p, time, 0.2, harmonic=harmonic)
                    self.assertLess(tail, 1e-15)
                    self.assertAlmostEqual(mode_g(low, p), expected, delta=2e-10)
                    self.assertAlmostEqual(mode_g(high, p), expected, delta=2e-10)

    def test_full_covariance_not_diagonal(self):
        c = correlation(45, 0.1, 1.5)
        cov = quadrature_covariance(c, [1, 2, 3], 0.1)
        self.assertGreaterEqual(np.linalg.eigvalsh(cov)[0], -1e-12)
        self.assertGreater(np.max(np.abs(cov - np.diag(np.diag(cov)))), 1e-4)
        for i, p in enumerate((1, 2, 3)):
            expected = 0.01 * (2 * bessel_g(p, 1.5, 0.1)[0] + p)
            self.assertAlmostEqual(cov[2*i, 2*i] + cov[2*i+1, 2*i+1], expected, delta=2e-11)

    def test_wick_trace_against_explicit_two_fermions(self):
        rng = np.random.default_rng(81)
        orbitals, _ = np.linalg.qr(rng.normal(size=(4, 2)) + 1j*rng.normal(size=(4, 2)))
        c = orbitals @ orbitals.conj().T
        basis = [state for state in range(16) if state.bit_count() == 2]
        state = np.array([np.linalg.det(orbitals[[i for i in range(4) if mask >> i & 1], :]) for mask in basis])
        lookup = {mask: i for i, mask in enumerate(basis)}
        def lift(a):
            result = np.zeros((6, 6), complex)
            for column, mask in enumerate(basis):
                for j in range(4):
                    if not mask >> j & 1:
                        continue
                    removed = mask ^ (1 << j)
                    sign = (-1)**((mask & ((1 << j)-1)).bit_count())
                    for i in range(4):
                        if removed >> i & 1:
                            continue
                        final = removed | (1 << i)
                        factor = sign * (-1)**((removed & ((1 << i)-1)).bit_count())
                        result[lookup[final], column] += factor * a[i, j]
            return result
        a, b = current(4, 1), current(4, -2)
        aa, bb = lift(a), lift(b)
        direct = np.vdot(state, aa @ bb @ state) - np.vdot(state, aa @ state)*np.vdot(state, bb @ state)
        assert_allclose(connected(c, a, b), direct, atol=1e-14)


    def test_full_covariance_bound_before_and_after_fold(self):
        for time in (0.5, 1.0, 1.5, 3.0):
            c = correlation(55, 0.1, time)
            cov = quadrature_covariance(c, [1, 2, 4], 0.1)
            bound = covariance_trace_bound([1, 2, 4], time, 0.1)
            self.assertLessEqual(np.trace(cov), bound + 1e-10)
            self.assertLessEqual(np.linalg.eigvalsh(cov)[-1], bound + 1e-10)
        for p in (1, 5, 30):
            for time in (0.5, 1.5, 3):
                self.assertLessEqual(bessel_g(p, time, 0.01)[0], 0.5*p*time + 1e-12)

    def test_resolution_limit_against_exact_bessel_sum(self):
        for t in (0.5, 1.0):
            value, _ = fine_resolution_excess_limit(t)
            self.assertEqual(value, 0)
        value, error = fine_resolution_excess_limit(1.5)
        self.assertLess(error, 1e-9)
        errors = []
        for h in (0.025, 0.0125, 0.00625):
            exact = spatially_averaged_noise(1.5, h, h, int(8/h)+40)
            errors.append(abs(exact["excess"] - value))
        self.assertGreater(errors[0], errors[1])
        self.assertGreater(errors[1], errors[2])
        self.assertLess(errors[2], 4e-5)

    def test_same_readout_survives_folding_cutoff_check(self):
        estimates = []
        for cutoff in (150, 180):
            data = []
            for sign in (-1, 1):
                c = correlation(cutoff, 0.025, 1.5, amplitude=sign*0.5)
                lower = current(len(c), 1)
                q = 0.025*(lower+lower.conj().T)/np.sqrt(2)
                mean = np.trace(c @ q).real
                variance = connected(c, q, q).real
                self.assertGreater(sign*mean, 0.52)
                data.append((mean, variance))
            error_bound = sum(v/m**2 for m, v in data)/2
            self.assertLess(error_bound, 0.0012)
            estimates.append(data)
        assert_allclose(estimates[0], estimates[1], atol=3e-12)

    def test_spatial_average_with_full_cross_covariance(self):
        modes = np.arange(1, 5)
        hbar, time, resolution = 0.1, 1.5, 0.3
        c = correlation(55, hbar, time)
        cov = quadrature_covariance(c, modes, hbar)
        angles = np.arange(32) * (2 * np.pi / 32)
        measured = []
        for angle in angles:
            w = np.exp(-0.5*(resolution*modes)**2)
            coeff = np.column_stack([np.sqrt(2)*w*np.cos(modes*angle),
                                     -np.sqrt(2)*w*np.sin(modes*angle)]).ravel()
            measured.append(coeff @ cov @ coeff)
        predicted = spatially_averaged_noise(time, hbar, resolution, 4)
        self.assertAlmostEqual(np.mean(measured), predicted["total"], delta=2e-10)
        self.assertGreater(np.ptp(measured), 1e-4)


if __name__ == "__main__":
    unittest.main()
