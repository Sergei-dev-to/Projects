"""Known Dirichlet moments applied to a factorization-uniform record budget.

These are sufficient probability bounds, not numerical TPS searches or
estimates of a physical quantum/classical transition time.
"""
import json
from pathlib import Path

import numpy as np
from scipy.special import digamma, polygamma, xlogy


def haar_moments(dimension):
    if not isinstance(dimension, (int, np.integer)) or dimension < 2:
        raise ValueError("Dimension must be an integer at least two")
    d = float(dimension)
    return {
        "deficit_mean_bits": float(np.log2(d)-(digamma(d+1)-digamma(2))/np.log(2)),
        "deficit_variance_bits2": float((2*polygamma(1, 2)/(d+1)
                                          - polygamma(1, d+1))/np.log(2)**2),
        "purity_mean": 2/(d+1),
        "purity_variance": 4*(d-1)/((d+1)**2*(d+2)*(d+3)),
    }


def binary_entropy(error):
    if not np.isfinite(error) or not 0 <= error <= 1:
        raise ValueError("Probability outside [0, 1]")
    return float(-(xlogy(error, error)+xlogy(1-error, 1-error))/np.log(2))


def upper_tail(mean, variance, threshold):
    """Cantelli bound on Pr[X >= threshold]; no useful bound below mean."""
    if threshold <= mean:
        return 1.
    return float(variance/(variance+(threshold-mean)**2))


def record_probability_bound(dimension, records=2, error=.05,
                             source_entropy_min=.99, fragment_dimension=None,
                             purity_cap_factor=4.):
    """Probability of existence of at least R disjoint reliable records.

    Static case: records of a fixed binary source measurement in the diagonal
    ensemble, arbitrary fragment sizes. Source need not commute with H.
    Dynamic case: NRC spectrum, fixed TPS, infinite-time mean optimal error;
    fragment_dimension bounds each fragment dimension (excluding source).
    """
    moments = haar_moments(dimension)
    if dimension % 2 or not isinstance(records, (int, np.integer)) or records < 1:
        raise ValueError("Need even dimension and positive integer record count")
    if not 0 <= error <= .5 or not 0 <= source_entropy_min <= 1:
        raise ValueError("Invalid binary error or source entropy")
    eta, purity_tail = 0., 0.
    if fragment_dimension is not None:
        if (not isinstance(fragment_dimension, (int, np.integer))
                or fragment_dimension < 2 or not np.isfinite(purity_cap_factor)
                or purity_cap_factor <= 0):
            raise ValueError("Invalid fragment dimension or purity cap")
        cap = purity_cap_factor/dimension
        eta = fragment_dimension*np.sqrt(cap)
        purity_tail = upper_tail(moments["purity_mean"],
                                 moments["purity_variance"], cap)
    effective_error = min(.5, error+eta)
    # Keep the pointer's own entropy deficit rather than dropping it.
    threshold = (1+(records-1)*source_entropy_min
                 - records*binary_entropy(effective_error))
    deficit_tail = upper_tail(moments["deficit_mean_bits"],
                              moments["deficit_variance_bits2"], threshold)
    probability = min(1., purity_tail+deficit_tail)
    if source_entropy_min <= binary_entropy(effective_error):
        probability = 1.
    return {"dimension": int(dimension), "records": int(records), "error": error,
            "source_entropy_min_bits": source_entropy_min,
            "fragment_dimension": fragment_dimension, "equilibration_error_bound": float(eta),
            "required_deficit_bits": float(threshold), "purity_tail_bound": purity_tail,
            "deficit_tail_bound": deficit_tail, "existence_probability_upper_bound": probability,
            **moments}


def sample_moments(dimension, samples=20000, seed=103):
    rng = np.random.default_rng(seed)
    p = rng.dirichlet(np.ones(dimension), size=samples)
    deficit = np.log2(dimension)+np.sum(xlogy(p, p), axis=1)/np.log(2)
    purity = np.sum(p*p, axis=1)
    return {"samples": samples, "seed": seed,
            "deficit_mean_bits": float(deficit.mean()),
            "deficit_variance_bits2": float(deficit.var(ddof=1)),
            "purity_mean": float(purity.mean()),
            "purity_variance": float(purity.var(ddof=1))}


def run():
    return {"status": "factorization-uniform application of known bounds; priority unestablished",
            "scope": "Fixed H and initial state; fixed binary source measurement and TPS; no finite onset",
            "static": [record_probability_bound(d) for d in (256, 4096, 65536)],
            "dynamic_nrc": [record_probability_bound(d, fragment_dimension=2)
                            for d in (256, 4096, 65536)],
            "moment_checks": [{"dimension": d, "exact": haar_moments(d),
                               "sample": sample_moments(d)} for d in (2, 16, 64)]}


if __name__ == "__main__":
    result = run()
    Path(__file__).with_name("spectral_record_typicality_results.json").write_text(
        json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
