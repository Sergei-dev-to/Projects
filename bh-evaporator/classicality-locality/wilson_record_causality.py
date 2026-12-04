"""Imperfect records in the quaternion Wilson-loop signalling witness.

The recording unitary is counterfactual for simultaneous spacelike use.
This audits causality; it is not a local gauge-theory implementation.
"""
import numpy as np

from record_geometry_gate import pure_reduced


def record_unitaries(overlap):
    if not np.isfinite(overlap) or not 0 <= overlap <= 1:
        raise ValueError("real record overlap must lie in [0,1]")
    swap = np.array([[0., 1., 0.], [1., 0., 0.], [0., 0., 1.]])
    sine = np.sqrt(1-overlap**2)
    rotate = np.array([[1., 0., 0.], [0., overlap, -sine], [0., sine, overlap]])
    return np.array([np.eye(3), swap, rotate @ swap])


def witness(overlap, copies=1):
    """Independent source interactions, not fanout of an existing record.

    A=(no linked flux,+flux,-flux), B=(+flux,-flux), record dimension3.
    record_error permits joint access to all copies.
    """
    unitaries = record_unitaries(overlap)
    if not isinstance(copies, (int, np.integer)) or not 1 <= copies <= 6:
        raise ValueError("one through six explicit copies required")
    vectors = [np.array([1.]) for _ in range(3)]
    for _ in range(copies):
        vectors = [np.kron(vectors[i], unitaries[i, :, 0]) for i in range(3)]
    labels = np.array([[0, 0], [2, 1], [1, 2]])
    bob = np.ones(2)/np.sqrt(2)
    alice = (np.array([1., 0., 0.]), np.array([0., 1., 1.])/np.sqrt(2))
    outputs = []
    charged = np.array([1., -1.])/np.sqrt(2)
    probabilities = []
    for a in alice:
        state = np.zeros((3, 2, len(vectors[0])))
        for i in range(3):
            for j in range(2):
                state[i, j] = a[i]*bob[j]*vectors[labels[i, j]]
        reduced = pure_reduced(state, state.shape, (1,))
        outputs.append(reduced)
        probabilities.append(float(charged @ reduced @ charged))
    total_overlap = overlap**copies
    return {
        "bob_states": outputs,
        "charge_probabilities": probabilities,
        "signal": probabilities[1]-probabilities[0],
        "record_error": (1-np.sqrt(1-total_overlap**2))/2,
        "record_overlap": total_overlap,
        "causal_approximation_error_lower": (1-total_overlap)/4,
    }


def fanned_record_vectors(overlap, copies=1):
    """One capture followed by coherent copying in its Helstrom readout basis.

    The output registers carry correlated outcomes. Their joint overlap
    stays unchanged; copies do not implement repeated source interactions.
    """
    initial = record_unitaries(overlap)[:, :, 0]
    if not isinstance(copies, (int, np.integer)) or not 1 <= copies <= 6:
        raise ValueError("one through six explicit output registers required")
    delta = np.outer(initial[1], initial[1])-np.outer(initial[2], initial[2])
    _, basis = np.linalg.eigh(delta)
    amplitudes = initial @ basis
    output = np.zeros((3, 3**copies))
    for label in range(3):
        index = label*sum(3**j for j in range(copies))
        output[:, index] = amplitudes[:, label]
    return output


def charge_probability(probabilities, gram):
    """Finite-group witness: identical conditional outcome weights on each row."""
    p = np.asarray(probabilities, dtype=float)
    gram = np.asarray(gram, dtype=complex)
    if (p.ndim != 1 or not len(p) or np.any(p < 0)
            or not np.all(np.isfinite(p)) or not np.isclose(p.sum(), 1)
            or gram.shape != (len(p), len(p)) or not np.all(np.isfinite(gram))
            or not np.allclose(gram, gram.conj().T)
            or not np.allclose(np.diag(gram), 1)
            or np.linalg.eigvalsh(gram).min() < -1e-10):
        raise ValueError("probability vector and normalized positive Gram matrix required")
    return float(1-np.vdot(p, gram @ p).real)
