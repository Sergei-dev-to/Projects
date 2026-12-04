import unittest
import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import solve_ivp
from fuzzy_sphere_direct_records import model, evaluate, complement_coherence_bound
from fuzzy_sphere_physical_modes import gradient
from fuzzy_sphere_receiver_admission import block_smearing


class DirectRecordTests(unittest.TestCase):
    def test_canonical_receivers_initial_matching_and_common_unitarity(self):
        m = model()
        for time in (0., .6, 1.):
            result = evaluate(m, time)
            self.assertAlmostEqual(result['source_squared_fidelity'], result['evolved_squared_fidelity'], places=13)
            self.assertLess(result['joint']['canonical_error'], 1e-12)
            if time == 0:
                assert_allclose(result['joint']['means'], 0., atol=1e-12)
                self.assertAlmostEqual(result['joint']['label_q_error'], .5)

    def test_complement_coherence_against_product_coherent_states(self):
        covariance = np.eye(4)/2
        mean = np.asarray([.4, .7, -.2, .3])
        b = np.asarray([[1., 0., 0., 0.], [0., 0., 1., 0.]])
        expected = np.exp(-mean[1]**2-mean[3]**2)
        self.assertAlmostEqual(complement_coherence_bound(covariance, mean, b), expected)
        self.assertAlmostEqual(complement_coherence_bound(covariance, mean, np.diag([3., 1/3]) @ b), expected)

    def test_cat_phase_bound_against_explicit_reduced_states(self):
        from scipy.special import gammaln
        cutoff, alpha, beta = 32, 1.4, 1.8
        numbers = np.arange(cutoff)
        def coherent(value):
            state = np.exp(-value**2/2-gammaln(numbers+1)/2)*value**numbers
            return state/np.linalg.norm(state)
        plus = np.kron(coherent(alpha), coherent(beta))
        minus = np.kron(coherent(-alpha), coherent(-beta))
        c = float(plus @ minus)
        reduced = []
        for sign in (1, -1):
            state = ((plus+sign*minus)/np.sqrt(2*(1+sign*c))).reshape(cutoff, cutoff)
            reduced.append(state @ state.T)
        exact_distance = np.sum(abs(np.linalg.eigvalsh(reduced[0]-reduced[1])))/2
        mean = np.asarray([np.sqrt(2)*alpha, np.sqrt(2)*beta, 0., 0.])
        b = np.asarray([[1., 0., 0., 0.], [0., 0., 1., 0.]])
        coherence = complement_coherence_bound(np.eye(4)/2, mean, b)
        self.assertLessEqual(exact_distance, (coherence+c)/(1-c*c)+1e-12)
        self.assertGreater(exact_distance, .9*coherence)

    def test_joint_error_uses_correlations(self):
        result = evaluate(model(), 1., 32.)
        self.assertLess(result['joint']['label_q_error'], result['singles'][0]['label_q_error'])
        self.assertGreater(abs(result['q_correlation'][0][1]), 1e-4)
        self.assertLess(result['singles'][0]['label_q_error'], .03)
        self.assertLess(result['singles'][0]['cat_phase_guessing_advantage_upper_bound'], 1e-3)

    def test_direct_response_against_native_classical_evolution(self):
        m = model()
        x0, n, time = m['background'], m['n'], .6
        strain = np.zeros_like(x0)
        strain[2] = block_smearing(x0[2], m['source'])
        step = 1e-3
        values = []
        for sign in (-1, 1):
            initial = np.asarray([x0+np.expm1(sign*step)*strain, np.zeros_like(x0)])
            def rhs(t, flat):
                x, velocity = flat.reshape(2, 3, n, n)
                return np.asarray([velocity, -gradient(x, 1.)]).ravel()
            sol = solve_ivp(rhs, (0., time), initial.ravel(), rtol=1e-12, atol=1e-14, method='DOP853')
            self.assertTrue(sol.success)
            x = sol.y[:, -1].reshape(2, 3, n, n)[0]
            a = block_smearing(x[2], m['receivers'][0])
            values.append(np.trace(a @ a).real/2)
        numerical = (values[1]-values[0])/(2*step)
        linear = m['receiver_map'][0, :len(m['omega'])] @ (np.cos(m['omega']*time)*m['source_vector'])
        self.assertAlmostEqual(numerical, linear, places=6)


if __name__ == '__main__':
    unittest.main()
