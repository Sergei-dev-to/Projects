"""Analytic circle null tensor and the real phase Hessian along its saddle.

Hessian determinants alone are not physical probabilities or a complete
Morse-Bott stationary-phase measure.
"""

from itertools import permutations

import numpy as np

from ctm_saddle_locality import circle_saddle, symmetric_basis


def circle_null_tensor(model):
    if model["P"].shape != (5, 5, 5):
        raise ValueError("Analytic formula here is for cutoff 2")
    orbit = model["orbit"]
    amplitudes = np.array([orbit[0, 0], orbit[0, 1], orbit[0, 1],
                           orbit[0, 3], orbit[0, 3]])
    # Determinant of the Hermitian 3x3 Toeplitz moment matrix.
    monomials = {(0, 0, 0): 1, (0, 1, 1): -2, (0, 2, 2): -2,
                 (0, 3, 3): -1, (0, 4, 4): -1, (1, 1, 3): 2,
                 (2, 2, 3): -2, (1, 2, 4): 4}
    tensor = np.zeros((5,)*3)
    for key, coefficient in monomials.items():
        entries = set(permutations(key))
        value = coefficient/(len(entries)*np.prod(amplitudes[list(key)]))
        for entry in entries:
            tensor[entry] = value
    return tensor/np.linalg.norm(tensor)


def saddle_variables(model):
    count = len(model["orbit"])
    k = (27*model["Lambda"]/4)**(1/3)
    return model["orbit"]/count**(1/3), np.full(count, np.sqrt(k/3)/count**(1/3)), k


def phase_action(model, momentum, phi, tilde):
    k = (27*model["Lambda"]/4)**(1/3)
    return (-np.sum(momentum*model["Q"])
            + np.einsum("abc,ia,ib,ic->", momentum, phi, phi, phi)
            - k*np.sum(phi*phi*tilde[:, None])+np.sum(tilde**3))


def phase_hessian(model, momentum):
    """Variables: orthonormal P components, all phi, all tilde_phi."""
    phi, tilde, k = saddle_variables(model)
    count, dimension = phi.shape
    basis = symmetric_basis(dimension)
    tensor_count = len(basis)
    tilde_start = tensor_count+count*dimension
    matrix = np.zeros((tilde_start+count,)*2)
    for i in range(count):
        block = slice(tensor_count+i*dimension, tensor_count+(i+1)*dimension)
        mixed = 3*np.einsum("tabc,b,c->ta", basis, phi[i], phi[i])
        matrix[:tensor_count, block] = mixed
        matrix[block, :tensor_count] = mixed.T
        matrix[block, block] = 6*np.einsum("abc,c->ab", momentum, phi[i])-2*k*tilde[i]*np.eye(dimension)
        matrix[block, tilde_start+i] = matrix[tilde_start+i, block] = -2*k*phi[i]
        matrix[tilde_start+i, tilde_start+i] = 6*tilde[i]
    return matrix


def hessian_diagnostic(model, momentum, tolerance=1e-10):
    values = np.linalg.eigvalsh(phase_hessian(model, momentum))
    nonzero = np.abs(values) > tolerance*max(1, np.max(np.abs(values)))
    return {"nullity": np.count_nonzero(~nonzero),
            "log_pseudodeterminant": np.log(np.abs(values[nonzero])).sum(),
            "signature": np.sign(values[nonzero]).sum(),
            "smallest_nonzero": np.min(np.abs(values[nonzero]))}


def lifted_null_modes(model, tolerance=1e-10):
    """Leading t-dependent quadratic form in the base Hessian kernel."""
    h0 = phase_hessian(model, model["P"])
    values, vectors = np.linalg.eigh(h0)
    kernel = vectors[:, np.abs(values) < tolerance*max(1., np.max(np.abs(values)))]
    dh = phase_hessian(model, model["P"]+circle_null_tensor(model))-h0
    slopes, basis = np.linalg.eigh(kernel.T @ dh @ kernel)
    active = np.abs(slopes) > tolerance*max(1., np.max(np.abs(slopes)))
    return slopes[active], kernel @ basis[:, active], kernel


def phase_direction_terms(model, momentum, direction):
    """Exact cubic and quartic coefficients of S(base+s*direction)."""
    phi, tilde, k = saddle_variables(model)
    basis = symmetric_basis(phi.shape[1])
    dp = np.einsum("a,aijk->ijk", direction[:len(basis)], basis)
    dphi = direction[len(basis):len(basis)+phi.size].reshape(phi.shape)
    dtilde = direction[-len(tilde):]
    cubic = (3*np.einsum("abc,ia,ib,ic->", dp, phi, dphi, dphi)
             + np.einsum("abc,ia,ib,ic->", momentum, dphi, dphi, dphi)
             - k*np.sum(dphi*dphi*dtilde[:, None])+np.sum(dtilde**3))
    quartic = np.einsum("abc,ia,ib,ic->", dp, dphi, dphi, dphi)
    return cubic, quartic


if __name__ == "__main__":
    model = circle_saddle(2)
    direction = circle_null_tensor(model)
    phi, tilde, _ = saddle_variables(model)
    print("Regulator-only t center:", -np.sum(model["P"]*direction))
    for strength in (-10., -3., 0., 1., 3., 10.):
        momentum = model["P"]+strength*direction
        print(strength, "action", phase_action(model, momentum, phi, tilde),
              hessian_diagnostic(model, momentum))
