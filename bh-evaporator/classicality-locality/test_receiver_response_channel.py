import unittest

import numpy as np
from scipy.linalg import expm

from receiver_response_channel import (drude_kernels, drude_spectrum, meter_statistics,
                                        protocol, zero_static_readout_bound)


class ReceiverChannelTests(unittest.TestCase):
    def test_delayed_receiver_cannot_add_past_source_decoherence(self):
        omega, coupling, beta = .8, .6, 1.2
        t1, t2, source, receiver = .7, 1.1, .7, .4
        counterterm = coupling**2/omega**2
        symplectic = np.kron(np.eye(3), np.array([[0, 1], [-1, 0]]))
        evolution = np.eye(6)
        for duration, f, g in ((t1, source, 0), (t2, 0, receiver)):
            hessian = np.zeros((6, 6))
            hessian[2, 2], hessian[3, 3], hessian[5, 5] = omega**2, 1, 2
            port = np.array([f, 0, 0, 0, 0, g])
            hessian += counterterm*np.outer(port, port)
            hessian[2] -= coupling*port
            hessian[:, 2] -= coupling*port
            evolution = expm(duration*symplectic@hessian)@evolution
        covariance = np.diag([1/(2*omega*np.tanh(beta*omega/2)),
                              omega/(2*np.tanh(beta*omega/2)), .5, .5])
        actual_decoherence = 2*evolution[1, 2:]@covariance@evolution[1, 2:]
        expected_decoherence = (2*source**2*coupling**2/omega**3
                                *(1-np.cos(omega*t1))/np.tanh(beta*omega/2))
        self.assertAlmostEqual(actual_decoherence, expected_decoherence, places=13)
        forward_response = (source*receiver*coupling**2/omega**3
                            *(np.sin(omega*t1)+np.sin(omega*t2)-np.sin(omega*(t1+t2))))
        self.assertAlmostEqual(evolution[4, 0], -forward_response, places=13)
        self.assertAlmostEqual(evolution[1, 5], 0, places=13)

    def test_finite_oscillator_unitary_channel(self):
        omega, coupling = .8, .6
        duration, beta = 1.7, 1.2
        ports = np.array([.7, .3, -.4])
        susceptibility = coupling**2/omega**2*(duration-np.sin(omega*duration)/omega)
        thermal = coupling**2/omega**3*(1-np.cos(omega*duration))/np.tanh(beta*omega/2)
        for counterterm in (0, coupling**2/omega**2):
            response = (susceptibility-counterterm*duration)*np.outer(ports, ports)
            noise = thermal*np.outer(ports, ports)
            result = meter_statistics(response, noise, undo_local_shear=False)
            # Direct symplectic evolution of one oscillator and two physical meters.
            hessian = np.zeros((6, 6))
            hessian[0, 0], hessian[1, 1] = omega**2, 1
            hessian[0, [3, 5]] = -coupling*ports[1:]
            hessian[[3, 5], 0] = -coupling*ports[1:]
            hessian[np.ix_([3, 5], [3, 5])] = counterterm*np.outer(ports[1:], ports[1:])
            hessian[[3, 5], [3, 5]] += 2
            self.assertGreaterEqual(np.linalg.eigvalsh(hessian).min(), -1e-14)
            drive = np.zeros(6)
            drive[0] = -coupling*ports[0]
            drive[[3, 5]] = counterterm*ports[0]*ports[1:]
            symplectic = np.kron(np.eye(3), np.array([[0, 1], [-1, 0]]))
            generator = np.zeros((7, 7))
            generator[:6, :6] = symplectic@hessian
            generator[:6, 6] = symplectic@drive
            evolution = expm(duration*generator)
            # Undo the known free meter drift, retaining the body-mediated shear.
            evolution[[2, 4]] -= 2*duration*evolution[[3, 5]]
            covariance = .5*np.eye(6)
            covariance[0, 0] = 1/(2*omega*np.tanh(beta*omega/2))
            covariance[1, 1] = omega/(2*np.tanh(beta*omega/2))
            final = evolution[:6, :6]@covariance@evolution[:6, :6].T
            np.testing.assert_allclose(evolution[[2, 4], 6], result["mean"], atol=1e-13)
            np.testing.assert_allclose(final[np.ix_([2, 4], [2, 4])], result["covariance"], atol=1e-13)

    def test_counterterm_changes_response_not_noise(self):
        _, ports = protocol(32, .05)
        r0, n0 = drude_kernels(ports, .05)
        r1, n1 = drude_kernels(ports, .05, counterterm=1)
        np.testing.assert_allclose(n0, n1, atol=1e-14)
        np.testing.assert_allclose(r0-r1, .05*(ports@ports.T), atol=1e-13)
        self.assertAlmostEqual(drude_spectrum(np.array([0.]), beta=2)[0], 1)

    def test_quantum_noise_uncertainty_and_information_disturbance(self):
        _, ports = protocol(32, .05)
        for counterterm in (0, 1):
            response, noise = drude_kernels(ports, .05, counterterm=counterterm)
            self.assertGreater(np.linalg.eigvalsh(noise-.5j*(response-response.T)).min(), -1e-9)
            result = meter_statistics(response, noise)
            self.assertGreater(result["covariance_min_uncertainty"], -1e-9)
            self.assertLessEqual(result["pooled_distance_squared"]/8, result["total_decoherence"])
            self.assertLessEqual(result["quantum_displacement_metric"]/8, result["total_decoherence"])

    def test_time_step_convergence_and_channel_contrast(self):
        results = []
        for dt in (.1, .05, .025):
            _, ports = protocol(64, dt)
            results.append([meter_statistics(*drude_kernels(ports, dt, counterterm=c))
                            for c in (0, 1)])
        for coarse, fine in zip(results[0], results[1]):
            np.testing.assert_allclose(coarse["errors"], fine["errors"], atol=2e-6)
            self.assertAlmostEqual(coarse["baseline_decoherence"], fine["baseline_decoherence"], delta=.002)
        differences = np.diff([pair[0]["baseline_decoherence"] for pair in results])
        self.assertGreater(abs(differences[0]/differences[1]), 3.9)
        self.assertLess(results[-1][0]["errors"][0], .16)
        self.assertGreater(results[-1][1]["errors"][0], .49)

    def test_filter_independent_bound(self):
        bound = zero_static_readout_bound(1, 1, 4)
        self.assertAlmostEqual(bound["distance_squared"], np.pi**2/8)
        self.assertGreater(bound["minimum_gaussian_error"], .28)
        self.assertGreater(bound["minimum_quantum_error"], .24)
        for holding in (32, 128):
            _, ports = protocol(holding, .05)
            # Also expose the receivers to the switching transients.
            ports[1] = .3*ports[0]
            ports[2] = np.gradient(ports[0], .05)
            result = meter_statistics(*drude_kernels(ports, .05, counterterm=1))
            self.assertLess(result["pooled_distance_squared"], bound["distance_squared"])
            self.assertLess(result["quantum_displacement_metric"], bound["distance_squared"])


if __name__ == "__main__":
    unittest.main()
