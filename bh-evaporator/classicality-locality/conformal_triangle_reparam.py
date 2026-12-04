"""Fixed physical-time cutoff on a reparametrized unit thermal circle.

Normalization: g(t1,t2)^2 = pi sqrt(f'(t1) f'(t2))/sin(pi |f(t1)-f(t2)|).
The dimensionful C^3 T factor is omitted. No Schwarzian path integral is done.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss


def circle_map(amplitude, mode):
    if abs(amplitude) >= 1 or mode < 1 or int(mode) != mode:
        raise ValueError("A smooth increasing circle map requires |amplitude|<1 and integer mode")
    frequency = 2*np.pi*mode
    return (lambda t: t+amplitude*np.sin(frequency*t)/frequency,
            lambda t: 1+amplitude*np.cos(frequency*t))


def cutoff_integral(cutoff, amplitude=0.0, mode=2, count=256):
    """Exact inner antiderivative followed by two-dimensional quadrature."""
    if not 0 < cutoff < 1/3 or count < 8:
        raise ValueError("Require 0<cutoff<1/3 and at least 8 quadrature nodes")
    f, derivative = circle_map(amplitude, mode)
    z, w = leggauss(count)
    anchor = ((z+1)/2)[:, None]
    separation = (cutoff+(z+1)*(1-3*cutoff)/2)[None, :]
    other = anchor+separation
    a, b = f(anchor), f(other)
    lower, upper = f(other+cutoff), f(anchor+1-cutoff)
    logarithm = (np.log(np.sin(np.pi*(upper-b)))
                 -np.log(np.sin(np.pi*(upper-a)))
                 -np.log(np.sin(np.pi*(lower-b)))
                 +np.log(np.sin(np.pi*(lower-a))))
    integrand = derivative(anchor)*derivative(other)*logarithm/np.sin(np.pi*(b-a))**2
    return float(2*np.pi**2*np.sum(integrand*w[:, None]*w[None, :])*(1-3*cutoff)/4)


def identity_integral(cutoff):
    angle = np.pi*cutoff
    return float(np.pi*(12*np.log(2*np.cos(angle))/np.tan(angle)-4*np.pi+12*angle))


def schwarzian_shift(amplitude, mode):
    """Integral Sch(tan(pi f),t) minus its undeformed value 2 pi^2."""
    circle_map(amplitude, mode)
    return float(np.pi**2*amplitude**2
                 -2*np.pi**2*mode**2*(1/np.sqrt(1-amplitude**2)-1))


def scan():
    rows = []
    for amplitude, mode in ((0.2, 2), (0.3, 2), (0.3, 3)):
        predicted_slope = (3-2*np.log(2))*schwarzian_shift(amplitude, mode)
        for cutoff in (0.02, 0.01, 0.005, 0.0025):
            for count in (192, 384):
                value = cutoff_integral(cutoff, amplitude, mode, count)
                difference = value-identity_integral(cutoff)
                rows.append(dict(amplitude=amplitude, mode=mode, cutoff=cutoff, count=count,
                                 difference=difference, difference_over_cutoff=difference/cutoff,
                                 candidate_local_slope=predicted_slope))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("conformal_reparam_results.json"))
    args = parser.parse_args()
    rows = scan()
    args.output.write_text(json.dumps({"status": "regulated conformal diagnostic, not full SYK",
                                     "rows": rows}, indent=2), encoding="ascii")
    print(f"Wrote {len(rows)} regulator checks to {args.output}")
