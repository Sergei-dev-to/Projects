"""Record/geometry dependency gate in the standard three-qutrit code.

This audits a proposed diagnostic, not a model of emergent spacetime.
See RECORD_GEOMETRY_GATE.md. All entropies use bits.
"""
import argparse
import itertools
import json
from pathlib import Path

import numpy as np

from record_graph_null import entropy


def code_isometry():
    code = np.zeros((27, 3), dtype=complex)
    for i, j in itertools.product(range(3), repeat=2):
        code[np.ravel_multi_index((j, (j + i) % 3, (j + 2 * i) % 3), (3, 3, 3)), i] = 1 / np.sqrt(3)
    return code


def encoder_unitary():
    permutation = np.zeros((27, 27))
    for i, j, k in itertools.product(range(3), repeat=3):
        target = (j, (j + i) % 3, (j + 2 * i + k) % 3)
        permutation[np.ravel_multi_index(target, (3, 3, 3)), np.ravel_multi_index((i, j, k), (3, 3, 3))] = 1
    fourier = np.exp(2j * np.pi * np.outer(np.arange(3), np.arange(3)) / 3) / np.sqrt(3)
    return permutation @ np.kron(np.eye(3), np.kron(fourier, np.eye(3)))


def partial_trace(rho, dims, keep):
    dims, keep = tuple(dims), tuple(keep)
    if len(set(keep)) != len(keep) or any(k < 0 or k >= len(dims) for k in keep):
        raise ValueError("invalid subsystem indices")
    rest = tuple(i for i in range(len(dims)) if i not in keep)
    order = keep + rest
    d_keep = int(np.prod([dims[i] for i in keep]))
    d_rest = int(np.prod([dims[i] for i in rest]))
    tensor = rho.reshape(dims + dims).transpose(order + tuple(i + len(dims) for i in order))
    return np.trace(tensor.reshape(d_keep, d_rest, d_keep, d_rest), axis1=1, axis2=3)


def pure_reduced(state, dims, keep):
    rest = tuple(i for i in range(len(dims)) if i not in keep)
    dimension = int(np.prod([dims[i] for i in keep]))
    matrix = state.reshape(dims).transpose(tuple(keep) + rest).reshape(dimension, -1)
    return matrix @ matrix.conj().T


def pair_decoder(pair):
    a, b = pair
    if not 0 <= a < b < 3:
        raise ValueError("ordered pair of distinct code subsystems required")
    missing = 3 - a - b
    decoder = np.zeros((9, 9))
    inverse = pow(b - a, -1, 3)
    for x, y in itertools.product(range(3), repeat=2):
        logical = ((y - x) * inverse) % 3
        junk = (x + (missing - a) * logical) % 3
        decoder[3 * logical + junk, 3 * x + y] = 1
    return decoder


def recover_pair(encoded, pair):
    decoder = pair_decoder(pair)
    rho = partial_trace(encoded, (3, 3, 3), pair)
    return partial_trace(decoder @ rho @ decoder.conj().T, (3, 3), (0,))


def weak_record_unitary(label, angle):
    if label not in range(3) or not 0 <= angle <= np.pi / 2:
        raise ValueError("invalid label or recording angle")
    rotation = np.eye(4)
    rotation[0, 0] = rotation[label + 1, label + 1] = np.cos(angle)
    rotation[label + 1, 0], rotation[0, label + 1] = np.sin(angle), -np.sin(angle)
    return rotation


def record_vectors(angle, fragments):
    if fragments < 1 or int(fragments) != fragments:
        raise ValueError("positive integer fragment count required")
    result = []
    for label in range(3):
        single = weak_record_unitary(label, angle)[:, 0]
        state = np.ones(1)
        for _ in range(fragments):
            state = np.kron(state, single)
        result.append(state)
    return np.column_stack(result)


def strong_environment(kind):
    if kind == "private":
        return code_isometry()
    if kind != "public":
        raise ValueError("unknown environment encoding")
    result = np.zeros((27, 3))
    for label in range(3):
        result[np.ravel_multi_index((label,) * 3, (3,) * 3), label] = 1
    return result


def joint_isometry(environment):
    code = code_isometry()
    return np.column_stack([np.kron(code[:, i], environment[:, i]) for i in range(3)])


def boundary_channel(logical, environment):
    code = code_isometry()
    overlap = environment.conj().T @ environment
    return code @ (logical * overlap.T) @ code.conj().T


def boundary_metrics(logical):
    code = code_isometry()
    encoded = code @ logical @ code.conj().T
    singles = [entropy(partial_trace(encoded, (3, 3, 3), (i,))) for i in range(3)]
    pairs = [entropy(partial_trace(encoded, (3, 3, 3), pair))
             for pair in itertools.combinations(range(3), 2)]
    return {
        "logical_entropy_bits": entropy(logical),
        "single_entropies_bits": singles, "pair_entropies_bits": pairs,
        "boundary_I3_bits": sum(singles) - sum(pairs) + entropy(encoded),
        "inferred_pair_area_terms_bits": [s - entropy(logical) for s in pairs],
        "max_pair_recovery_error": max(float(np.linalg.norm(recover_pair(encoded, pair) - logical))
                                       for pair in itertools.combinations(range(3), 2)),
    }


def environment_information(environment):
    metrics = {}
    for size in (1, 2, 3):
        holevos = []
        for keep in itertools.combinations(range(3), size):
            conditional = [pure_reduced(environment[:, i], (3, 3, 3), keep) for i in range(3)]
            holevos.append(entropy(sum(conditional) / 3) - sum(entropy(rho) for rho in conditional) / 3)
        metrics[f"size_{size}_holevo_bits"] = holevos
    return metrics


def scan():
    cases = []
    for fragments in (1, 2, 3, 6):
        for angle in (0, np.pi / 12, np.pi / 6, np.pi / 4, np.pi / 2):
            overlap = float(np.cos(angle)**2)
            retained = overlap**fragments
            logical = (retained * np.ones((3, 3)) + (1 - retained) * np.eye(3)) / 3
            single = record_vectors(angle, 1)
            # A concrete readout: a nonblank outcome identifies the label;
            # a blank outcome is guessed uniformly. No optimality claimed.
            cases.append({
                "fragments": fragments, "angle": angle,
                "single_record_readout_success": 1 - 2 * overlap / 3,
                "single_record_holevo_bits": entropy(single @ single.conj().T / 3),
                "remaining_logical_offdiagonal_factor": retained,
                **boundary_metrics(logical),
            })
    comparison = {kind: environment_information(strong_environment(kind)) for kind in ("public", "private")}
    errors = []
    for i, j in itertools.product(range(3), repeat=2):
        unit = np.zeros((3, 3))
        unit[i, j] = 1
        errors.append(float(np.linalg.norm(boundary_channel(unit, strong_environment("public"))
                                           - boundary_channel(unit, strong_environment("private")))))
    return {
        "status": "fixed-code diagnostic cannot adjudicate co-emergence; record-dependent entropy is not geometry change",
        "cases": cases, "same_channel_environment_comparison": comparison,
        "max_channel_matrix_unit_difference": max(errors),
        "caveat": "code, pointer basis, and record couplings supplied; no propagation or gravitational backreaction",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = scan()
    if args.output:
        args.output.write_text(json.dumps(data, indent=2) + "\n", encoding="ascii")
    for case in data["cases"]:
        if case["fragments"] == 3:
            print(json.dumps(case))
    print(json.dumps({k: v for k, v in data.items() if k != "cases"}, indent=2))
