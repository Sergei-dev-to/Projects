import unittest

import numpy as np
from numpy.testing import assert_allclose

from dynamical_pair_frame import analytic_poles
from shared_pair_backreaction import (
    X, Y, Z, dicke_embedding, environment, fragment_error,
    number_conserving_fragment, physical_rotation, shared_spectrum,
    symmetric_fragment,
)


class SharedPairBackreactionTests(unittest.TestCase):
    def test_no_bath_reduces_to_exact_physical_pair(self):
        for xi, a, d, omega in ((.3, .4, .7, .2), (0, 0, .01, .2)):
            result = shared_spectrum(0, 1, 1, omega, xi, a, d)
            poles, weights = analytic_poles(xi, a, d, omega)
            for power in range(5):
                assert_allclose(np.dot(result['weights'], result['energies']**power),
                                np.dot(weights, poles**power), atol=2e-14)

    def test_symmetric_reduction_against_explicit_tensor_trace(self):
        rng = np.random.default_rng(44)
        n, f = 6, 3
        psi = rng.normal(size=n+1)+1j*rng.normal(size=n+1)
        psi /= np.linalg.norm(psi)
        rho = np.outer(psi, psi.conj())
        full = (dicke_embedding(n) @ psi).reshape(2**f, 2**(n-f))
        reference = full @ full.conj().T
        small = symmetric_fragment(rho, n, f)
        embedding = dicke_embedding(f)
        assert_allclose(embedding @ small @ embedding.T, reference, atol=2e-15)

    def test_number_conserving_fragment_has_internal_relative_phase_record(self):
        xi, a, d, n = .3, .4, .7, 4
        e = np.hypot(xi, a)
        for sign in (-1, 1):
            w = physical_rotation(xi, a, sign)
            assert_allclose(w.conj().T @ (xi*Z+a*X) @ w, e*Z, atol=2e-15)
            assert_allclose(w.conj().T @ (sign*Y) @ w, X, atol=2e-15)
        # Independent static conditional product states, then a physical N twirl.
        for sign in (-1, 1):
            _, vectors = np.linalg.eigh(e*Z+sign*d*X)
            single = vectors[:, 0]
            full = np.kron(np.kron(single, single), np.kron(single, single))
            embedding = dicke_embedding(n)
            psi = embedding.T @ full
            got = number_conserving_fragment(np.outer(psi, psi.conj()), n, 1, xi, a)
            plus = physical_rotation(xi, a, 1) @ single
            minus = physical_rotation(xi, a, -1) @ single
            physical = np.kron(plus, minus)
            expected = np.outer(physical, physical.conj())
            number = np.array([4, 2, 2, 0])
            expected *= number[:, None] == number[None, :]
            assert_allclose(got, expected, atol=2e-15)
            assert_allclose(got @ np.diag(number), np.diag(number) @ got, atol=2e-15)
            self.assertGreater(abs(got[1, 2].imag), .1)

    def test_full_physical_fock_spectrum_with_two_bath_modes(self):
        # Each local factor is an actual two-fermion Fock space, not a qubit.
        low = np.array([[0, 1], [0, 0]])
        r, l = np.kron(low, np.eye(2)), np.kron(Z, low)
        pair = r.conj().T @ l.conj().T
        number = r.conj().T @ r+l.conj().T @ l
        parity = np.diag([1, -1, -1, 1])
        def place(op, k):
            out = np.array([[1]])
            for j in range(3):
                out = np.kron(out, op if j == k else np.eye(4))
            return out
        h = .2*np.kron(X, np.eye(64)).astype(complex)
        for k, (xi, a, d) in enumerate(((0, 1, 1), (0, 1, -1), (.03, .02, .01))):
            normal = xi*(number-np.eye(4))+a*(pair+pair.conj().T)
            h += np.kron(np.eye(2), place(normal, k))
            h += np.kron(Z, place(1j*d*(pair.conj().T-pair), k))
        c = np.kron(np.eye(2), np.kron(np.kron(parity, parity), r))
        energies, vectors = np.linalg.eigh(h)
        ground = vectors[:, 0]
        weights = abs(vectors.conj().T @ c @ ground)**2 \
            + abs(vectors.conj().T @ c.conj().T @ ground)**2
        result = shared_spectrum(2, 1, 1, .2, .03, .02, .01)
        assert_allclose(energies[0], result['even_ground_energy'], atol=1e-14)
        for power in range(5):
            assert_allclose(np.dot(weights, (energies-energies[0])**power),
                            np.dot(result['weights'], result['energies']**power),
                            atol=1e-12)

    def test_shared_modes_restore_a_spectral_window_and_carry_records(self):
        result = shared_spectrum(64, 1, 1, .2, 0, 0, .01)
        assert_allclose(result['priors'], [.5, .5], atol=1e-10)
        assert_allclose(result['weights'].sum(), 1, atol=2e-14)
        pole = result['energies'][result['weights'] > 1e-9].min()
        self.assertGreater(pole/.01, .99998)
        self.assertLess(pole/.01, 1)
        self.assertGreater(result['weights'][result['energies'] < .1].sum(), .999999)
        # Eight disjoint fragments, each containing four blocks of each sign.
        self.assertLess(fragment_error(result, 64, 4, 0, 1), .006)
        empty = shared_spectrum(0, 1, 1, .2, 0, 0, .01)
        self.assertLess(empty['energies'].min()/.01, .025)

    def test_overlap_substitution_misses_virtual_correction(self):
        n, d, omega = 64, .01, .2
        result = shared_spectrum(n, 1, 1, omega, 0, 0, d)
        effective = omega*2**(-n/2)
        naive = np.hypot(effective, d)-effective
        pole = result['energies'][result['weights'] > 1e-9].min()
        self.assertGreater((naive-pole)/d, 1e-5)

    def test_concentrated_overlap_control_is_not_public_records(self):
        static_energy = 64*np.sqrt(2)
        overlap = 2**(-32)
        radius = static_energy/2
        energy = radius*np.sqrt(overlap)
        coupling = radius*np.sqrt(1-overlap)
        assert_allclose(2*np.hypot(energy, coupling), static_energy)
        assert_allclose((energy/np.hypot(energy, coupling))**2, overlap)
        result = shared_spectrum(2, energy, coupling, .2, 0, 0, .01)
        pole = result['energies'][result['weights'] > 1e-9].min()
        self.assertGreater(pole/.01, .99999)
        # This includes both bath blocks and all their number-conserving observables.
        self.assertGreater(fragment_error(result, 2, 1, 0, energy), .4999)


if __name__ == '__main__':
    unittest.main()
