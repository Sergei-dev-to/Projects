"""Finite unitary benchmark, not an emergent-geometry model. Entropies in bits."""

import numpy as np

from record_geometry_gate import partial_trace, pure_reduced
from record_graph_null import entropy


def encoding(theta):
    """Isometry L -> LCD for exp(i theta ZXY) with a Bell resource CD."""
    if not np.isfinite(theta) or not 0 <= theta <= np.pi/4:
        raise ValueError('theta must be finite and in [0, pi/4]')
    alpha = (np.cos(theta)+np.sin(theta))/np.sqrt(2)
    beta = (np.cos(theta)-np.sin(theta))/np.sqrt(2)
    v = np.zeros((8, 2), dtype=complex)
    v[0, 0], v[3, 0] = alpha, beta
    v[4, 1], v[7, 1] = beta, alpha
    return v


def instrument(theta):
    v = encoding(theta)
    return (np.diag([v[0, 0], v[4, 1]]),
            np.diag([v[3, 0], v[7, 1]]))


def corrected_fidelity(theta, corrections):
    """Entanglement fidelity for two conditional CPTP maps, given Kraus lists."""
    if len(corrections) != 2:
        raise ValueError('two conditional corrections required')
    result = 0.
    for k, kraus in zip(instrument(theta), corrections):
        if not kraus or any(np.shape(r) != (2, 2) for r in kraus):
            raise ValueError('each correction needs 2x2 Kraus operators')
        if not np.allclose(sum(r.conj().T @ r for r in kraus), np.eye(2),
                           atol=1e-12, rtol=0):
            raise ValueError('correction must be trace preserving')
        result += sum(abs(np.trace(r @ k))**2 for r in kraus)/4
    return float(result)


def diagnostics(theta):
    v = encoding(theta)
    rho0 = pure_reduced(v[:, 0], (2, 2, 2), (1,))
    rho1 = pure_reduced(v[:, 1], (2, 2, 2), (1,))
    distinguishability = np.sum(abs(np.linalg.eigvalsh(rho0-rho1)))/2
    conditional_entanglement = entropy(rho0)
    # Choi order is L,C,D,R; R fixes the identity of the input qubit.
    choi = v.reshape(-1)/np.sqrt(2)
    joint = pure_reduced(choi, (2, 2, 2, 2), (0, 1, 3))
    output = partial_trace(joint, (2, 2, 2), (0, 1))
    discarded = partial_trace(joint, (2, 2, 2), (0, 2))
    matter = partial_trace(discarded, (2, 2), (0,))
    return dict(record_distance=float(distinguishability),
                record_error=float((1-distinguishability)/2),
                record_information=entropy((rho0+rho1)/2)-conditional_entanglement,
                conditional_resource_entanglement=conditional_entanglement,
                optimal_entanglement_fidelity=corrected_fidelity(
                    theta, ([np.eye(2)], [np.eye(2)])),
                whole_A_coherent_information=entropy(output)-entropy(joint),
                discard_C_coherent_information=entropy(matter)-entropy(discarded))


if __name__ == '__main__':
    for angle in (0., .1, .3, np.pi/4):
        print(angle, diagnostics(angle))
