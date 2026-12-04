"""Exact compatibility check: public records versus pairwise entropy cuts."""

import itertools

import numpy as np
from scipy.optimize import linprog

from record_geometry_gate import pure_reduced
from record_graph_null import entropy


def broadcast_state(branches, probabilities, geometric_dims):
    """Attach the same orthogonal label locally at every geometric factor."""
    probabilities = np.asarray(probabilities, dtype=float)
    geometric_dims = tuple(geometric_dims)
    if (len(branches) != len(probabilities) or len(branches) < 1
            or not np.all(np.isfinite(probabilities))
            or np.any(probabilities < 0) or not np.isclose(probabilities.sum(), 1)):
        raise ValueError("normalized branch probabilities required")
    if len(geometric_dims) < 3 or any(d < 1 or int(d) != d for d in geometric_dims):
        raise ValueError("at least three positive integer factors required")
    dims = tuple(len(branches)*d for d in geometric_dims)
    state = np.zeros(dims, dtype=complex)
    for label, (probability, branch) in enumerate(zip(probabilities, branches)):
        branch = np.asarray(branch, dtype=complex).reshape(geometric_dims)
        if not np.isclose(np.vdot(branch, branch).real, 1):
            raise ValueError("each branch must be normalized")
        for index in np.ndindex(geometric_dims):
            target = tuple(label*d+i for d, i in zip(geometric_dims, index))
            state[target] = np.sqrt(probability)*branch[index]
    return state.ravel(), dims


def cut_data(state, dims):
    """Evaluate actual entropy and the proposed half-mutual-information cut."""
    sites = len(dims)
    entropies = {}
    for size in range(1, sites):
        for subset in itertools.combinations(range(sites), size):
            entropies[subset] = entropy(pure_reduced(state, dims, subset))
    pair = np.zeros((sites, sites))
    for i, j in itertools.combinations(range(sites), 2):
        pair[i, j] = pair[j, i] = entropies[(i,)]+entropies[(j,)]-entropies[(i, j)]
    defects = {}
    for subset, actual in entropies.items():
        complement = [j for j in range(sites) if j not in subset]
        predicted = sum(pair[i, j] for i in subset for j in complement)/2
        defects[subset] = predicted-actual
    return {"entropy": entropies, "pair_mi": pair, "defect": defects}


def binary_entropy(probability):
    probability = float(probability)
    if not np.isfinite(probability) or not 0 <= probability <= 1:
        raise ValueError("probability must be in [0,1]")
    if probability in (0., 1.):
        return 0.
    return -probability*np.log2(probability)-(1-probability)*np.log2(1-probability)


def binary_mixture_entropy(probability, overlap):
    if not np.isfinite(overlap) or not 0 <= overlap <= 1:
        raise ValueError("overlap must be in [0,1]")
    binary_entropy(probability)
    determinant = probability*(1-probability)*(1-overlap**2)
    return binary_entropy((1-np.sqrt(max(0., 1-4*determinant)))/2)


def noisy_record_data(overlaps, probability=.5):
    """Pure binary broadcast; at least one factor holds an orthogonal label.

    A factor with overlap zero can be the retained source. Other factors
    arise from source-controlled rotations of pure ready registers.
    """
    overlaps = np.asarray(overlaps, dtype=float)
    if (overlaps.ndim != 1 or len(overlaps) < 3
            or not np.all(np.isfinite(overlaps))
            or np.any(overlaps < 0) or np.any(overlaps > 1)
            or not np.any(overlaps == 0)):
        raise ValueError("at least three overlaps in [0,1], one exactly zero")
    h = binary_entropy(probability)
    count = len(overlaps)
    entropies = {}
    for size in range(1, count):
        for subset in itertools.combinations(range(count), size):
            rest = [i for i in range(count) if i not in subset]
            left, right = np.prod(overlaps[list(subset)]), np.prod(overlaps[rest])
            determinant = probability*(1-probability)*(1-left**2)*(1-right**2)
            entropies[subset] = binary_entropy((1-np.sqrt(max(0., 1-4*determinant)))/2)
    pair = np.zeros((count, count))
    for i, j in itertools.combinations(range(count), 2):
        pair[i, j] = pair[j, i] = entropies[(i,)]+entropies[(j,)]-entropies[(i, j)]
    defects = {}
    lower = {}
    loss = h-binary_mixture_entropy(probability, max(overlaps))
    for subset, actual in entropies.items():
        rest = [j for j in range(count) if j not in subset]
        crossing = len(subset)*len(rest)
        defects[subset] = sum(pair[i, j] for i in subset for j in rest)/2-actual
        lower[subset] = (crossing/2-1)*h-crossing*loss
    errors = (1-np.sqrt(np.maximum(0., 1-4*probability*(1-probability)*overlaps**2)))/2
    return {"entropy": entropies, "pair_mi": pair, "defect": defects,
            "defect_lower": lower, "decoder_errors": errors,
            "entropy_loss_bound": loss}


def optimal_pair_cut(entropies, sites):
    """Minimax fit over nonnegative pair weights, not prescribed MI/2 weights.

    No hidden vertices or minimization over bulk cuts: this is the same
    boundary-factor cut family used by the RC construction.
    """
    edges = list(itertools.combinations(range(sites), 2))
    subsets = list(entropies)
    incidence = np.array([[float((i in subset) != (j in subset))
                           for i, j in edges] for subset in subsets])
    target = np.array([entropies[subset] for subset in subsets])
    constraints = np.vstack((np.column_stack((incidence, -np.ones(len(subsets)))),
                             np.column_stack((-incidence, -np.ones(len(subsets))))))
    result = linprog(np.r_[np.zeros(len(edges)), 1.], A_ub=constraints,
                     b_ub=np.r_[target, -target], bounds=(0, None), method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    return {"error": result.x[-1], "weights": dict(zip(edges, result.x[:-1]))}


def decoder_cut_budget(source_entropy, label_probabilities, errors):
    """Fano/data-processing certificate; valid beyond product record states.

    The label must result from a measurement on the stated source, and
    each error must refer to decoding that same label from a disjoint factor.
    """
    probabilities = np.asarray(label_probabilities, dtype=float)
    errors = np.asarray(errors, dtype=float)
    if (probabilities.ndim != 1 or len(probabilities) < 2
            or np.any(probabilities < 0) or not np.all(np.isfinite(probabilities))
            or not np.isclose(probabilities.sum(), 1)
            or errors.ndim != 1 or len(errors) < 1
            or not np.all(np.isfinite(errors)) or np.any(errors < 0) or np.any(errors > 1)
            or not np.isfinite(source_entropy) or source_entropy < 0):
        raise ValueError("valid entropy, probabilities and decoding errors required")
    positive = probabilities[probabilities > 0]
    label_entropy = -np.sum(positive*np.log2(positive))
    fano = np.array([binary_entropy(error)+error*np.log2(len(probabilities)-1)
                     for error in errors])
    info_lower = np.maximum(0., label_entropy-fano)
    excess = sum(info_lower)-2*source_entropy
    return {"pair_info_lower": info_lower, "singleton_defect_lower": excess/2,
            "positive_tripartite_budget_lower": max(0., excess),
            "uniform_entropy_fit_error_lower": max(0., excess)/(3*len(errors)+2)}
