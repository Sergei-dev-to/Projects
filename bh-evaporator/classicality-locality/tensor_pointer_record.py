"""Gaussian quantum pointers for the spectral phase model.

Impulse approximation at fixed a; not spatial detectors or full inflation.
D is supplied as an ideal classical measurement register.
"""

import json
from pathlib import Path

import numpy as np
from scipy.special import roots_hermitenorm


def pointer_distance(scale, d, widths=(.1, .1), gains=(1., 1.),
                     first=(.2, 0.), second=(.15, 0.), nodes=8):
    """Trace distance of both complete pointers conditioned on D=d.

    Coupling exp[-i sum_j gains_j*a**(-3)*p_j*P_pointer_j].
    Initial pointer position variance widths_j**2.
    """
    if scale <= 0 or np.any(np.asarray(widths) <= 0):
        raise ValueError('positive scale and pointer widths required')
    first, second = scale*np.asarray(first), scale*np.asarray(second)
    factors = np.asarray(gains)*scale**(-3)/(2*np.asarray(widths))
    diagonal = factors**2*np.array([.25+first@first, .25+d*d*(second@second)])
    cross = factors.prod()*d*(first@second)
    x, w = roots_hermitenorm(nodes)
    w /= np.sqrt(2*np.pi)
    u, v = np.meshgrid(x, x, indexing='ij')
    amplitude = np.sqrt(np.outer(w, w)).ravel()
    du, dv = u.ravel()[:, None]-u.ravel()[None, :], v.ravel()[:, None]-v.ravel()[None, :]
    base = .5*(diagonal[0]*du**2+diagonal[1]*dv**2)
    z = cross*du*dv
    # Stable difference of exp(-base-z) and exp(-base+z), including tiny signals.
    difference = -np.sign(z)*np.exp(-base+abs(z))*(-np.expm1(-2*abs(z)))
    delta = amplitude[:, None]*amplitude[None, :]*difference
    return float(abs(np.linalg.eigvalsh(delta)).sum()/2)


def pointer_and_register_distance(scale, nodes=8, register_nodes=16, **kwargs):
    x, w = roots_hermitenorm(register_nodes)
    # This straightforward quadrature converges slowly near |d|=0; finite-node
    # values are controls, not rigorous bounds. Use the conditional test for limits.
    return float(sum(weight*pointer_distance(scale, d, nodes=nodes, **kwargs)
                     for d, weight in zip(x, w))/np.sqrt(2*np.pi))


def example():
    return {"scope": "Two finite Gaussian pointers, spectral impulsive coupling, D register given",
            "rows": [{"a": a, "d": 1., "distance_n6": pointer_distance(a, 1., nodes=6),
                      "distance_n10": pointer_distance(a, 1., nodes=10),
                      "a4_distance_n10": a**4*pointer_distance(a, 1., nodes=10)}
                     for a in (3., 10., 30., 100.)],
            "predicted_a4_conditional_limit": 3.}


if __name__ == '__main__':
    result = example()
    Path(__file__).with_name('tensor_pointer_record_results.json').write_text(
        json.dumps(result, indent=2)+'\n', encoding='ascii')
    print(json.dumps(result, indent=2))
