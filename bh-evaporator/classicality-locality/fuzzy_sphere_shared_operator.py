"""Native Hessian decomposition and source-linear probe comparison.

An operator identity and finite-N diagnostic, not a causal metric or GR proof.
"""
import json
import numpy as np
from fuzzy_sphere_physical_modes import comm, physical_modes
from fuzzy_sphere_receiver_covariance import batch_hessian
from fuzzy_sphere_receiver_admission import block_smearing


def cap_silent_source(x):
    """Degree-five axial source, zero on both rank-two end caps.

    Defined on the unit fuzzy sphere with N>=6; norm matches the central
    rank-two strain. Low polynomial degree is not compact spatial support.
    """
    n = len(x[2])
    if n < 6:
        raise ValueError('Require N>=6 for a nonzero cap-silent polynomial.')
    values, rotation = np.linalg.eigh(x[2])
    j = (n-1)/2
    if not np.allclose(values, np.arange(n)-j):
        raise ValueError('Require the unit-sphere axis spectrum.')
    polynomial = values*(values**2-j*j)*(values**2-(j-1)**2)
    polynomial /= np.sqrt(2.)*np.linalg.norm(polynomial)
    u = np.zeros_like(x)
    u[2] = (rotation*polynomial) @ rotation.conj().T
    return u


def parts(x, batch, alpha=1.):
    laplace = np.asarray([sum(comm(b, comm(b, batch[:, i])) for b in x) for i in range(3)]).swapaxes(0, 1)
    divergence = sum(comm(x[j], batch[:, j]) for j in range(3))
    gauge = np.asarray([comm(divergence, x[i]) for i in range(3)]).swapaxes(0, 1)
    curvature = np.zeros_like(batch)
    for i in range(3):
        for j in range(3):
            field = comm(x[i], x[j])
            for k in range(3):
                sign = (i-j)*(j-k)*(k-i)/2
                field = field-1j*alpha*sign*x[k]
            curvature[:, i] += 2*comm(field, batch[:, j])
    return dict(laplace=laplace, curvature=curvature, gauge=gauge)


def derivative(n=6, profile='localized'):
    m = physical_modes(n)
    values, rotation = np.linalg.eigh(m['physical'])
    basis = np.einsum('da,dijk->aijk', m['transverse'] @ rotation, m['vectors'])
    x = m['background']
    u = np.zeros_like(x)
    if profile == 'localized':
        u[2] = block_smearing(x[2], (n//2-1, n//2))
    elif profile == 'quadrupole':
        u[2] = (x[2] @ x[2]-np.trace(x[2] @ x[2]).real/n*np.eye(n))/((n-1)/2)
    elif profile == 'cap_silent':
        u = cap_silent_source(x)
    else:
        raise ValueError('Unknown source profile.')
    plus, minus = parts(x+u, basis), parts(x-u, basis)
    project = lambda a: np.einsum('aijk,bikj->ab', basis, a).real
    components = {key: project((plus[key]-minus[key])/2) for key in plus}
    native = project((batch_hessian(x+u, basis, 1.)-batch_hessian(x-u, basis, 1.))/2)
    return dict(n=n, profile=profile, eigenvalues=values, components=components,
                native=native, source=u, background=x, basis=basis)


def summarize(n=6, profile='localized'):
    d = derivative(n, profile)
    components = d['components']
    sectors = []
    for ell in range(1, n):
        selected = abs(d['eigenvalues']-ell*(ell+1)) < 1e-8
        norms = {key: float(np.linalg.norm(value[:, selected], 2)) for key, value in components.items()}
        sectors.append(dict(ell=ell, **norms,
                            curvature_to_laplace=norms['curvature']/norms['laplace']))
    return dict(n=n, profile=profile,
        identity_error=float(np.linalg.norm(d['native']-sum(components.values()))),
        projected_gauge_derivative=float(np.linalg.norm(components['gauge'])),
        source_frobenius_norm=float(np.linalg.norm(d['source'])), sectors=sectors,
        interpretation='Source-linear native physical stiffness decomposition. Global sector norms, not localized eikonal propagation or a common-emergence result.')


if __name__ == '__main__':
    print(json.dumps([summarize(6, profile) for profile in ('localized', 'quadrupole')], indent=2))
