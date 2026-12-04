"""Local coefficient checks; no cutoff or finite-time error bound."""
import json
import numpy as np
from fuzzy_sphere_quantum_chart import chart, geometry, matrices, sphere_point
from fuzzy_sphere_physical_modes import potential, hessian_action, inner


def coefficients(n, xi):
    c = chart(n)
    q0 = sphere_point(c, 1.)
    g0 = geometry(c, q0)
    b = np.einsum('p,pag->ag', xi, c['b_derivatives'])
    inverse = np.linalg.inv(g0['fp'])
    gram = inverse @ inverse.T
    metric2 = b @ gram @ b.T
    divergence2 = np.zeros(len(xi))
    for j, db in enumerate(c['b_derivatives']):
        divergence2 += (db @ gram @ b.T+b @ gram @ db.T)[j]
    background, direction = matrices(c, q0), matrices(c, xi)
    dh = (hessian_action(background+direction, direction, 1.)
          -hessian_action(background-direction, direction, 1.))/2
    return dict(metric2=metric2, divergence2=divergence2,
        scalar2=n*g0['flat_measure_scalar'],
        potential2=inner(direction, hessian_action(background, direction, 1.))/2,
        potential3=inner(direction, dh)/6,
        potential4=potential(direction, 0.))


def check(n=3, parameters=(.08, .04, .02), seed=7281):
    c = chart(n)
    rng = np.random.default_rng(seed)
    xi = rng.normal(size=len(c['matrices']))
    xi /= np.linalg.norm(xi)
    q0 = sphere_point(c, 1.)
    coeff = coefficients(n, xi)
    base = potential(matrices(c, q0), 1.)
    result = []
    for lam in parameters:
        q = q0+lam*xi
        g = geometry(c, q)
        div = g['drift']-g['inverse_metric'] @ g['log_gradient']
        polynomial = base+sum(lam**k*coeff['potential'+str(k)] for k in (2, 3, 4))
        result.append(dict(parameter=lam,
            metric_coefficient_error=float(np.linalg.norm((g['inverse_metric']-np.eye(len(xi)))/lam**2-coeff['metric2'])),
            divergence_coefficient_error=float(np.linalg.norm(div/lam-coeff['divergence2'])),
            scalar_coefficient_error=float(abs(n*g['flat_measure_scalar']-coeff['scalar2'])),
            potential_polynomial_error=float(abs(potential(matrices(c, q), 1.)-polynomial))))
    return dict(n=n, seed=seed, samples=result,
        interpretation='Pointwise regular-chart coefficients, not a Gaussian norm or evolution bound.')


if __name__ == '__main__':
    print(json.dumps([check(n) for n in (2, 3)], indent=2))
