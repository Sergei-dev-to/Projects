"""Tree exchange for five canonical de Sitter oscillators on a fixed background.

Two vertices SAB and CDB; no claim of full constrained gravity or spatial records.
Couplings and the physical tensor normalization are stripped off.
"""

import json
from pathlib import Path

import numpy as np
from scipy.integrate import quad


def primitive(k, time):
    k = np.asarray(k)
    total = k.sum()
    pairs = k[0]*k[1] + k[0]*k[2] + k[1]*k[2]
    return -1/time + k.prod()*time/total + 1j*(pairs/total + k.prod()/total**2)


def contour_integral(function, eta, tilt=.4):
    direction = 1 - 1j*tilt
    def integrand(x):
        return direction * function(eta-direction*x)
    real, re = quad(lambda x: integrand(x).real, 0, np.inf,
                    epsabs=1e-9, epsrel=2e-11, limit=500)
    imag, im = quad(lambda x: integrand(x).imag, 0, np.inf,
                    epsabs=1e-9, epsrel=2e-11, limit=500)
    return real + 1j*imag, re + im


def amplitudes(magnitudes, eta, tilt=.4):
    """Return stripped f1, f2, h: divide f1/f2 by their three N factors,
    and h by N_S N_A N_C N_D N_B**2, where N_k=(2k**3)**(-1/2).
    """
    k = np.asarray(magnitudes, dtype=float)
    if k.shape != (5,) or np.any(k <= 0) or eta >= 0 or tilt <= 0:
        raise ValueError("five positive momenta, negative eta and positive tilt required")
    first, second = k[[0, 1, 4]], k[[2, 3, 4]]
    f1 = -1j*np.exp(1j*first.sum()*eta)*primitive(first, eta)
    f2 = -1j*np.exp(1j*second.sum()*eta)*primitive(second, eta)
    def integrand(time):
        term1 = np.prod(1-1j*k[:2]*time)*primitive(second, time)
        term2 = np.prod(1-1j*k[2:4]*time)*primitive(first, time)
        return -np.exp(1j*k[:4].sum()*time)*(1+1j*k[4]*time)*(term1+term2)/time**2
    h, error = contour_integral(integrand, eta, tilt)
    return f1, f2, h, error


def quadrature_modes(magnitudes, eta, momenta=()):
    k = np.asarray(magnitudes, dtype=float)[:4]
    v = (1+1j*k*eta)*np.exp(-1j*k*eta)
    for j in momenta:
        v[j] *= -.5j/(1+k[j]**2*eta**2)
    return v


def correlator(magnitudes, eta, momenta=(), tilt=.4):
    """Connected coefficient of g1*g2 and N_S N_A N_C N_D N_B**2.

    X=Q/N and Pbar=N*(pi-alpha Q), alpha=k**2/[eta*(1+k**2 eta**2)].
    """
    f1, f2, h, error = amplitudes(magnitudes, eta, tilt)
    v = quadrature_modes(magnitudes, eta, momenta)
    return assemble_correlator(f1, f2, h, v, error)


def assemble_correlator(f1, f2, h, v, error=0.):
    virtual = 2*np.real(h*np.prod(v))
    cut = 2*np.real(f1.conjugate()*f2*v[0].conjugate()*v[1].conjugate()*v[2]*v[3])
    return {"total": float(virtual+cut), "virtual": float(virtual),
            "cut": float(cut), "integration_error_bound_estimate": float(2*abs(np.prod(v))*error)}


def example():
    # Magnitudes of q=(.1,0,0), p=(-.1,0,10), c=(3,0,-5), d=(-3,0,-5).
    k = [.1, np.sqrt(100.01), np.sqrt(34), np.sqrt(34), 10.]
    rows = []
    for eta in (-.1, -.03, -.01, -.003, -.001):
        fields = correlator(k, eta)
        mixed = correlator(k, eta, (1, 2))
        rows.append({"eta": eta, "fields": fields, "mixed_X_P_P_X": mixed,
                     "eta_squared_mixed": eta**2*mixed["total"]})
    return {"scope": "Selected canonical oscillators, coupling/normalization stripped; fixed background",
            "momenta": list(map(float, k)), "rows": rows}


if __name__ == "__main__":
    result = example()
    Path(__file__).with_name("tensor_exchange_record_results.json").write_text(
        json.dumps(result, indent=2)+"\n", encoding="ascii")
    print(json.dumps(result, indent=2))
