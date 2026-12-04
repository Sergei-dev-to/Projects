"""Spatially supported, source-rejecting current readouts of the G1 fluid.

Selected initial observables are uninformative; entire initial spatial
regions are not. This is an access control, not a blank-environment model.
"""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import matmul_toeplitz

from chiral_fluid_records import (
    FermionFluid, cantelli_error, classical_harmonics,
)


def local_filter(center, half_width=.9, samples=8192, target="second_harmonic",
                 reject_constant=False):
    """Compact C5 window with the fundamental projected out.

    Projection is weighted by the same window, preserving exact spatial
    support. The matched-profile option uses only a classical benchmark.
    Rejecting the common constant background is optional, not needed for
    initial branch independence; normal ordering already subtracts it.
    """
    if not 0 < half_width < np.pi or samples < 128:
        raise ValueError("Require 0 < half_width < pi and samples >= 128")
    x = 2*np.pi*np.arange(samples)/samples
    displacement = (x-center+np.pi) % (2*np.pi)-np.pi
    window = np.zeros(samples)
    inside = abs(displacement) < half_width
    window[inside] = np.cos(np.pi*displacement[inside]/(2*half_width))**6
    basis = np.array(([np.ones(samples)] if reject_constant else [])
                     + [np.cos(x), np.sin(x)])
    if target == "second_harmonic":
        signal = np.sin(2*x)
    elif target == "classical_difference":
        n = np.arange(1, 97)
        difference = (classical_harmonics(1, .2, 96)
                      -classical_harmonics(.5, .2, 96))
        signal = 2*np.real((np.sqrt(n)*difference) @ np.exp(1j*n[:, None]*x))
    else:
        raise ValueError("Unknown filter target")
    gram = (basis*window) @ basis.T/samples
    coefficients = np.linalg.solve(gram, basis @ (window*signal)/samples)
    values = window*(signal-coefficients @ basis)
    values /= np.sqrt(np.mean(values**2))
    fourier = np.fft.fft(values)/samples
    return dict(center=float(center), half_width=half_width, x=x, values=values,
                fourier=fourier, source_leakage=float(abs(fourier[1])),
                constant_component=float(fourier[0].real),
                projection_condition=float(np.linalg.cond(gram)))


def current_moments(projector, fourier):
    """Normal-ordered current moments from its Toeplitz one-body operator."""
    dimension = len(projector)
    if len(fourier) < 2*dimension:
        raise ValueError("Fourier grid too small for this fermion band")
    column = fourier[:dimension]
    row = np.conj(column)
    left = matmul_toeplitz((column, row), projector, check_finite=False)
    # Subtract the filled reference sea, including any residual f_0.
    mean = np.trace(left).real-((dimension+1)//2)*column[0].real
    variance = .5*np.sum(abs(left-left.conj().T)**2)
    return float(mean), float(variance)


def local_readouts(amplitude=100, ratio=.5, tau=.8, half_band=340,
                   centers=None, half_width=.9, samples=8192,
                   target="classical_difference"):
    centers = np.arange(3)*2*np.pi/3 if centers is None else np.asarray(centers)
    filters = [local_filter(c, half_width, samples, target) for c in centers]
    fluid = FermionFluid(half_band)
    first = fluid.state(amplitude, tau/(4*amplitude))
    second = fluid.state(ratio*amplitude, tau/(4*amplitude))
    initial_a = fluid.state(amplitude)
    initial_b = fluid.state(ratio*amplitude)
    rows = []
    for f in filters:
        ma, va = current_moments(first, f["fourier"])
        mb, vb = current_moments(second, f["fourier"])
        ia, iva = current_moments(initial_a, f["fourier"])
        ib, ivb = current_moments(initial_b, f["fourier"])
        rows.append(dict(center=f["center"], half_width=half_width,
                         first_mean=ma, second_mean=mb, first_variance=va,
                         second_variance=vb, error_upper_bound=cantelli_error(ma, va, mb, vb),
                         initial_mean_difference=ia-ib,
                         initial_variance_difference=iva-ivb,
                         source_leakage=f["source_leakage"],
                         constant_component=f["constant_component"],
                         projection_condition=f["projection_condition"]))
    return dict(status="local filtered current access; not initially blank spatial fragments",
                amplitude=amplitude, ratio=ratio, tau=tau, half_band=half_band,
                samples=samples, target=target, readouts=rows,
                maximum_support_overlap=float(max(np.max(abs(a["values"]*b["values"]))
                                                  for i, a in enumerate(filters)
                                                  for b in filters[i+1:])))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = local_readouts()
    serialized = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(serialized+"\n", encoding="ascii")
        print(f"Wrote {args.output}")
    else:
        print(serialized)
