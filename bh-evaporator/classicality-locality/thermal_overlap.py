"""Exact mixed-temperature degree-filtered overlap and noise-channel control.

The channel representation below applies to parity-even operators. The
individual Majorana channels are the standard parity-breaking SYK noise.
"""

import numpy as np

from syk_thermal_records import majorana_product
from thermal_weight_access import majorana_pauli_indices, pauli_coefficients


def mixed_overlap(first, second, z):
    if not 0 <= z <= 1 or first.shape != second.shape:
        raise ValueError("Matching operators and 0 <= z <= 1 required")
    number = 2*(len(first).bit_length()-1)
    indices, degrees = majorana_pauli_indices(number)
    a = pauli_coefficients(first)[indices]
    b = pauli_coefficients(second)[indices]
    return float(np.sum(a.conj()*b*z**degrees).real)


def even_noise_filter(operator, z):
    if not 0 <= z <= 1:
        raise ValueError("0 <= z <= 1 required")
    number = 2*(len(operator).bit_length()-1)
    parity = np.array([(-1)**i.bit_count() for i in range(len(operator))])
    if not np.allclose(operator, parity[:, None]*operator*parity[None, :], atol=1e-12):
        raise ValueError("Single-Majorana noise equals the degree filter only on even operators")
    result = operator.copy()
    probability = (1-z)/2
    for j in range(number):
        rows, amplitudes = majorana_product(number, (j,))
        amplitudes *= np.sqrt(2)
        conjugated = np.empty_like(result)
        conjugated[np.ix_(rows, rows)] = amplitudes[:, None]*result*amplitudes.conj()[None, :]
        result = (1-probability)*result + probability*conjugated
    return result


def triangle_variance(number, coupling=1.0):
    """Exact disorder mean of ||P_4 H^2/2||_HS,normalized squared.

    This is the beta^4 coefficient of the quadratic-in-couplings contribution
    to degree-four thermal weight, not the full beta^4 thermal-weight coefficient.
    """
    from math import comb

    if number < 6:
        return 0.0
    variance = 6*coupling**2/(16*number**3)
    return comb(number, 4)*3*comb(number-4, 2)*variance**2
