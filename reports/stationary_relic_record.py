"""Conditional gravitational record of a Gaussian-smoothed shot-noise fluctuation.

This is a local ballistic, weak-probe calculation. A periodic free-field
momentum number state is an energy eigenstate. Choosing a dilute, typical
occupation with a Maxwellian velocity histogram gives Poisson density noise
on coarse scales (up to exchange, recoil, and finite-volume corrections).
No individual relic is assigned a localized initial state.

X = integral exp(-r^2/(2 R^2)) delta_rho(x) d^3x.
var X = m rho pi^(3/2) R^3. In the large-occupation-of-the-cell Gaussian
limit, E[delta_rho(r)|X] = cov(delta_rho(r), X) X/var X. For X one rms
above zero this is a Gaussian profile of integrated excess 2^(3/2) rms(X).
The fixed-number box has a compensating background, negligible locally.
Ballistic transport convolves the profile with a Gaussian of width s*t.
The conditional mean is a contrast between histories, not a bound object.

Readout is one freely moving minimum-uncertainty hydrogen wave packet at
impact radius R, initially at rest in the local frame. Source and detector
are initially independent. Use the field difference of the conditional mean
profiles; neglect common forces, uncontrolled noise and probe backreaction.
After removing common free propagation, the difference of the packets is
a phase-space displacement (delta_p, -integral t*a(t) dt). Its overlap
magnitude gives the ideal signal record quoted below. This calculation
does not establish global history decoherence or a total galactic record.
"""
from math import erf, exp, pi, sqrt


def integrate(function, upper, bins=2000):
    width = upper / bins
    return width * sum(function((i + 0.5) * width) for i in range(bins))


def enclosed_fraction(u):
    # Fraction within R for a 3-D Gaussian of width R sqrt(1+u^2).
    x = 1 / sqrt(1 + u*u)
    return erf(x / sqrt(2)) - sqrt(2/pi) * x * exp(-x*x/2)


def main():
    G, hbar = 6.67430e-11, 1.054571817e-34
    parsec, solar_mass, year = 3.08567758149e16, 1.98847e30, 31557600
    m, atom = 2.176434e-8, 1.67356e-27
    R, speed, rho = parsec, 200e3, .01 * solar_mass / parsec**3
    T = R / speed
    excess = 2**1.5 * sqrt(m*rho*pi**1.5*R**3)
    kick_scale = G*excess/(R*speed)
    dv = kick_scale * integrate(enclosed_fraction, 1)
    backshift = T * kick_scale * integrate(lambda u: u*enclosed_fraction(u), 1)
    width = sqrt(hbar*T/(2*atom))
    exponent = 0.5 * ((atom*dv*width/hbar)**2 + (backshift/(2*width))**2)
    # Check quadrature convergence and the decrease of the enclosed mass.
    assert abs(integrate(enclosed_fraction, 1, 1000) / integrate(enclosed_fraction, 1) - 1) < 1e-6
    assert 0 < enclosed_fraction(1) < enclosed_fraction(0) < 1
    probe = 0.10
    probe_width = sqrt(hbar*T/(2*probe))
    def probe_exponent(u):
        impulse = kick_scale * integrate(enclosed_fraction, u)
        shift = T*kick_scale*integrate(lambda v: v*enclosed_fraction(v), u)
        return .5*((probe*impulse*probe_width/hbar)**2 + (shift/(2*probe_width))**2)
    lo, hi = 0., 1.
    assert probe_exponent(hi) > 1
    for _ in range(35):
        mid = (lo+hi)/2
        if probe_exponent(mid) < 1:
            lo = mid
        else:
            hi = mid
    for name, value in [
        ("crossing time (yr)", T/year), ("conditional excess (kg)", excess),
        ("central peak fraction at T", 2**-1.5),
        ("local gravitational time (yr)", 1/sqrt(4*pi*G*rho)/year),
        ("specific velocity impulse (m/s)", dv),
        ("atom initial width (m)", width), ("overlap exponent", exponent),
        ("100 g ideal probe initial width (m)", probe_width),
        ("100 g ideal probe overlap after crossing", exp(-probe_exponent(1))),
        ("100 g ideal record e-fold time (yr)", hi*T/year),
        ("same-profile excess for exponent 1 (kg)", excess/sqrt(exponent)),
        ("same-profile excess for 1 m/s (solar masses)", excess/dv/solar_mass),
    ]:
        print(f"{name}: {value:.6g}")


if __name__ == "__main__":
    main()
