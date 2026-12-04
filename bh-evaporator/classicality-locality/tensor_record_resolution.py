"""Instrument resolution in the leading-phase model, not a detector theory."""

import json
from pathlib import Path

import numpy as np

from tensor_triad_record_gate import commuting_readout


def velocity_reader(scale, resolution_power=0., sigmas=(.1, .1),
                    first=(.2, 0.), second=(.15, 0.)):
    """Velocity noise std sigma*a**(-p) becomes momentum std sigma*a**(3-p).

    Free-mode normalization factors are absorbed into sigmas. Both phase
    couplings grow as a. Coordinates and background remain assumed inputs.
    """
    if scale <= 0:
        raise ValueError("positive scale factor required")
    variances = np.asarray(sigmas)**2*scale**(6-2*resolution_power)
    result = commuting_readout(scale*np.asarray(first), scale*np.asarray(second), variances)
    result['scale_factor'] = scale
    result['resolution_power'] = resolution_power
    return result


def example():
    return {"scope": "Additive independent Gaussian instrument noise in leading phase model",
            "rows": [velocity_reader(a, p) for p in (0., 2., 3.) for a in (1., 10., 100., 1000.)]}


if __name__ == '__main__':
    result = example()
    Path(__file__).with_name('tensor_record_resolution_results.json').write_text(
        json.dumps(result, indent=2)+'\n', encoding='ascii')
    print(json.dumps(result, indent=2))
