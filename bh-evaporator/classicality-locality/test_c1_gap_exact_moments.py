import itertools
import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.special import gammaln

from c1_gap_exact_moments import (
    coherent_moments, exact_pulse_readout, initial_receiver_slope, native_fermion_sector,
)
from scipy.stats import poisson
from c1_gap_records import gap_energies


class ExactGapMomentTests(unittest.TestCase):
    def test_prefix_sums_match_dense_full_mode_formula(self):
        rng = np.random.default_rng(148)
        beta = rng.normal(size=31)+1j*rng.normal(size=31)
        m = abs(beta)**2
        count, t = 13, .8
        k = np.arange(1, len(beta)+1)
        b = np.minimum.outer(k[:count], k)/len(beta)
        e = np.expm1(-1j*t*b)
        freq = k[:count]-k[:count]*(k[:count]-2)/(2*len(beta))
        first = beta[:count]*np.exp(-1j*t*freq+e @ m)
        aa = np.outer(first, first)*np.expm1((e*m) @ e.T-1j*t*b[:, :count])
        normal = np.outer(first.conj(), first)*np.expm1((e.conj()*m) @ e.T)
        actual = coherent_moments(beta, t, count)
        for a, target in zip(actual, (first, aa, normal)):
            assert_allclose(a, target, atol=2e-13)

    def test_against_explicit_fock_evolution(self):
        beta = np.array([.3+.2j, -.2+.4j, .1-.3j])
        cutoff = 10
        states = np.array(list(itertools.product(range(cutoff), repeat=3)))
        occupations = states.reshape((cutoff,)*3+(3,))
        b = np.minimum.outer(np.arange(1, 4), np.arange(1, 4))/3
        linear = np.arange(1, 4)-np.arange(1, 4)*np.arange(3)/6
        energies = states @ linear+np.einsum("bi,ij,bj->b", states, b, states)/2
        coefficients = np.exp(-np.sum(abs(beta)**2)/2+np.sum(
            states*np.log(beta)-gammaln(states+1)/2, axis=1))
        def annihilate(v, axis):
            out = np.zeros_like(v)
            lo = [slice(None)]*3
            hi = [slice(None)]*3
            lo[axis], hi[axis] = slice(0, -1), slice(1, None)
            out[tuple(lo)] = v[tuple(hi)]*np.sqrt(occupations[tuple(hi)][..., axis])
            return out
        for t in (0., .13, 1.7):
            psi = (coefficients*np.exp(-1j*t*energies)).reshape((cutoff,)*3)
            self.assertAlmostEqual(np.vdot(psi, psi).real, 1., delta=1e-12)
            lowered = [annihilate(psi, i) for i in range(3)]
            first_direct = np.array([np.vdot(psi, v) for v in lowered])
            aa_direct = np.array([[np.vdot(psi, annihilate(v, i))
                                   for v in lowered] for i in range(3)])
            normal_direct = np.array([[np.vdot(u, v) for v in lowered]
                                      for u in lowered])
            first, aa, normal = coherent_moments(beta, t)
            assert_allclose(first, first_direct, atol=2e-11)
            assert_allclose(aa, aa_direct-np.outer(first_direct, first_direct), atol=2e-11)
            assert_allclose(normal, normal_direct-np.outer(first_direct.conj(), first_direct), atol=2e-11)

    def test_initial_exterior_and_vacuum_variance(self):
        r = exact_pulse_readout(n=512, amplitude=20., t=0., mode_cutoff=512)
        self.assertAlmostEqual(r["exact_mean_truncated"], 0., delta=1e-12)
        self.assertAlmostEqual(r["exact_variance_truncated"], r["ideal_variance"], delta=1e-12)
        self.assertEqual(r["omitted_quadrature_norm_upper"], 0.)

    def test_parity_and_covariance_positivity(self):
        beta = np.array([1j, .2-.3j, -.7])
        a, aa, normal = coherent_moments(beta, .7)
        other = coherent_moments(-beta, .7)
        assert_allclose(other[0], -a)
        assert_allclose(other[1], aa)
        assert_allclose(other[2], normal)
        for weights in (np.array([1., 2., 3.]), np.array([.5, -2., .3])):
            variance = weights @ weights+2*np.real(weights @ (aa+normal) @ weights)
            self.assertGreater(variance, 0.)

    def test_readout_tail_bound_and_cutoff_convergence(self):
        a = exact_pulse_readout(n=1024, amplitude=32., mode_cutoff=128)
        b = exact_pulse_readout(n=1024, amplitude=32., mode_cutoff=256)
        self.assertLess(abs(a["exact_mean_truncated"]-b["exact_mean_truncated"]),
                        a["omitted_quadrature_norm_upper"]+1e-12)
        self.assertLess(abs(np.sqrt(a["exact_variance_truncated"])
                            -np.sqrt(b["exact_variance_truncated"])),
                        a["omitted_quadrature_norm_upper"]+1e-12)
        self.assertLess(b["omitted_quadrature_norm_upper"], a["omitted_quadrature_norm_upper"])

    def test_initial_response_matches_exact_time_derivative(self):
        n, amplitude, t = 1024, 32., 1e-5
        slope = initial_receiver_slope(n, amplitude)
        r = exact_pulse_readout(n, amplitude, t=t, mode_cutoff=n)
        self.assertAlmostEqual(r["exact_mean_truncated"]/t, slope["exact_slope"], delta=1e-7)
        larger = initial_receiver_slope(n*4, amplitude*2)
        self.assertAlmostEqual(slope["interaction_slope"]/amplitude,
                               larger["interaction_slope"]/(amplitude*2), delta=2e-6)

    def test_records_before_vacuum_cone_with_full_dynamics(self):
        r = exact_pulse_readout(n=1048576, amplitude=1024., t=.2, mode_cutoff=512)
        self.assertLess(r["t"], .3)
        self.assertLess(abs(r["ideal_mean"]), 1e-8)
        self.assertGreater(r["exact_mean_lower"], 27.)
        self.assertGreater(r["exact_variance_truncated"], 0.)
        self.assertLess(r["joint_sign_error_upper"], .001570)

    def test_native_fermion_sector_by_gap_enumeration(self):
        beta = np.array([.3+.2j, -.2+.4j, .1-.3j])
        count, energy = 0., 0.
        for r in itertools.product(range(10), repeat=3):
            prob = np.prod(poisson.pmf(r, abs(beta)**2))
            e = gap_energies(r)
            excited = np.sum(e["levels"] > 3)
            self.assertLessEqual(excited**2, np.dot(np.arange(1, 4), r))
            count += prob*excited
            energy += prob*e["exact"]/9
        actual = native_fermion_sector(beta)
        self.assertAlmostEqual(actual["mean_excited_fermions"], count, delta=1e-12)
        self.assertAlmostEqual(actual["mean_excitation_energy"], energy, delta=1e-12)
        self.assertEqual(actual, native_fermion_sector(-beta))


if __name__ == "__main__":
    unittest.main()
