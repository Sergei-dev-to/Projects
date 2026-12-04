"""Joint coherent information does not certify prescribed regional recovery.

This is a diagnostic of a recovery objective, not emergent spacetime.
Entropies are in bits. The two logical regions are fixed throughout.
"""

import numpy as np

from central_record_recovery import X
from record_geometry_gate import partial_trace, pure_reduced
from record_graph_null import entropy


def mixing_unitary(angle):
    if not np.isfinite(angle):
        raise ValueError("angle must be finite")
    return np.cos(angle)*np.eye(4)+1j*np.sin(angle)*np.kron(X, X)


def choi_state(angle):
    """Normalized Choi vector, order A, B, reference-a, reference-b."""
    return mixing_unitary(angle).reshape(-1)/2


def diagnostics(angle):
    u = mixing_unitary(angle)
    state = choi_state(angle)
    joint = np.outer(state, state.conj())
    output = partial_trace(joint, (2, 2, 2, 2), (0, 1))
    a = partial_trace(joint, (2, 2, 2, 2), (0,))
    ara = partial_trace(joint, (2, 2, 2, 2), (0, 2))
    zero = np.array([1., 0.])
    plus = np.ones(2)/np.sqrt(2)
    minus = np.array([1., -1.])/np.sqrt(2)
    ap = pure_reduced(u.conj().T @ np.kron(zero, plus), (2, 2), (0,))
    am = pure_reduced(u.conj().T @ np.kron(zero, minus), (2, 2), (0,))
    distance = np.sum(abs(np.linalg.eigvalsh(ap-am)))/2
    entangled_output = u[:, 0]
    return dict(joint_coherent_information=entropy(output)-entropy(joint),
                regional_coherent_information=entropy(a)-entropy(ara),
                entanglement_fidelity=abs(np.trace(u)/4)**2,
                inverse_signalling_distance=float(distance),
                local_decoder_half_diamond_lower_bound=float(distance/2),
                output_regional_entropy=entropy(pure_reduced(entangled_output, (2, 2), (0,))))


def resource_encoding(angle):
    """Append a Bell resource; physical ordering A1,B1,A2,B2."""
    bell = np.array([1., 0., 0., 1.])/np.sqrt(2)
    return np.kron(mixing_unitary(angle), bell[:, None])


if __name__ == '__main__':
    print('angle   joint Ic   regional Ic   identity Fe   local recovery error lower bound')
    for angle in (.01, .1, .3, np.pi/4):
        d = diagnostics(angle)
        print(f"{angle:.5f} {d['joint_coherent_information']:10.7f} "
              f"{d['regional_coherent_information']:13.7f} "
              f"{d['entanglement_fidelity']:13.7f} "
              f"{d['local_decoder_half_diamond_lower_bound']:33.7f}")
