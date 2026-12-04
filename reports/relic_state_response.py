"""One coarse density quadrature and one-body coherence of a fragmented Bose state."""
import numpy as np
from scipy.constants import G, hbar, k as k_B, physical_constants, parsec
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erf, spherical_jn

m = physical_constants["Planck mass"][0]
m_H = 1.6735575e-27
rho = 0.4 * physical_constants["electron volt-kilogram relationship"][0] * 1e9 * 1e6
n_D = rho/m
n_b = 1e6
sigma = np.sqrt(k_B*100/m_H)
L = 1e3*parsec
V = L**3
k = 2*np.pi/L
K = (6*np.pi**2*n_D)**(1/3)


def structure(u):
    return 1 + (1 - 0.75*u + u**3/16 if u < 2 else 0)


def time_filter(x):
    if x < 0.02:
        return 1-x*x/12+x**4/120
    return np.sqrt(2*np.pi)*erf(x/np.sqrt(2))/x + 2*np.expm1(-x*x/2)/x**2


def transfer_integral(a):
    # x=q*d. Complete the high-x tail using 1-sinc(x) ~ 1 above 100.
    # Error bounded by integral_100^inf F(ax)/x^3 dx; use weighted quadrature
    # for the residual oscillation as well.
    def per_log_x(log_x, tail=False):
        x = np.exp(log_x)
        shape = 1 if tail else (x*x/6-x**4/120 if x < 0.01 else 1-np.sin(x)/x)
        return shape*time_filter(a*x)/x
    cut = np.log(100)
    breaks = [u for u in [np.log(1/max(a, 1e-300)), 0] if -50 < u < cut]
    raw = quad(per_log_x, -50, cut, points=sorted(set(breaks)), epsabs=1e-25,
               epsrel=2e-9)[0]
    raw += quad(lambda u: per_log_x(u, True), cut, 50, epsabs=1e-25)[0]
    corr = quad(lambda x: time_filter(a*x)/x**3, 100, np.inf, weight="sin",
                wvar=1, epsabs=1e-18)[0]
    return raw-corr


drho = m*np.sqrt(2*n_D*structure(k/K)/V)
dphi = 4*np.pi*G*drho/k**2
coarse_coeff = n_b*V*(k*dphi)**2/(16*sigma**2)
tau = np.sqrt(5/coarse_coeff)


def fine(d):
    return 8*n_b*(G*m*m_H/hbar)**2*tau**2*d*transfer_integral(sigma*tau/d)


if __name__ == "__main__":
    np.testing.assert_allclose(transfer_integral(0), np.pi/4, rtol=2e-9)
    assert 0 < time_filter(5) < time_filter(1) < 1
    print(f"nD={n_D:.5g}, N={n_D*V:.5g}, K={K:.5g}, 1/K={1/K:.5g} m")
    print(f"fractional cosine rms={drho/rho:.4g}, tau={tau:.6g} s"
          f" ({tau/86400:.3g} d), A={m_H*dphi*tau/hbar:.4g}, k*sigma*tau={k*sigma*tau:.3g}")
    for d in (1,1000,1/K,1e4,1e5,1e6):
        loss = fine(d)
        print(f"d={d:12.4g} m, g1/g1(0)={3*spherical_jn(1,K*d)/(K*d): .5g},"
              f" exponent={loss:.5g}, visibility={np.exp(-loss):.7g}")
    print(f"e-fold separation={brentq(lambda d:fine(d)-1, 1, 1e10):.6g} m")
    # Translating a whole position configuration adds the factor N*S(q)
    # in the ensemble mean of the leading exponent. 1<=S(q)<=2 here.
    print("Whole-configuration 1 km translation: mean exponent between",
          n_D*V*fine(1000), "and", 2*n_D*V*fine(1000))
    spacing = n_D**(-1/3)
    print("Typical single-neighbor DM phase for 1 km (order of magnitude):",
          G*m*m*1000*tau/(hbar*spacing**2))
