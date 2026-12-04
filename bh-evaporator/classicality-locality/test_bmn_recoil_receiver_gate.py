import unittest

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import block_diag, eigvalsh
from scipy.special import gammaln
import sympy as sp

from bmn_nonlinear_source_vertex import coherent_record_screen, kerr_quadrature_data
from bmn_orbit_source_gate import su2_generators
from bmn_quantum_receiver_gate import orbital_chi, resonant_g
from bmn_recoil_receiver_gate import (
    center_rotation, kerr_center_occupation, physical_counter_quadrature,
    projected_plane_coordinates, recoil_receiver_bounds, transverse_probe_projector,
)
from bmn_source_pair_vertex import radial_pair_normal_form_g


def loss_isometry_state(occupation, phase, eta, size=60):
    """Explicit beam splitter output for Kerr input and a vacuum second port."""
    k, l = np.indices((size, size))
    n = k+l
    return np.exp((n*np.log(occupation)-occupation-gammaln(k+1)-gammaln(l+1)
                   + k*np.log(eta)+l*np.log(1-eta))/2-1j*phase*n*n)*(-1.)**l


def hermitian_basis(n):
    basis = []
    for i in range(n):
        matrix = np.zeros((n, n), complex)
        matrix[i, i] = 1.
        basis.append(matrix)
        for j in range(i):
            real, imag = np.zeros_like(matrix), np.zeros_like(matrix)
            real[i, j] = real[j, i] = 1/np.sqrt(2)
            imag[i, j], imag[j, i] = 1j/np.sqrt(2), -1j/np.sqrt(2)
            basis.extend((real, imag))
    return basis


