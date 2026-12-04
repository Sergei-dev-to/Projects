"""Local phase preparation and native number records in a finite Fermi gas.

This is a controlled test of folded-fluid access, not emergent spacetime.
"""

import json

import numpy as np
from scipy.optimize import brentq, minimize_scalar


def bump(x, width):
    y = np.asarray(x) / width
    result = np.zeros_like(y, dtype=float)
    inside = np.abs(y) < 1
    result[inside] = np.exp(1 - 1 / (1-y[inside]**2))
    return result


def bump_derivatives(x, width):
    y = np.asarray(x, dtype=float) / width
    first = np.zeros_like(y)
    second = np.zeros_like(y)
    inside = np.abs(y) < 1
    z = y[inside]
    f = np.exp(1 - 1/(1-z*z))
    l1 = -2*z/(1-z*z)**2
    l2 = -2*(1+3*z*z)/(1-z*z)**3
    first[inside] = f*l1/width
    second[inside] = f*(l1*l1+l2)/width**2
    return first, second


def initial_orbitals(sites=1024, hbar=0.025, p_fermi=1.0, amplitude=0.5,
                     width=0.7, sign=1, length=2*np.pi):
    if sites < 8 or hbar <= 0 or width <= 0 or width >= length/2:
        raise ValueError("Require positive scales and a pulse smaller than the ring")
    x = np.arange(sites)*length/sites - length/2
    edge = int(np.floor(p_fermi*length/(2*np.pi*hbar)))
    if 2*edge+1 >= sites:
        raise ValueError("Fermi sea must not fill the lattice")
    momenta = np.arange(-edge, edge+1)*2*np.pi/length
    orbitals = np.exp(1j*x[:, None]*momenta[None, :])/np.sqrt(sites)
    orbitals *= np.exp(1j*sign*amplitude*bump(x, width)/hbar)[:, None]
    return x, orbitals


def evolve(orbitals, hbar, time, length=2*np.pi, dispersion="lattice"):
    sites = len(orbitals)
    dx = length/sites
    k = np.fft.fftfreq(sites, d=dx)*2*np.pi
    if dispersion == "lattice":
        energy = hbar*hbar/dx**2*(1-np.cos(k*dx))
    elif dispersion == "spectral":
        energy = (hbar*k)**2/2
    else:
        raise ValueError("Unknown dispersion")
    transformed = np.fft.fft(orbitals, axis=0)
    return np.fft.ifft(np.exp(-1j*energy*time/hbar)[:, None]*transformed, axis=0)


def number_distribution(orbitals, mask):
    local = orbitals[mask]
    gram = local.conj().T @ local
    eig = np.linalg.eigvalsh(gram)
    if eig.min() < -1e-9 or eig.max() > 1+1e-9:
        raise ValueError("Invalid restricted correlation spectrum")
    eig = np.clip(eig, 0, 1)
    distribution = np.array([1.0])
    for probability in eig:
        distribution = np.convolve(distribution, [1-probability, probability])
    return distribution


def number_readout(a, b):
    if len(a) != len(b):
        raise ValueError("Distributions must use the same count outcomes")
    decide_b = b > a
    error_a = a[decide_b].sum()
    error_b = b[~decide_b].sum()
    return {"equal_prior_error": float((error_a+error_b)/2),
            "conditional_errors": [float(error_a), float(error_b)],
            "decide_plus_counts": np.flatnonzero(decide_b).tolist(),
            "means": [float(np.arange(len(a))@a), float(np.arange(len(b))@b)]}


def fold_time(sign, amplitude=0.5, width=0.7):
    grid = np.linspace(-0.999*width, 0.999*width, 2001)
    curvature = sign*amplitude*bump_derivatives(grid, width)[1]
    index = np.argmin(curvature)
    lo, hi = grid[max(0, index-2)], grid[min(len(grid)-1, index+2)]
    result = minimize_scalar(lambda x: float(sign*amplitude*bump_derivatives(x, width)[1]),
                             bounds=(lo, hi), method="bounded")
    return -1/result.fun


def classical_edges(position, time, sign, amplitude=0.5, width=0.7,
                    p_fermi=1.0, length=2*np.pi):
    """All continuum Fermi-edge intersections with one position on the ring."""
    grid = np.linspace(-length/2, length/2, 6001)
    derivative = bump_derivatives(grid, width)[0]
    velocities = []
    for edge in (-p_fermi, p_fermi):
        mapped = grid + time*(edge+sign*amplitude*derivative)
        low_image = int(np.floor((mapped.min()-position)/length))-1
        high_image = int(np.ceil((mapped.max()-position)/length))+1
        for winding in range(low_image, high_image+1):
            target = position+winding*length
            delta = mapped-target
            crossings = np.flatnonzero(delta[:-1]*delta[1:] < 0)
            roots = list(grid[np.flatnonzero(delta == 0)])
            for i in crossings:
                roots.append(brentq(lambda q: q+time*(edge+sign*amplitude*bump_derivatives(q, width)[0])-target,
                                     grid[i], grid[i+1]))
            velocities.extend(float(edge+sign*amplitude*bump_derivatives(q, width)[0]) for q in roots)
    return sorted(velocities)


def experiment(sites=1024, hbar=0.025, time=1.0, center=1.7, span=0.6,
               amplitude=0.5, width=0.7, dispersion="lattice"):
    branches = []
    for sign in (-1, 1):
        x, initial = initial_orbitals(sites, hbar, amplitude=amplitude, width=width, sign=sign)
        branches.append(evolve(initial, hbar, time, dispersion=dispersion))
    result = []
    for side in (-1, 1):
        mask = np.abs(x-side*center) < span/2
        probabilities = [number_distribution(v, mask) for v in branches]
        result.append(number_readout(*probabilities))
    return {"sites": sites, "particles": branches[0].shape[1], "hbar": hbar,
            "time": time, "center": center, "span": span,
            "fold_times": [fold_time(s, amplitude, width) for s in (-1, 1)],
            "readouts": result}


if __name__ == "__main__":
    print(json.dumps([experiment(time=t, center=c) for t in (0, .5, 1., 1.5)
                      for c in (1.2, 1.7, 2.2)], indent=2))
