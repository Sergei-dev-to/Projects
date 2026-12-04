"""Bare physical oscillator force kernel, excluding collective radius.

Units have hbar=1. These are local quadratic diagnostics, not a thermalizing
matrix evolution or a public-record construction.
"""

import numpy as np


def mode_data(n, kappa, alpha):
    rows = []
    for ell in range(1, n):
        rows.append((ell, 1, 2*ell+3,
                     ell*(kappa*kappa*(ell-1)+2*alpha*kappa),
                     2*ell*(kappa*(ell-1)+alpha), 2*ell*(ell-1)))
        if ell > 1:
            rows.append((ell, -1, 2*ell-1,
                         (ell+1)*(kappa*kappa*(ell+2)-2*alpha*kappa),
                         2*(ell+1)*(kappa*(ell+2)-alpha), 2*(ell+1)*(ell+2)))
    result = np.asarray(rows, float)
    if len(rows) == 0 or np.any(result[:, 3] <= 0):
        raise ValueError('Require stable nonradial modes with n >= 2.')
    return result


def oscillator_kernel(curvature, first, second, temperature, time=0.):
    if curvature <= 0 or temperature < 0:
        raise ValueError('Require positive curvature and nonnegative temperature.')
    omega = np.sqrt(curvature)
    occupation = (0. if temperature == 0 else
                  np.exp(-omega/temperature)/(-np.expm1(-omega/temperature)))
    rate = first/(2*omega)
    rate_derivative = second/(2*omega)-first*first/(4*omega**3)
    pair_weight = first*first/(8*omega*omega)*((occupation+1)**2+occupation**2)
    constant_weight = rate*rate*occupation*(occupation+1)
    collisionless = (occupation+.5)*rate_derivative
    isothermal = collisionless-(constant_weight/temperature if temperature else 0.)
    return dict(omega=omega, occupation=occupation,
                mean_force=(occupation+.5)*rate,
                pair_threshold=2*omega,
                pair_weight=pair_weight, constant_weight=constant_weight,
                symmetric_correlation=pair_weight*np.cos(2*omega*time)+constant_weight,
                force_commutator=-1j*first*first/(4*omega*omega)
                *(2*occupation+1)*np.sin(2*omega*time),
                collisionless_curvature=collisionless,
                isothermal_curvature=isothermal)


def sphere_kernel(n, kappa, alpha, temperature, time=0.):
    data = mode_data(n, kappa, alpha)
    kernels = [oscillator_kernel(row[3], row[4], row[5], temperature, time)
               for row in data]
    totals = {key: sum(row[2]*kernel[key] for row, kernel in zip(data, kernels))
              for key in ('mean_force', 'pair_weight', 'constant_weight',
                          'symmetric_correlation', 'force_commutator',
                          'collisionless_curvature', 'isothermal_curvature')}
    totals['minimum_pair_threshold'] = min(k['pair_threshold'] for k in kernels)
    totals['mode_count'] = int(sum(data[:, 2]))
    return totals


def thermal_free_energy(n, kappa, alpha, temperature):
    data = mode_data(n, kappa, alpha)
    omega = np.sqrt(data[:, 3])
    energy = omega/2
    if temperature:
        energy += temperature*np.log(-np.expm1(-omega/temperature))
    return float(data[:, 2] @ energy)
