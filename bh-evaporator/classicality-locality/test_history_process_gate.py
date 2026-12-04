import unittest

import numpy as np

from history_process_gate import class_operator, choi, fixed_order_process, ils_two_time, swap


class HistoryProcessTests(unittest.TestCase):
    def test_one_time_strong_positivity_is_not_ils_positivity(self):
        rng = np.random.default_rng(130)
        projectors = []
        for _ in range(8):
            v = rng.normal(size=2)+1j*rng.normal(size=2)
            v /= np.linalg.norm(v)
            projectors.append(np.outer(v, v.conj()))
        x = swap(2)/2
        gram = np.array([[np.trace(a@b)/2 for b in projectors] for a in projectors])
        self.assertGreater(np.linalg.eigvalsh(gram).min(), -1e-14)
        self.assertAlmostEqual(np.linalg.eigvalsh(x).min(), -.5)
        for a in projectors:
            for b in projectors:
                self.assertAlmostEqual(np.trace(x@np.kron(a, b)), np.trace(a@b)/2)

    def test_two_time_tracial_representation(self):
        rho = np.array([[.7, .1j], [-.1j, .3]])
        x = ils_two_time(rho)
        rng = np.random.default_rng(92)
        for _ in range(12):
            vectors = [rng.normal(size=2)+1j*rng.normal(size=2) for j in range(4)]
            p, q, r, s = [np.outer(v, v.conj())/np.vdot(v, v) for v in vectors]
            np.testing.assert_allclose(class_operator(np.kron(p, q)), q@p, atol=1e-14)
            self.assertAlmostEqual(np.trace(x@np.kron(np.kron(p, q), np.kron(r, s))),
                                   np.trace(q@p@rho@r@s))
        self.assertGreater(np.linalg.norm(x-x.conj().T), 1.)
        self.assertAlmostEqual(np.trace(x), 1.)

    def test_correct_process_for_complex_instruments(self):
        rho = np.array([[.7, .1j], [-.1j, .3]])
        w = fixed_order_process(rho)
        a = np.array([[1, 1j], [1j, 1]])/np.sqrt(2)
        b = np.array([[1, 0], [0, 0]])
        probability = np.trace(w@np.kron(choi([a]).T, choi([b]).T))
        direct = np.trace(b@a@rho@a.conj().T@b.conj().T)
        self.assertAlmostEqual(probability, direct)
        self.assertGreater(np.linalg.eigvalsh(w).min(), -1e-14)
        self.assertAlmostEqual(np.trace(w), 4.)

    def test_correct_process_channel_normalization(self):
        rho = np.eye(2)/2
        damping = [np.diag([1., np.sqrt(.7)]), np.array([[0, np.sqrt(.3)], [0, 0]])]
        reset = [np.array([[1., 0], [0, 0]]), np.array([[0, 1.], [0, 0]])]
        probability = np.trace(fixed_order_process(rho)@np.kron(choi(damping).T, choi(reset).T))
        self.assertAlmostEqual(probability, 1.)


if __name__ == '__main__':
    unittest.main()
