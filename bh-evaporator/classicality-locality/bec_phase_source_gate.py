"""Occupation-dependent source in the symmetric multi-BEC model.

Units hbar=m_atom=1. This is a quadratic fluctuation/source gate, not a
full many-body simulation or a derivation of records or spatial locality.
"""

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Condensate:
    colors: int = 3
    mu: float = 1.
    kappa: float = 1.
    sigma: float = .2
    mixing: float = .2

    @property
    def density(self):
        return ((self.mu + (self.colors-1)*self.mixing)
                / (self.kappa + (self.colors-1)*self.sigma))

    def blocks(self, momentum):
        n, count = self.density, self.colors
        identity, ones = np.eye(count), np.ones((count, count))
        a = momentum**2/2-self.mu+2*self.kappa*n+(count-2)*self.sigma*n+self.mixing
        return (a*identity+(self.sigma*n-self.mixing)*ones,
                (self.kappa-self.sigma)*n*identity+self.sigma*n*ones)

    def dynamical_matrix(self, momentum, phase=0.):
        a, b = self.blocks(momentum)
        pairing = np.exp(2j*phase)*b
        return np.block([[a, pairing], [-pairing.conj(), -a]])

    def massive_block(self, momentum):
        a, b = self.blocks(momentum)
        r = np.zeros(self.colors)
        r[:2] = [1/np.sqrt(2), -1/np.sqrt(2)]
        return float(r@a@r), float(r@b@r)


def bogoliubov(a, b):
    if a <= abs(b):
        raise ValueError("A strictly positive, stable oscillator is required")
    energy = np.sqrt(a*a-b*b)
    u = np.sqrt((a/energy+1)/2)
    v = -b/np.sqrt(2*energy*(a+energy))
    return energy, u, v


def fluctuation_source(model, psi, normal, anomalous):
    """Cubic GP expectation at second order; normal[A,B]=<chi_A^dag chi_B>."""
    out = np.zeros(model.colors, dtype=complex)
    for a in range(model.colors):
        out[a] = model.kappa*(2*psi[a]*normal[a, a]
                              + psi[a].conjugate()*anomalous[a, a])
        for b in range(model.colors):
            if b != a:
                out[a] += model.sigma*(psi[a]*normal[b, b]
                                      + psi[b].conjugate()*anomalous[b, a]
                                      + psi[b]*normal[b, a])
    return out


def annihilator(cutoff=8):
    return np.diag(np.sqrt(np.arange(1, cutoff)), 1).astype(complex)


def expect(state, operator):
    return np.vdot(state, operator@state)


def source_contrast(model, state, momentum=0., phase=0., profile=1.):
    """Direct normal-ordered cubic vs covariance source, subtracting vacuum.

    One real massive standing mode is occupied. Other modes' vacuum
    contributions cancel. The projected chi fields are not a full atomic
    CCR representation; only this mode's occupation contrast is evaluated.
    """
    cutoff = len(state)
    vacuum = np.eye(cutoff, dtype=complex)[:, 0]
    identity = np.eye(cutoff)
    b = annihilator(cutoff)
    _, u, v = bogoliubov(*model.massive_block(momentum))
    r = np.zeros(model.colors)
    r[:2] = [1/np.sqrt(2), -1/np.sqrt(2)]
    psi = np.full(model.colors, np.sqrt(model.density)*np.exp(1j*phase))
    chi = [x*profile*np.exp(1j*phase)*(u*b+v*b.conj().T) for x in r]
    fields = [psi[a]*identity+chi[a] for a in range(model.colors)]

    def contrast(operator):
        return expect(state, operator)-expect(vacuum, operator)

    normal = np.array([[contrast(x.conj().T@y) for y in chi] for x in chi])
    anomalous = np.array([[contrast(x@y) for y in chi] for x in chi])
    direct = []
    for a, field in enumerate(fields):
        rhs = model.kappa*field.conj().T@field@field-model.mu*field
        for c, other in enumerate(fields):
            if c != a:
                rhs += model.sigma*other.conj().T@other@field-model.mixing*other
        direct.append(contrast(rhs))
    return np.array(direct), fluctuation_source(model, psi, normal, anomalous)


if __name__ == "__main__":
    model = Condensate()
    state = np.eye(8, dtype=complex)[:, 1]
    energy, _, _ = bogoliubov(*model.massive_block(0))
    direct, covariance = source_contrast(model, state)
    pair = np.zeros(8, dtype=complex)
    pair[0], pair[2] = 1/np.sqrt(2), 1j/np.sqrt(2)
    coherent, _ = source_contrast(model, pair)
    print(f"Massive rest energy: {energy:.12f}")
    print(f"Stationary mean density-direction source: {direct.mean().real:.12f}")
    print(f"Stationary mean phase-direction source: {direct.mean().imag:.12f}")
    print(f"Direct/covariance discrepancy: {np.max(abs(direct-covariance)):.3g}")
    print(f"Coherent pair mean phase-direction source: {coherent.mean().imag:.12f}")
