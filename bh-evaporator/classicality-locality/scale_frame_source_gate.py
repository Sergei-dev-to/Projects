"""Tree-level scalar-tensor pole audit, not an emergent-spacetime model.

Jordan action: F*R/2 - (partial fields)^2/2 - V; probe mass y*h+m0.
Einstein units M_P=1. The vacuum is (phi,h)=(r,a*r), V=lambda*(h^2-a^2*phi^2)^2.
"""

import numpy as np
from scipy.linalg import eigh


def vacuum_data(radius=1., ratio=.3, xi=.7, zeta=.2, coupling=.4,
                yukawa=.8, explicit_mass=0.):
    if min(radius, xi, coupling) <= 0 or zeta < 0:
        raise ValueError("Require positive radius, xi and coupling, and nonnegative zeta")
    fields = np.array([radius, ratio*radius])
    weights = np.array([xi, zeta])
    f = np.dot(weights, fields**2)
    df = 2*weights*fields
    kinetic = np.eye(2)/f+1.5*np.outer(df, df)/f**2
    valley_gradient = np.array([-2*ratio**2*radius, 2*ratio*radius])
    hessian = 2*coupling*np.outer(valley_gradient, valley_gradient)/f**2
    jordan_mass = yukawa*fields[1]+explicit_mass
    mass = jordan_mass/np.sqrt(f)
    current = np.array([0., yukawa])/np.sqrt(f)-jordan_mass*df/(2*f**1.5)
    eigenvalues, modes = eigh(hessian, kinetic)
    residues = (modes.T@current)**2
    return dict(fields=fields, f=f, kinetic=kinetic, hessian=hessian,
                mass=mass, current=current, eigenvalues=eigenvalues,
                modes=modes, residues=residues)


def exchange(momentum_squared, data):
    if momentum_squared <= 0:
        raise ValueError("Use positive Euclidean momentum squared")
    current = data["current"]
    inverse = momentum_squared*data["kinetic"]+data["hessian"]
    return current@np.linalg.solve(inverse, current)


if __name__ == "__main__":
    for explicit_mass in (0., .2):
        data = vacuum_data(explicit_mass=explicit_mass)
        print(f"Explicit Jordan mass: {explicit_mass}")
        print(f"Scalar pole masses squared: {data['eigenvalues']}")
        print(f"Source pole residues: {data['residues']}")
        print(f"Current along scale orbit: {data['current']@data['fields']:.12g}")
