"""Native fermion density harmonic in the coherent gap-pulse state."""

import numpy as np
from scipy.integrate import quad
from scipy.stats import poisson

from c1_gap_records import bump, pulse_profile


def shift_sum(mean, p, q, theta):
    """Sum sqrt(P(n+p)P(n+q))*exp(i theta n), with absolute tail bound."""
    if mean == 0:
        return complex(p == 0 and q == 0), 0.
    radius = 12*np.sqrt(mean+1)+144
    lo, hi = max(0, int(np.floor(mean-radius))), int(np.ceil(mean+radius))
    n = np.arange(lo, hi+1)
    weights = np.exp((poisson.logpmf(n+p, mean)+poisson.logpmf(n+q, mean))/2)
    value = np.sum(weights*np.exp(1j*theta*n))
    tail = (np.sqrt(poisson.cdf(lo-1+p, mean)*poisson.cdf(lo-1+q, mean))
            + np.sqrt(poisson.sf(hi+p, mean)*poisson.sf(hi+q, mean)))
    return complex(value), float(tail)


class GapShiftMoments:
    def __init__(self, beta):
        self.beta = np.asarray(beta, dtype=complex)
        self.n = len(self.beta)
        self.means = abs(self.beta)**2
        self.suffix = np.cumsum(self.means[::-1])[::-1]

    def expectation(self, raises, lowers, t):
        """Normal-ordered products of unit gap shifts, zero-based indices."""
        affected = sorted(set(raises) | set(lowers))
        if not affected:
            return 1.+0j, 0.
        length = affected[-1]+1
        p, q = np.zeros(length), np.zeros(length)
        for j, count in raises.items():
            p[j] = count
        for j, count in lowers.items():
            q[j] = count
        v = p-q
        k = np.arange(1, length+1, dtype=float)
        theta = np.zeros(length)
        for j in affected:
            theta += t*v[j]*np.minimum(k, j+1)/self.n
        b = k-k*(k-1)/(2*self.n)
        constant = np.dot(b, v)
        for i in affected:
            for j in affected:
                constant += min(i+1, j+1)*(p[i]*p[j]-q[i]*q[j])/(2*self.n)
        remaining = self.means[:length].copy()
        remaining[affected] = 0
        exponent = np.dot(remaining, np.expm1(1j*theta))
        if length < self.n:
            exponent += self.suffix[length]*np.expm1(1j*t*np.dot(k, v)/self.n)
        value = np.exp(1j*t*constant+exponent)
        error = 0.
        for j in affected:
            part, tail = shift_sum(self.means[j], int(p[j]), int(q[j]), theta[j])
            part *= np.exp(1j*np.angle(self.beta[j])*(q[j]-p[j]))
            value *= part
            error += tail
        return complex(value), error


def native_cosine_moments(beta, t, pair_cutoff=256):
    """Moments of sum_a cos(x_a), for exactly empty even gap modes."""
    beta = np.asarray(beta, dtype=complex).copy()
    parity_residual = float(np.linalg.norm(beta[1::2]))
    if parity_residual > 1e-10:
        raise ValueError("The specialized pulse formula requires empty even gap modes.")
    beta[1::2] = 0
    engine = GapShiftMoments(beta)
    first, first_error = engine.expectation({0: 1}, {}, t)
    second, second_error = engine.expectation({0: 2}, {}, t)
    probabilities = -np.expm1(-engine.means[::2])
    pairs = len(probabilities)-1
    included = min(pairs, max(0, (pair_cutoff-1)//2))
    for j in range(included):
        part, error = engine.expectation({2*j+2: 1}, {2*j: 1}, t)
        second += part
        second_error += error
    second_error += float(np.sum(np.sqrt(
        probabilities[included:-1]*probabilities[included+1:])))
    diagonal = 1+2*np.sum(probabilities)
    if len(beta) % 2:
        diagonal -= probabilities[-1]
    mean = float(first.real)
    variance = float((diagonal+2*second.real)/4-mean**2)
    variance_error = second_error/2+2*abs(mean)*first_error+first_error**2
    return dict(t=t, mean=mean, variance=variance,
                mean_poisson_tail_error=first_error, variance_tail_error=variance_error,
                shift_mean=first, shift_second_moment=second,
                populated_odd_gap_probability_sum=float(np.sum(probabilities)),
                discarded_even_amplitude_norm=parity_residual)


def native_initial_current_linear(beta_per_amplitude, center=np.pi/2-.65,
                                  radius=.15, mode_cutoff=512):
    """Derivative at A=0 of a native compact-window current, at t=0."""
    beta = np.asarray(beta_per_amplitude)
    n = len(beta)
    cutoff = min(n, mode_cutoff)
    a, b = center-radius, center+radius
    normalization, normalization_error = quad(
        lambda x: float(bump(x, center, radius)), a, b, epsabs=1e-13)
    def weight(x):
        return float(bump(x, center, radius))/normalization
    result, quadrature_error = 0., 0.
    for k in range(1, cutoff+1):
        u = beta[k-1].imag*(-1)**(k-1)
        if abs(u) < 1e-18:
            continue
        low, low_error = quad(weight, a, b, weight="sin", wvar=k,
                              epsabs=1e-12, epsrel=1e-12, limit=200)
        high, high_error = quad(weight, a, b, weight="sin", wvar=2*n-k+2,
                                epsabs=1e-12, epsrel=1e-12, limit=200)
        result += u*(k*high-(2*n-k+2)*low)/(np.pi*n)
        quadrature_error += abs(u)*(k*high_error+(2*n-k+2)*low_error)/(np.pi*n)
    tail = float(3/np.pi*np.sum(abs(beta[cutoff:].imag)))
    quadrature_error += abs(result)*normalization_error/normalization
    return dict(current_response=float(result), source_mode_tail_upper=tail,
                quadrature_error_estimate=float(quadrature_error),
                support=(a, b), mode_cutoff=cutoff)


def main():
    for n in (4096, 16384, 65536, 262144, 1048576):
        p = pulse_profile(n, np.sqrt(n))
        for t in (.2, 1.3):
            print(n, native_cosine_moments(p["beta"], t))
    print("Native initial exterior current, derivative in pulse amplitude:")
    print(native_initial_current_linear(pulse_profile(4096, 1.)["beta"]))


if __name__ == "__main__":
    main()
