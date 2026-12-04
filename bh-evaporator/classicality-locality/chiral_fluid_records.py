"""Unitary chiral-fluid controls in bosonic and fermionic representations.

Frequency/current-mode access is not spatially redundant public access.
The finite fermion band must be checked against its chiral-edge limit.
"""

from functools import lru_cache
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import expm_multiply
from scipy.special import gammaln, jv
from scipy.stats import poisson


@lru_cache(maxsize=None)
def occupations(momentum, modes):
    if modes == 1:
        return ((momentum,),)
    return tuple(rest+(last,) for last in range(momentum//modes+1)
                 for rest in occupations(momentum-modes*last, modes-1))


class BosonFluid:
    """Conserved-P cutoff; evolution introduces no P-boundary leakage."""

    def __init__(self, modes, max_momentum):
        if not 2 <= modes <= max_momentum:
            raise ValueError("Require 2 <= modes <= max_momentum")
        self.modes, self.max_momentum = modes, max_momentum
        self.basis = tuple(state for p in range(max_momentum+1)
                           for state in occupations(p, modes))
        self.index = {state: i for i, state in enumerate(self.basis)}
        self.numbers = np.array(self.basis, dtype=int)
        self.momenta = self.numbers @ np.arange(1, modes+1)
        rows, columns, values = [], [], []
        for column, state in enumerate(self.basis):
            for r in range(1, modes):
                for s in range(1, modes-r+1):
                    if state[r-1] == 0 or state[s-1] <= (r == s):
                        continue
                    target = list(state)
                    coefficient = np.sqrt(r*s*(r+s)*target[r-1])
                    target[r-1] -= 1
                    coefficient *= np.sqrt(target[s-1])
                    target[s-1] -= 1
                    coefficient *= np.sqrt(target[r+s-1]+1)
                    target[r+s-1] += 1
                    rows.append(self.index[tuple(target)])
                    columns.append(column)
                    values.append(coefficient)
        forward = coo_matrix((values, (rows, columns)),
                             shape=(len(self.basis), len(self.basis))).tocsr()
        self.hamiltonian = forward+forward.T

    def coherent(self, amplitude):
        if amplitude < 0:
            raise ValueError("Nonnegative real amplitude required")
        p = np.arange(self.max_momentum+1)
        weights = np.zeros(len(p))
        if amplitude == 0:
            weights[0] = 1
        else:
            weights = np.exp(-amplitude**2/2+p*np.log(amplitude)-gammaln(p+1)/2)
        state = np.zeros(len(self.basis), complex)
        for momentum, weight in enumerate(weights):
            state[self.index[(momentum,)+(0,)*(self.modes-1)]] = weight
        state /= np.linalg.norm(state)
        return state, float(poisson.sf(self.max_momentum, amplitude**2))

    def evolve(self, states, time):
        return expm_multiply(-1j*time*self.hamiltonian, states, traceA=0)

    def coefficient_matrix(self, state, mode):
        if not 1 <= mode <= self.modes:
            raise ValueError("Mode outside the model")
        rest_index = {}
        columns = []
        for occupation in self.basis:
            rest = occupation[:mode-1]+occupation[mode:]
            columns.append(rest_index.setdefault(rest, len(rest_index)))
        coefficients = np.zeros((self.max_momentum//mode+1, len(rest_index)), complex)
        coefficients[self.numbers[:, mode-1], columns] = state
        return coefficients

    def reduced(self, first, mode, second=None):
        left = self.coefficient_matrix(first, mode)
        right = left if second is None else self.coefficient_matrix(second, mode)
        return left @ right.conj().T


def oscillator_moments(rho, phase=0):
    size = len(rho)
    lowering = np.diag(np.sqrt(np.arange(1, size)), 1)
    mean = np.trace(rho @ lowering)
    occupation = np.dot(np.arange(size), rho.diagonal()).real
    anomalous = np.trace(rho @ lowering @ lowering)
    quadrature_mean = np.sqrt(2)*np.real(np.exp(-1j*phase)*mean)
    # Use the infinite oscillator identity, not a truncated top-level q^2.
    variance = .5+occupation+np.real(np.exp(-2j*phase)*anomalous)-quadrature_mean**2
    return complex(mean), float(quadrature_mean), float(variance)


def classical_harmonics(amplitude, time, modes):
    tau = 4*amplitude*time
    if tau == 0:
        result = np.zeros(modes, complex)
        result[0] = amplitude
        return result
    n = np.arange(1, modes+1)
    return amplitude*(-1j)**(n-1)*2*jv(n, n*tau)/(n**1.5*tau)


def classical_probe_response(tau, probe_mode, output_modes):
    """Linearized Burgers transport of an initial real mode displacement."""
    n = np.arange(1, output_modes+1)
    m = probe_mode
    return np.sqrt(m/n)*((-1j)**(n-m)*jv(n-m, n*tau)
                         + (-1j)**(n+m)*jv(n+m, n*tau))


def preparation_cutoff_bound(amplitude, half_band):
    """Conservative state-vector norm error from cutting the chiral sea.

    Duhamel at the two band edges and |J_n(2s)| <= s^n/n! bound the
    preparation error. Subsequent diagonal evolution preserves this bound.
    This is an analytic truncation bound, not a floating-point error bound.
    """
    if amplitude < 0 or half_band < 1:
        raise ValueError("Nonnegative amplitude and positive half-band required")
    if amplitude == 0:
        return 0.0
    if amplitude >= half_band+1:
        return 2.0
    log_bound = (np.log(4*amplitude)+half_band*np.log(amplitude)
                 -gammaln(half_band+1)
                 -.5*np.log1p(-(amplitude/(half_band+1))**2))
    return float(np.exp(min(np.log(2), log_bound)))


class FermionFluid:
    """Exact finite-band Slater evolution, filled k<=0 before displacement.

The comoving one-particle energy k(k-1) gives the cubic boson Hamiltonian.
A sufficiently large positive linear dispersion can be restored. It only
rotates the output-mode phases and leaves discrimination unchanged.
"""

    def __init__(self, half_band):
        if half_band < 2:
            raise ValueError("At least two momentum sites on each side required")
        self.half_band = half_band
        self.momenta = np.arange(-half_band, half_band+1)
        dimension = len(self.momenta)
        self.values, self.vectors = eigh_tridiagonal(np.zeros(dimension),
                                                    np.ones(dimension-1))
        self.gauge = (1j)**np.arange(dimension)

    def state(self, amplitude, time=0):
        rotation = (self.vectors*np.exp(-1j*amplitude*self.values)) @ self.vectors.T
        rotation *= self.gauge[:, None]*self.gauge.conj()[None, :]
        occupied = rotation[:, :self.half_band+1]
        phase = np.exp(-1j*time*self.momenta*(self.momenta-1))
        occupied = phase[:, None]*occupied
        return occupied @ occupied.conj().T

    def moments(self, projector, mode, phase=0):
        if not 1 <= mode < len(projector):
            raise ValueError("Mode outside the band")
        mean = np.trace(projector, offset=-mode)/np.sqrt(mode)
        pq = np.zeros_like(projector)
        pq[:, mode:] += np.exp(-1j*phase)*projector[:, :-mode]/np.sqrt(2*mode)
        pq[:, :-mode] += np.exp(1j*phase)*projector[:, mode:]/np.sqrt(2*mode)
        commutator = pq-pq.conj().T
        variance = .5*np.sum(abs(commutator)**2)
        quadrature_mean = np.sqrt(2)*np.real(np.exp(-1j*phase)*mean)
        return complex(mean), float(quadrature_mean), float(variance)

    def boundary_defect(self, projector, width):
        """Expected holes/particles at the nominally inert band boundaries."""
        if not 1 <= width <= self.half_band:
            raise ValueError("Boundary width must be within half of the band")
        diagonal = projector.diagonal().real
        return float(np.sum(1-diagonal[:width])+np.sum(diagonal[-width:]))

    def commutator_rms(self, projector, first_mode, second_mode):
        """State RMS of two current-quadrature commutators, including boundaries.

        Small state RMS does not prove joint measurability of arbitrary
        spectral projectors, nor a tensor decomposition of the finite band.
        """
        dimension = len(projector)

        def quadrature(mode):
            phase = -(mode-1)*np.pi/2
            return diags([np.full(dimension-mode, np.exp(1j*phase)),
                          np.full(dimension-mode, np.exp(-1j*phase))],
                         [-mode, mode], shape=(dimension, dimension))/np.sqrt(2*mode)

        first, second = quadrature(first_mode), quadrature(second_mode)
        commutator = first @ second-second @ first
        left = commutator @ projector
        state_variance = .5*np.sum(abs(left+left.conj().T)**2)
        return float(np.sqrt(abs(np.trace(left))**2+state_variance))

    def probe_response(self, amplitude, time, probe_mode, output_modes):
        """Exact derivative under a small initial chiral-current displacement."""
        initial = self.state(amplitude)
        m = probe_mode
        left = np.zeros_like(initial)
        left[m:, :] += initial[:-m, :]/np.sqrt(m)
        left[:-m, :] -= initial[m:, :]/np.sqrt(m)
        derivative = left+left.conj().T
        phase = np.exp(-1j*time*self.momenta*(self.momenta-1))
        derivative *= phase[:, None]*phase.conj()[None, :]
        return np.array([np.trace(derivative, offset=-n)/np.sqrt(n)
                         for n in range(1, output_modes+1)])


def cantelli_error(first_mean, first_variance, second_mean, second_variance):
    """Achievable midpoint-threshold bound, valid without Gaussian output."""
    distance_squared = ((first_mean-second_mean)/2)**2
    if distance_squared == 0:
        return .5
    bound = .5*(first_variance/(first_variance+distance_squared)
                + second_variance/(second_variance+distance_squared))
    return float(min(.5, bound))


def fermion_readouts(amplitude, ratio=.5, tau=.8, modes=8, half_band=None):
    if amplitude <= 0 or not 0 < ratio < 1 or not 0 <= tau < 1:
        raise ValueError("Positive amplitude, 0 < ratio < 1, and 0 <= tau < 1 required")
    half_band = half_band or int(np.ceil(3*amplitude+40))
    fluid = FermionFluid(half_band)
    time = tau/(4*amplitude)
    first = fluid.state(amplitude, time)
    second = fluid.state(ratio*amplitude, time)
    rows = []
    for n in range(1, modes+1):
        phase = -(n-1)*np.pi/2
        a, ma, va = fluid.moments(first, n, phase)
        b, mb, vb = fluid.moments(second, n, phase)
        rows.append(dict(mode=n, first_mean=[a.real, a.imag],
                         second_mean=[b.real, b.imag], first_variance=va,
                         second_variance=vb,
                         error_upper_bound=cantelli_error(ma, va, mb, vb)))
    return dict(amplitude=amplitude, ratio=ratio, tau=tau, half_band=half_band,
                analytic_preparation_norm_error_bound=preparation_cutoff_bound(amplitude, half_band),
                boundary_defect=max(fluid.boundary_defect(first, modes),
                                    fluid.boundary_defect(second, modes)),
                readouts=rows)


def benchmarks():
    bosons = BosonFluid(12, 26)
    first, first_tail = bosons.coherent(2)
    second, second_tail = bosons.coherent(1)
    final = bosons.evolve(np.column_stack([first, second]), .1)
    cross = bosons.reduced(final[:, 0], 1, final[:, 1])
    errors = []
    for mode in range(2, 7):
        difference = bosons.reduced(final[:, 0], mode)-bosons.reduced(final[:, 1], mode)
        errors.append(dict(mode=mode, helstrom_error=float(
            .5-.25*np.sum(abs(np.linalg.eigvalsh(difference))))))
    fluid = FermionFluid(340)
    responses = [fluid.probe_response(a, .002, 6, 20) for a in (100, 50)]
    references = [classical_probe_response(tau, 6, 20) for tau in (.8, .4)]
    probe = dict(amplitudes=[100, 50], time=.002, initial_mode=6, output_modes=20,
                 classical_relative_errors=[float(np.linalg.norm(r-c)/np.linalg.norm(c))
                                            for r, c in zip(responses, references)],
                 branch_relative_separation=float(np.linalg.norm(responses[0]-responses[1])
                                                  /np.linalg.norm(responses[0])))
    return dict(status="unitary spectral-readout candidate; not spatial records; priority unestablished",
                rows=[fermion_readouts(a) for a in (10, 30, 100)],
                same_interval_probe=probe,
                boson_check=dict(modes=12, max_momentum=26, amplitudes=[2, 1],
                                 time=.1, initial_poisson_tails=[first_tail, second_tail],
                                 source_cross_norm=float(np.linalg.svd(cross, compute_uv=False).sum()),
                                 readouts=errors))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = benchmarks()
    serialized = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(serialized+"\n", encoding="ascii")
        print(f"Wrote {args.output}")
    else:
        print(serialized)
