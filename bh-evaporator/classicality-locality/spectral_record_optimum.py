"""Exact balanced binary-record minimax on a density-operator unitary orbit.

The spectrum is fixed. The subsystem identification and binary source
observable are optimized; there are R disjoint qubit receivers. This is
not a Hamiltonian-learning algorithm or a geometry construction.
"""
import json
from math import comb
from pathlib import Path

import numpy as np
from scipy.special import digamma


def dimensions(dimension, records):
    if not isinstance(records, (int, np.integer)) or records < 1:
        raise ValueError("Positive integer record count required")
    base = 2**(records+1)
    if not isinstance(dimension, (int, np.integer)) or dimension < base or dimension % base:
        raise ValueError("Dimension must contain a source and R qubits")
    return dimension//base


def probabilities(values):
    p = np.asarray(values, dtype=float)
    if p.ndim != 1 or not np.all(np.isfinite(p)) or np.any(p < 0) or not np.isclose(p.sum(), 1):
        raise ValueError("Expected a normalized nonnegative spectrum")
    return p


def score_spectrum(dimension, records):
    spectator = dimensions(dimension, records)
    return np.concatenate([np.full(2*spectator*comb(records, k), k, dtype=int)
                           for k in range(records, -1, -1)])


def optimum_error(spectrum, records):
    p = probabilities(spectrum)
    scores = score_spectrum(len(p), records)
    return float(1-np.dot(np.sort(p)[::-1], scores)/records)


def saturating_frame(spectrum, records):
    """Columns map the original eigenbasis to a symmetric score-layer basis.

    Fourier mixing inside each degenerate score eigenspace equalizes source
    priors and all receiver errors, while preserving the given spectrum.
    """
    p = probabilities(spectrum)
    d = len(p)
    spectator = dimensions(d, records)
    layer = np.zeros(d, dtype=int)
    for index in range(d):
        bits = index//spectator
        source = bits >> records
        layer[index] = sum(((bits >> j) & 1) == source for j in range(records))
    order = np.argsort(p)[::-1]
    frame = np.zeros((d, d), dtype=complex)
    offset = 0
    for score in range(records, -1, -1):
        rows = np.flatnonzero(layer == score)
        size = len(rows)
        labels = np.arange(size)
        fourier = np.exp(2j*np.pi*np.outer(labels, labels)/size)/np.sqrt(size)
        frame[np.ix_(rows, order[offset:offset+size])] = fourier
        offset += size
    return frame


def reduced_pair(density, records, receiver):
    d = len(density)
    spectator = dimensions(d, records)
    if not 0 <= receiver < records:
        raise ValueError("Invalid receiver")
    dims = [2]*(records+1)+[spectator]
    chosen = [0, receiver+1]
    rest = [k for k in range(len(dims)) if k not in chosen]
    axes = chosen+rest+[k+len(dims) for k in chosen+rest]
    array = density.reshape(dims+dims).transpose(axes).reshape(4, d//4, 4, d//4)
    return np.trace(array, axis1=1, axis2=3)


def readouts(density, records):
    errors, fixed_errors = [], []
    prior = None
    for j in range(records):
        pair = reduced_pair(density, records, j)
        b0, b1 = pair[:2, :2], pair[2:, 2:]
        prior = [float(np.trace(b0).real), float(np.trace(b1).real)]
        errors.append(float((1-np.abs(np.linalg.eigvalsh(b0-b1)).sum())/2))
        fixed_errors.append(float((pair[1, 1]+pair[2, 2]).real))
    return {"source_priors": prior, "helstrom_errors": errors,
            "computational_readout_errors": fixed_errors}


def expected_haar_error(dimension, records):
    dimensions(dimension, records)
    harmonic_difference = lambda k: float(digamma(dimension+1)-digamma(k+1))
    success = 0.
    for j in range(1, records+1):
        count = dimension*sum(comb(records, k) for k in range(j, records+1))//2**records
        success += count/dimension*(1+harmonic_difference(count))
    return float(1-success/records)


def limiting_haar_error(records):
    dimensions(2**(records+1), records)
    success = 0.
    for j in range(1, records+1):
        fraction = sum(comb(records, k) for k in range(j, records+1))/2**records
        success += fraction*(1-np.log(fraction))
    return float(1-success/records)


def run():
    rng = np.random.default_rng(572)
    constructions = []
    for records, dimension in ((1, 8), (2, 16), (3, 32), (4, 32)):
        p = rng.dirichlet(np.ones(dimension))
        frame = saturating_frame(p, records)
        rho = (frame*p)@frame.conj().T
        constructions.append({"dimension": dimension, "records": records,
                              "exact_optimum_error": optimum_error(p, records),
                              "spectrum_error": float(np.max(np.abs(
                                  np.linalg.eigvalsh(rho)-np.sort(p)))),
                              **readouts(rho, records)})
    return {"status": "static cooling construction has close prior art; dynamical application priority unestablished",
            "scope": "Balanced binary source, R disjoint qubit receivers, arbitrary fixed TPS",
            "constructions": constructions,
            "haar_limits": [{"records": r, "limiting_optimum_error": limiting_haar_error(r)}
                            for r in (1, 2, 3, 4, 8, 16)],
            "finite_haar_means": [{"dimension": d, "records": r,
                                   "expected_optimum_error": expected_haar_error(d, r)}
                                  for d in (256, 4096, 65536) for r in (1, 2, 4)]}


if __name__ == "__main__":
    result = run()
    Path(__file__).with_name("spectral_record_optimum_results.json").write_text(
        json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
