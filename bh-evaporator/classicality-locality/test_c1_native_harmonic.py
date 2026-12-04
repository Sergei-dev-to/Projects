import itertools
import unittest
from collections import defaultdict

import numpy as np
from scipy.integrate import quad
from scipy.special import gammaln

from c1_gap_records import gap_energies, pulse_profile, bump
from c1_native_harmonic import (
    GapShiftMoments, native_cosine_moments, shift_sum, native_initial_current_linear,
)


def fermion_hop(state, direction):
    result = defaultdict(complex)
    for filling, amplitude in state.items():
        occupied = set(filling)
        for old in filling:
            new = old+direction
            if new < 1 or new in occupied:
                continue
            other = tuple(sorted((occupied-{old}) | {new}))
            result[other] += amplitude
    return result


def inner(a, b):
    return sum(np.conj(value)*b.get(key, 0) for key, value in a.items())


class NativeHarmonicTests(unittest.TestCase):
    def test_one_step_gap_identity_against_fermion_fillings(self):
        for n in (1, 2, 3, 4):
            for r in itertools.product(range(3), repeat=n):
                filling = tuple(gap_energies(r)["levels"])
                direct = fermion_hop({filling: 1}, 1)
                mapped = defaultdict(complex)
                for j in range(n):
                    target = list(r)
                    if j and target[j-1] == 0:
                        continue
                    target[j] += 1
                    if j:
                        target[j-1] -= 1
                    mapped[tuple(gap_energies(target)["levels"])] += 1
                self.assertEqual(direct, mapped)

    def test_native_position_integral(self):
        for m in range(1, 6):
            for n in range(1, 6):
                value = quad(lambda x: 2/np.pi*np.sin(m*x)*np.cos(x)*np.sin(n*x),
                             0, np.pi, epsabs=1e-13)[0]
                self.assertAlmostEqual(value, .5*(abs(m-n) == 1), delta=1e-12)

    def test_full_unitary_moments_against_native_fermion_state(self):
        beta = np.array([.3+.4j, 0, -.2+.3j, 0])
        n = len(beta)
        for t in (0., .2, 1.3):
            state = {}
            for r0, r2 in itertools.product(range(14), repeat=2):
                r = np.array([r0, 0, r2, 0])
                e = gap_energies(r)
                coefficient = np.exp(-np.sum(abs(beta)**2)/2
                    +r0*np.log(beta[0])+r2*np.log(beta[2])
                    -np.sum(gammaln(r+1))/2-1j*t*e["exact"]/n)
                state[tuple(e["levels"])] = coefficient
            forward, backward = fermion_hop(state, 1), fermion_hop(state, -1)
            first = inner(state, forward)
            second = inner(backward, forward)
            variance = ((inner(forward, forward)+inner(backward, backward)+2*second.real)/4
                        -first.real**2).real
            result = native_cosine_moments(beta, t, pair_cutoff=n)
            self.assertAlmostEqual(abs(result["shift_mean"]-first), 0., delta=1e-11)
            self.assertAlmostEqual(abs(result["shift_second_moment"]-second), 0., delta=1e-11)
            self.assertAlmostEqual(result["variance"], variance, delta=1e-11)

    def test_unit_shift_bounds_and_vacuum(self):
        for mean in (.001, .3, 10., 10000.):
            value, error = shift_sum(mean, 1, 0, 0.)
            self.assertLessEqual(abs(value), np.sqrt(-np.expm1(-mean))+2e-10)
            self.assertLess(error, 1e-20)
        vacuum = native_cosine_moments(np.zeros(4), .7)
        self.assertEqual(vacuum["mean"], 0.)
        self.assertEqual(vacuum["variance"], .25)
        self.assertEqual(GapShiftMoments([0]).expectation({}, {}, 1), (1, 0))

    def test_parity_and_pair_tail_bound(self):
        beta = np.array([3j, 0, -2j, 0, 1j, 0, -.5j, 0])
        a = native_cosine_moments(beta, .8, pair_cutoff=3)
        b = native_cosine_moments(beta, .8, pair_cutoff=8)
        self.assertLessEqual(abs(a["variance"]-b["variance"]), a["variance_tail_error"]+1e-12)
        other = native_cosine_moments(-beta, .8, pair_cutoff=8)
        self.assertAlmostEqual(other["mean"], -b["mean"], delta=1e-12)
        self.assertAlmostEqual(other["variance"], b["variance"], delta=1e-12)

    def test_initial_current_wronskian_and_exterior_support(self):
        beta = np.array([.3j, 0, -.2j, 0])
        center, radius = .9, .15
        normalization = quad(lambda x: float(bump(x, center, radius)),
                             center-radius, center+radius)[0]
        total = 0.
        for k in (1, 3):
            hole, particle = 4-k+1, 5
            direct = quad(lambda x: float(bump(x, center, radius))/normalization
                *2/np.pi*(np.sin(hole*x)*particle*np.cos(particle*x)
                          -np.sin(particle*x)*hole*np.cos(hole*x)),
                center-radius, center+radius, epsabs=1e-12)[0]
            total += beta[k-1].imag*(-1)**(k-1)*direct/4
        actual = native_initial_current_linear(beta, center, radius)
        self.assertAlmostEqual(actual["current_response"], total, delta=1e-11)
        pulse = pulse_profile(4096, 1.)
        coarse = native_initial_current_linear(pulse["beta"], mode_cutoff=128)
        fine = native_initial_current_linear(pulse["beta"], mode_cutoff=512)
        self.assertLess(abs(coarse["current_response"]-fine["current_response"]),
                        coarse["source_mode_tail_upper"]+1e-11)
        self.assertLess(fine["support"][1], np.pi/2-.2)
        self.assertGreater(abs(fine["current_response"]), .01)


if __name__ == "__main__":
    unittest.main()
