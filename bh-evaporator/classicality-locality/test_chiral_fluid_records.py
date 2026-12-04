import unittest

import numpy as np
from numpy.testing import assert_allclose

from chiral_fluid_records import (
    BosonFluid, FermionFluid, cantelli_error, classical_harmonics, classical_probe_response,
    occupations, oscillator_moments,
    preparation_cutoff_bound,
)


class ChiralFluidTests(unittest.TestCase):
    def test_ordered_vertex_against_tensor_oscillators(self):
        fluid = BosonFluid(3, 6)
        dimensions = [7, 4, 3]
        lowering = []
        for mode in range(3):
            operator = np.array([[1.]])
            for n, dimension in enumerate(dimensions):
                factor = (np.diag(np.sqrt(np.arange(1, dimension)), 1)
                          if n == mode else np.eye(dimension))
                operator = np.kron(operator, factor)
            lowering.append(operator)
        h = np.zeros((84, 84))
        for r, s in ((1, 1), (1, 2), (2, 1)):
            term = np.sqrt(r*s*(r+s))*lowering[r+s-1].T @ lowering[r-1] @ lowering[s-1]
            h += term+term.T
        indices = [np.ravel_multi_index(state, dimensions) for state in fluid.basis]
        assert_allclose(fluid.hamiltonian.toarray(), h[np.ix_(indices, indices)], atol=1e-13)

    def test_momentum_sectors_and_fermion_spectrum(self):
        fluid = BosonFluid(7, 7)
        rows, columns = fluid.hamiltonian.nonzero()
        assert_allclose(fluid.momenta[rows], fluid.momenta[columns])
        for p in range(1, 8):
            select = np.flatnonzero(fluid.momenta == p)
            spectrum = np.linalg.eigvalsh(fluid.hamiltonian[select][:, select].toarray())
            expected = []
            for occupation in occupations(p, p):
                partition = [n for n in range(p, 0, -1) for _ in range(occupation[n-1])]
                expected.append(sum(part*(part-2*i+1) for i, part in enumerate(partition, 1)))
            assert_allclose(spectrum, sorted(expected), atol=1e-12)

    def test_cat_linearity_and_overlap(self):
        fluid = BosonFluid(6, 18)
        first, _ = fluid.coherent(1.5)
        second, _ = fluid.coherent(.7)
        initial = np.column_stack([first, second, (first+second)/np.linalg.norm(first+second)])
        final = fluid.evolve(initial, .09)
        assert_allclose(final.conj().T @ final, initial.conj().T @ initial, atol=1e-12)
        assert_allclose(final[:, 2], (final[:, 0]+final[:, 1])/np.linalg.norm(first+second), atol=1e-12)
        cross = fluid.reduced(first, 1, second)
        assert_allclose(np.linalg.svd(cross, compute_uv=False).sum(), 1, atol=1e-12)
        for mode in (2, 3, 4):
            assert_allclose(fluid.reduced(first, mode), fluid.reduced(second, mode), atol=1e-12)

    def test_boson_and_fermion_moments(self):
        bosons = BosonFluid(18, 18)
        first, tail = bosons.coherent(1.2)
        self.assertLess(tail, 1e-14)
        time = .12
        final = bosons.evolve(first, time)
        fermions = FermionFluid(35)
        projector = fermions.state(1.2, time)
        for mode in (1, 2, 3, 5):
            phase = -(mode-1)*np.pi/2
            a = oscillator_moments(bosons.reduced(final, mode), phase)
            b = fermions.moments(projector, mode, phase)
            assert_allclose(a, b, atol=2e-10)

    def test_fermion_projector_and_initial_noise(self):
        fluid = FermionFluid(60)
        projector = fluid.state(8)
        assert_allclose(projector @ projector, projector, atol=3e-13)
        assert_allclose(np.trace(projector), 61, atol=1e-11)
        self.assertLess(abs(fluid.boundary_defect(projector, 8)), 1e-11)
        for mode in (1, 2, 4, 8):
            mean, _, variance = fluid.moments(projector, mode)
            assert_allclose(mean, 8 if mode == 1 else 0, atol=2e-11)
            assert_allclose(variance, .5, atol=2e-11)

    def test_moving_classical_profile_limit(self):
        tau = .6
        errors = []
        for amplitude in (5, 15):
            fluid = FermionFluid(int(3*amplitude+35))
            time = tau/(4*amplitude)
            projector = fluid.state(amplitude, time)
            means = np.array([fluid.moments(projector, n)[0] for n in range(1, 5)])
            reference = classical_harmonics(amplitude, time, 4)
            errors.append(np.linalg.norm(means-reference)/amplitude)
        self.assertLess(errors[1], errors[0]/5)
        self.assertLess(errors[1], 2e-4)

    def test_cantelli_bound(self):
        self.assertEqual(cantelli_error(0, .5, 0, .5), .5)
        assert_allclose(cantelli_error(3, .5, -3, .5), .5/9.5)

    def test_quantum_probe_follows_moving_characteristics(self):
        tau, probe, outputs = .6, 6, 16
        target = classical_probe_response(tau, probe, outputs)
        errors = []
        for amplitude in (20, 60):
            fluid = FermionFluid(int(3*amplitude+40))
            actual = fluid.probe_response(amplitude, tau/(4*amplitude), probe, outputs)
            errors.append(np.linalg.norm(actual-target)/np.linalg.norm(target))
            initial = fluid.probe_response(amplitude, 0, probe, outputs)
            assert_allclose(initial, np.eye(outputs)[probe-1], atol=2e-11)
        self.assertLess(errors[1], errors[0]/5)
        self.assertLess(errors[1], .006)

    def test_record_bounds_survive_band_enlargement(self):
        from chiral_fluid_records import fermion_readouts
        first = fermion_readouts(100, half_band=340)
        second = fermion_readouts(100, half_band=420)
        for row, check in zip(first["readouts"], second["readouts"]):
            assert_allclose(row["error_upper_bound"], check["error_upper_bound"], atol=3e-12)
        for row in first["readouts"][1:4]:
            self.assertLess(row["error_upper_bound"], .05)

    def test_exported_information_not_source_distortion(self):
        fluid = BosonFluid(8, 22)
        first, _ = fluid.coherent(1.5)
        second, _ = fluid.coherent(.75)
        final = fluid.evolve(np.column_stack([first, second]), .12)
        cross = fluid.reduced(final[:, 0], 1, final[:, 1])
        visibility = np.linalg.svd(cross, compute_uv=False).sum()
        self.assertLess(visibility, .995)
        # Source-only common unitaries cannot change this trace norm.
        phases = np.exp(1j*np.arange(len(cross))**2*.23)
        changed = phases[:, None]*cross*phases.conj()[None, :]
        assert_allclose(np.linalg.svd(changed, compute_uv=False).sum(), visibility, atol=1e-12)

    def test_chiral_boundary_and_momentum_controls(self):
        fluid = FermionFluid(100)
        first = fluid.state(20)
        later = fluid.state(20, .01)
        vacuum = np.array(fluid.momenta <= 0, float)
        excess = np.dot(fluid.momenta, first.diagonal().real-vacuum)
        assert_allclose(excess, 400, atol=3e-10)
        assert_allclose(first.diagonal(), later.diagonal(), atol=1e-13)
        for n, m in ((2, 3), (2, 4), (3, 4)):
            self.assertLess(fluid.commutator_rms(later, n, m), 1e-10)

    def test_source_state_cutoff(self):
        fluids = [BosonFluid(7, p) for p in (18, 24)]
        outputs = []
        tails = []
        for fluid in fluids:
            state, tail = fluid.coherent(1.5)
            outputs.append(fluid.reduced(fluid.evolve(state, .1), 3))
            tails.append(tail)
        larger = np.zeros_like(outputs[1])
        larger[:len(outputs[0]), :len(outputs[0])] = outputs[0]
        distance = .5*np.sum(abs(np.linalg.eigvalsh(larger-outputs[1])))
        self.assertLess(distance, np.sqrt(tails[0])+np.sqrt(tails[1]))

    def test_preparation_bound_against_slater_overlap(self):
        a, small_band, large_band = 2, 10, 30
        small = FermionFluid(small_band).state(a)
        large = FermionFluid(large_band).state(a)
        embedded = np.zeros_like(large)
        offset = large_band-small_band
        embedded[:offset, :offset] = np.eye(offset)
        embedded[offset:offset+len(small), offset:offset+len(small)] = small
        values, vectors = np.linalg.eigh(large)
        occupied = vectors[:, values > .5]
        overlap_squared = np.linalg.det(occupied.conj().T @ embedded @ occupied).real
        trace_distance = np.sqrt(max(0, 1-overlap_squared))
        upper = preparation_cutoff_bound(a, small_band)+preparation_cutoff_bound(a, large_band)
        self.assertLess(trace_distance, upper)
        self.assertLess(preparation_cutoff_bound(100, 340), 9e-33)

    def test_probe_difference_in_record_production_interval(self):
        fluid = FermionFluid(340)
        responses = []
        for a in (100, 50):
            response = fluid.probe_response(a, .002, 6, 20)
            target = classical_probe_response(4*a*.002, 6, 20)
            self.assertLess(np.linalg.norm(response-target)/np.linalg.norm(target), .0031)
            responses.append(response)
        self.assertGreater(np.linalg.norm(responses[0]-responses[1])/np.linalg.norm(responses[0]), 1.5)


if __name__ == "__main__":
    unittest.main()
