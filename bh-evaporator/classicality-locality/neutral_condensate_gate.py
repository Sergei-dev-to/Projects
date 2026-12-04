"""Physical neutral background behind the relativistic conformal BEC analogy.

Natural units; geometric normalization scale set to one. The background
and linear fluctuation equations assume laboratory Minkowski spacetime.
"""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipj, ellipk


K_HALF = ellipk(.5)


def background(time, amplitude=1., coupling=1.):
    rate = np.sqrt(2*coupling)*amplitude
    sn, cn, dn, _ = ellipj(rate*np.asarray(time), .5)
    a = amplitude*cn
    velocity = -amplitude*rate*sn*dn
    acceleration = -2*coupling*a**3
    return a, velocity, acceleration


def first_zero(amplitude=1., coupling=1.):
    return K_HALF/(np.sqrt(2*coupling)*amplitude)


def curvature(time, amplitude=1., coupling=1.):
    a, v, acc = background(time, amplitude, coupling)
    scalar = 6*acc/a**3
    kretschmann = 12*((a*acc-v*v)**2+v**4)/a**8
    return scalar, kretschmann


def instantaneous_rest_phase(fraction_remaining):
    """Integral of 2 sqrt(lambda) a dt from maximum down to a/A=fraction.

    This is an integrated instantaneous frequency, not a claim that a
    WKB particle clock exists on this rapidly varying background.
    """
    if not 0 <= fraction_remaining <= 1:
        raise ValueError("Amplitude fraction must be in [0,1]")
    return np.arccos(fraction_remaining**2)


def fluctuation_transfer(kappa_squared, channel, endpoint, rtol=2e-11):
    """Canonical fluctuation transfer in z=sqrt(2 lambda) A t.

    channel=1: transverse; channel=3: radial. Canonical fields stay regular
    where their fractional counterparts chi/a are singular.
    """
    if channel not in (1, 3) or kappa_squared < 0:
        raise ValueError("Use a physical radial/transverse mode")

    def rhs(z, flattened):
        cn = ellipj(z, .5)[1]
        generator = np.array([[0., 1.], [-kappa_squared-channel*cn**2, 0.]])
        return (generator@flattened.reshape(2, 2)).ravel()

    result = solve_ivp(rhs, (0., endpoint), np.eye(2).ravel(),
                       method="DOP853", rtol=rtol, atol=rtol/20)
    if not result.success:
        raise RuntimeError(result.message)
    return result.y[:, -1].reshape(2, 2)


def floquet_exponent(kappa_squared, channel):
    period = 2*K_HALF
    transfer = fluctuation_transfer(kappa_squared, channel, period)
    half_trace = abs(np.trace(transfer))/2
    return np.arccosh(max(1., half_trace))/period


def charged_equilibrium_frequencies_squared(momentum, mu, mass=0.):
    if mu <= mass or mass < 0:
        raise ValueError("Require a condensed charged branch with mu>mass>=0")
    center = 3*mu**2-mass**2
    radical = np.sqrt(center**2+4*mu**2*momentum**2)
    # Rationalized lower branch avoids cancellation in the sound limit.
    lower = momentum**2*(momentum**2+2*(mu**2-mass**2)) / (
        momentum**2+center+radical)
    return lower, momentum**2+center+radical


if __name__ == "__main__":
    print(f"First zero, A=lambda=1: {first_zero():.12f}")
    print(f"Instantaneous rest phase to zero: {instantaneous_rest_phase(0):.12f}")
    print("Scalar curvature / geometric rest mass squared: -3")
    for q, momentum in ((1, .25), (1, .75), (3, 1.), (3, 1.6)):
        print(f"channel={q}, kappa^2={momentum}: Floquet exponent "
              f"{floquet_exponent(momentum, q):.12f}")
    for fraction in (.9, .99, .999):
        scalar, kretschmann = curvature(first_zero()*fraction)
        print(f"t/t_zero={fraction}: R={scalar:.8g}, Kretschmann={kretschmann:.8g}")