class RecoilReceiverGateTests(unittest.TestCase):
    def test_exact_reduced_mass_action_and_canonical_rotation(self):
        s, c, r, dc, dr, w = sp.symbols('s c r dc dr w', positive=True)
        eta = s/(s+1)
        xp, xs = c+eta*r, c-r/(s+1)
        vp, vs = dc+eta*dr, dc-dr/(s+1)
        original = (vp**2+s*vs**2-w*w*(xp*xp+s*xs*xs))/2
        separated = (s+1)*(dc*dc-w*w*c*c)/2+eta*(dr*dr-w*w*r*r)/2
        self.assertEqual(sp.simplify(original-separated), 0)
        for mass in (2, 4, 100):
            rotation = center_rotation(mass)
            assert_allclose(rotation @ rotation.T, np.eye(2), atol=2e-16)

    def test_matrix_center_shift_leaves_interactions_unchanged(self):
        rng = np.random.default_rng(41)
        matrices = []
        for _ in range(9):
            matrix = rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4))
            matrices.append((matrix+matrix.conj().T)/2)
        shifted = list(matrices)
        shifted[3] = matrices[3]+.7*np.eye(4)
        for i in range(9):
            for j in range(9):
                assert_allclose(shifted[i] @ shifted[j]-shifted[j] @ shifted[i],
                                matrices[i] @ matrices[j]-matrices[j] @ matrices[i], atol=5e-15)
        center = np.trace(matrices[3])/4
        traceless = matrices[3]-center*np.eye(4)
        assert_allclose(np.trace(matrices[3] @ matrices[3]),
                        4*center*center+np.trace(traceless @ traceless), atol=1e-14)

    def test_beam_splitter_probe_moments_and_recoil(self):
        b, phase, eta, theta = 4., .037, .8, .4
        state = loss_isometry_state(b, phase, eta)
        rho = state @ state.conj().T
        source_rho = state.T @ state.conj()
        lowering = np.diag(np.sqrt(np.arange(1, len(rho))), 1)
        q = (np.exp(-1j*theta)*lowering+np.exp(1j*theta)*lowering.T)/np.sqrt(2)
        mean, base, anomalous = kerr_quadrature_data(b, phase)
        expected_mean = np.sqrt(eta)*np.sqrt(2)*np.real(np.exp(-1j*theta)*mean)
        expected_variance = eta*(base+np.real(np.exp(-2j*theta)*anomalous))+(1-eta)/2
        actual_mean = np.trace(rho @ q).real
        assert_allclose(actual_mean, expected_mean, atol=1e-13)
        assert_allclose(np.trace(rho @ q @ q).real-actual_mean**2, expected_variance, atol=1e-13)
        displacement = np.sqrt((1-eta)*b)
        displaced_source_number = (np.trace(source_rho @ lowering.T @ lowering).real
                                   + 2*displacement*np.trace(source_rho @ lowering).real
                                   + displacement**2)
        assert_allclose(displaced_source_number, kerr_center_occupation(b, phase, 1-eta), atol=1e-13)
        self.assertEqual(kerr_center_occupation(b, 0., 1-eta), 0.)

    def test_loss_does_not_increase_branch_trace_distance(self):
        states = [loss_isometry_state(3., phase, .7) for phase in (.02, .08)]
        rhos = [state @ state.conj().T for state in states]
        output_distance = np.sum(abs(eigvalsh(rhos[0]-rhos[1])))/2
        n = np.arange(150)
        probabilities = np.exp(n*np.log(3.)-3.-gammaln(n+1))
        overlap = np.sum(probabilities*np.exp(-1j*.06*n*n))
        input_distance = np.sqrt(1-abs(overlap)**2)
        self.assertLess(output_distance, input_distance)

    def test_finite_mass_normal_form_symbols(self):
        eta, r, epsilon, c = 2/3, 12., .8, 6.
        a, b = eta*r*r/6, eta*epsilon**2/6
        source = .02*np.sqrt(c/6)
        single = 2*eta**2.5*resonant_g(a, c, a)*source*np.sqrt(a)*b**1.5
        pair = 2*eta**2.5*radial_pair_normal_form_g(a, a)*source**2*a*b
        assert_allclose(single, -35*c*.02*epsilon**3/(288*r**8), rtol=1e-14)
        assert_allclose(pair, 35*c*.02**2*epsilon**2/(576*r**7), rtol=1e-14)
        c7, c9 = 1., -.2
        chi = orbital_chi(a, c7*eta**1.5, c9*eta**2.5, a)
        assert_allclose(chi*b*b, -(c7/r**7+c9/r**9)*epsilon**4, rtol=1e-14)

    def test_carrier_center_bound_against_number_sum(self):
        a, b, loss, c7, c9, floor = 50., 3., .2, 1., -.2, 45.
        time = .03/(abs(orbital_chi(a, c7, c9, floor))*b)
        n = np.arange(200)
        probabilities = np.exp(n*np.log(a)-a-gammaln(n+1))
        differences = orbital_chi(n+1, c7, c9, floor)-orbital_chi(n, c7, c9, floor)
        actual = 2*loss*a*np.sum(probabilities*(1-np.cos(time*(b*b+b)*differences)))
        lipschitz = 756*c7/(6*floor)**4.5+972*abs(c9)/(6*floor)**5.5
        bound = loss*a*(time*(b*b+b)*lipschitz)**2
        self.assertGreater(actual, 0.)
        self.assertLess(actual, bound)

    def test_same_projector_for_source_branches_and_gauge_covariance(self):
        s = 4
        rng = np.random.default_rng(73)
        unitary, _ = np.linalg.qr(rng.normal(size=(s+1, s+1))+1j*rng.normal(size=(s+1, s+1)))
        for partition in ((4,), (2, 2)):
            generators = [su2_generators(n) for n in partition]
            so3 = [block_diag(*[js[i]/3 for js in generators], np.zeros((1, 1))) for i in range(3)]
            projector = transverse_probe_projector(so3, s*s/1000)
            coordinates = [np.diag([xs]*s+[xp]) for xs, xp in ((.2, 3.), (-.1, .7))]
            momenta = [np.diag([ps/s]*s+[pp]) for ps, pp in ((.3, .8), (.1, -.4))]
            actual = projected_plane_coordinates(projector, coordinates, momenta)
            assert_allclose(actual['probe_position'], [3., .7])
            assert_allclose(actual['source_position'], [.2, -.1])
            assert_allclose(actual['source_momentum'], [.3, .1])
            transform = lambda x: unitary @ x @ unitary.conj().T
            rotated_projector = transverse_probe_projector([transform(x) for x in so3], s*s/1000)
            assert_allclose(rotated_projector, transform(projector), atol=2e-15)
            rotated = projected_plane_coordinates(rotated_projector,
                                                   [transform(x) for x in coordinates],
                                                   [transform(p) for p in momenta])
            for key in actual:
                assert_allclose(rotated[key], actual[key], atol=3e-15)

    def test_projected_transverse_canonical_gram_matrix(self):
        rng = np.random.default_rng(29)
        vector = rng.normal(size=5)+1j*rng.normal(size=5)
        vector /= np.linalg.norm(vector)
        projector = np.outer(vector, vector.conj())
        complement = np.eye(5)-projector
        basis = hermitian_basis(5)
        probe = np.array([np.trace(projector @ t).real for t in basis])
        source = np.array([np.trace(complement @ t).real for t in basis])
        assert_allclose([[probe @ probe, probe @ source],
                         [(source/4) @ probe, (source/4) @ source]], np.eye(2), atol=5e-16)

    def test_physical_quadrature_matches_circular_annihilator(self):
        x, p, omega = np.array([1.2, -.7]), np.array([.3, .5]), 1/6
        linear = np.sqrt(omega/2)*x+1j*p/np.sqrt(2*omega)
        counter = (linear[0]+1j*linear[1])/np.sqrt(2)
        for phase in (0., .7, 2.):
            assert_allclose(physical_counter_quadrature(x, p, phase),
                            np.sqrt(2)*np.real(np.exp(-1j*phase)*counter), atol=5e-16)

    def test_recoil_changes_source_disturbance_not_the_large_rank_window(self):
        small = recoil_receiver_bounds(100000)
        large = recoil_receiver_bounds(100000000)
        self.assertGreater(min(small['source_counter_center_reference_occupations']), .7)
        self.assertLess(large['physical_receiver_error_bound'], .01)
        self.assertLess(max(large['included_source_vacuum_escape_bounds']), .005)
        for rank, data in ((100000, small), (100000000, large)):
            prior = coherent_record_screen(rank)
            assert_allclose(data['time'], prior['time'], rtol=1e-14)
            assert_allclose(data['chi']*data['reduced_mass']**2, prior['chi'], rtol=1e-14)
        assert_allclose(large['source_counter_center_reference_occupations']*1000,
                        small['source_counter_center_reference_occupations'], rtol=2e-4)


if __name__ == '__main__':
    unittest.main()
