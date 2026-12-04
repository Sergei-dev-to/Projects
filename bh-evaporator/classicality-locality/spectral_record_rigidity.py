"""Fixed-state spectral controls for subsystem selection, not emergent gravity.

Conditional states have flat energy weights. Bases identify the two spectral
sectors with the same environment; their columns are energy eigenvectors.
"""

import json
from pathlib import Path

import numpy as np


def hadamard_basis(n):
    if n < 1:
        raise ValueError("At least one environment qubit is required")
    h = np.array([[1., 1.], [1., -1.]]) / np.sqrt(2)
    result = np.ones((1, 1))
    for _ in range(n):
        result = np.kron(result, h)
    return result.astype(complex)


def graph_basis(n):
    """Path graph only constructs an eigenbasis; no spatial Hamiltonian implied."""
    basis = hadamard_basis(n)
    for row in range(2**n):
        parity = sum(((row >> j) & 1) * ((row >> (j+1)) & 1)
                     for j in range(n-1))
        basis[row] *= (-1)**parity
    return basis


def ready_preserving_basis(n, seed):
    rng = np.random.default_rng(seed)
    m = 2**n
    z = rng.normal(size=(m-1, m-1)) + 1j*rng.normal(size=(m-1, m-1))
    q, _ = np.linalg.qr(z)
    u = np.eye(m, dtype=complex)
    u[1:, 1:] = q
    return u @ hadamard_basis(n)


def reduced_cross(left, right, n, fragment):
    if not 0 <= fragment < n:
        raise ValueError("Fragment is outside environment")
    a = np.moveaxis(np.asarray(left).reshape([2]*n), fragment, 0).reshape(2, -1)
    b = np.moveaxis(np.asarray(right).reshape([2]*n), fragment, 0).reshape(2, -1)
    return a @ b.conj().T


def eigen_purity_sum(basis, fragment):
    m = len(basis)
    n = int(np.log2(m))
    if 2**n != m or basis.shape != (m, m):
        raise ValueError("Expected square qubit eigenbasis")
    return float(sum(np.linalg.norm(reduced_cross(v, v, n, fragment))**2
                     for v in basis.T))


def nrc_mean_d2(bases, fragment):
    """Exact only with distinct global nonzero gaps and flat energy weights."""
    m = len(bases[0])
    purity_sum = sum(eigen_purity_sum(v, fragment) for v in bases)
    return float(2/m - purity_sum/(2*m*m))


def states_at(energies, bases, t):
    return [v @ np.exp(-1j*np.asarray(e)*t)/np.sqrt(len(v))
            for e, v in zip(energies, bases)]


def record_d2(energies, bases, t, fragment):
    states = states_at(energies, bases, t)
    n = int(np.log2(len(states[0])))
    delta = (reduced_cross(states[0], states[0], n, fragment)
             - reduced_cross(states[1], states[1], n, fragment))
    distance = np.abs(np.linalg.eigvalsh(delta)).sum()/2
    return float(distance**2)


def gap_coefficients(energies, bases, fragment):
    """delta(t) = sum C[g] exp(-i gaps[g] t), with zero diagonal term."""
    m = len(bases[0])
    n = int(np.log2(m))
    gaps, coeffs = [], []
    for sign, e, v in zip((1, -1), energies, bases):
        for k in range(m):
            for l in range(m):
                if k != l:
                    gaps.append(e[k]-e[l])
                    coeffs.append(sign*reduced_cross(v[:, k], v[:, l], n, fragment)/m)
    return np.asarray(gaps), np.asarray(coeffs).reshape(-1, 4)


def gap_gram(gaps, duration):
    if duration <= 0:
        raise ValueError("A positive duration is required")
    gaps = np.asarray(gaps)
    x = (gaps[:, None]-gaps[None, :])*duration/2
    return np.exp(1j*x)*np.sinc(x/np.pi)


def finite_mean_d2(energies, bases, duration, fragment):
    gaps, c = gap_coefficients(energies, bases, fragment)
    return float(np.trace(c.conj().T @ gap_gram(gaps, duration) @ c).real/2)


def global_gaps(energies):
    e = np.asarray(energies).ravel()
    return (e[:, None]-e[None, :])[~np.eye(len(e), dtype=bool)]


def minimum_gap_spacing(energies):
    return float(np.diff(np.sort(global_gaps(energies))).min())


def finite_uniform_bound(energies, duration):
    """Row-sum bound uniform over spectral partitions and qubit factors.

    Valid for degenerate gaps too, provided energies in each sector are
    distinct. Raw value is retained so a vacuous estimate is visible.
    """
    m = np.asarray(energies).size//2
    k = gap_gram(global_gaps(energies), duration)
    row_bound = float(np.abs(k).sum(axis=1).max())
    purity_min = 1/min(2, m//2)
    raw = row_bound*(2-purity_min)/m
    return {"gap_gram_row_bound": row_bound, "raw_mean_d2_bound": raw,
            "mean_d2_bound": min(1., raw)}


def product_spectra(fields):
    fields = np.asarray(fields)
    n = len(fields)
    return np.array([sum(g*(1-2*((k >> (n-1-j)) & 1))
                         for j, g in enumerate(fields)) for k in range(2**n)])


def realign(operator, fragment_dimension=2):
    m = len(operator)
    rest = m//fragment_dimension
    return operator.reshape(fragment_dimension, rest, fragment_dimension, rest).transpose(
        0, 2, 1, 3).reshape(fragment_dimension**2, rest**2)


def bipartite_otoc(unitary):
    """Haar-averaged bipartite commutator OTOC = operator linear entropy."""
    a = realign(unitary)
    return float(1-np.linalg.norm(a@a.conj().T)**2/len(unitary)**2)


def nrc_otoc_mean(basis):
    """Independent projector expansion of time-averaged operator purity."""
    m = len(basis)
    projectors = [realign(np.outer(v, v.conj())) for v in basis.T]
    left = sum(a@a.conj().T for a in projectors)
    right = sum(a.conj().T@a for a in projectors)
    diagonal = sum(np.linalg.norm(a@a.conj().T)**2 for a in projectors)
    purity = (np.linalg.norm(left)**2+np.linalg.norm(right)**2-diagonal)/m**2
    return float(1-purity)


def shannon(probabilities):
    p = np.asarray(probabilities, dtype=float)
    if np.any(p < -1e-13) or not np.isclose(p.sum(), 1.):
        raise ValueError("Expected normalized probabilities")
    p = p[p > 0]
    return float(-np.sum(p*np.log2(p)))


def entropy(density):
    return shannon(np.linalg.eigvalsh(density))


def reduced_density(density, fragment):
    m = len(density)
    n = int(np.log2(m))
    if 2**n != m or not 0 <= fragment < n:
        raise ValueError("Expected a qubit environment and valid fragment")
    rest = [j for j in range(n) if j != fragment]
    axes = [fragment] + rest + [n+fragment] + [n+j for j in rest]
    a = density.reshape([2]*(2*n)).transpose(axes).reshape(2, m//2, 2, m//2)
    return np.trace(a, axis1=1, axis2=3)


def conditional_record_budget(conditional_states, priors):
    """Entropy accounting for a static classical-quantum ensemble, in bits."""
    q = np.asarray(priors)
    m = len(conditional_states[0])
    n = int(np.log2(m))
    budget = float(np.log2(m)-sum(p*entropy(rho) for p, rho in zip(q, conditional_states)))
    chis, errors = [], []
    for j in range(n):
        states = [reduced_density(rho, j) for rho in conditional_states]
        average = sum(p*rho for p, rho in zip(q, states))
        chis.append(float(entropy(average)-sum(p*entropy(rho) for p, rho in zip(q, states))))
        errors.append(float((1-np.abs(np.linalg.eigvalsh(q[0]*states[0]-q[1]*states[1])).sum())/2))
    return {"conditional_entropy_deficit_bits": budget, "holevo_each_fragment_bits": chis,
            "helstrom_error_each_fragment": errors,
            "unused_budget_bits": float(budget-sum(chis))}


def spectral_budget(probabilities, sectors):
    p = np.asarray(probabilities)
    m = len(p)//2
    if sorted(sum([list(s) for s in sectors], [])) != list(range(2*m)):
        raise ValueError("Sectors must partition all energies")
    if len(sectors) != 2 or any(len(s) != m for s in sectors):
        raise ValueError("Expected two equal-rank sectors")
    q = np.array([p[s].sum() for s in sectors])
    if np.any(q <= 0):
        raise ValueError("Both pointer outcomes must have positive weight")
    global_deficit = np.log2(2*m)-shannon(p)
    return {"global_spectral_entropy_deficit_bits": float(global_deficit),
            "conditional_entropy_deficit_bits": float(global_deficit-1+shannon(q)),
            "pointer_probabilities": q.tolist()}


def run():
    scaling = []
    for n in (2, 3, 4, 6):
        for label, v in (("product", hadamard_basis(n)), ("graph", graph_basis(n))):
            scaling.append({"environment_qubits": n, "basis": label,
                            "nrc_mean_d2_each_fragment": [nrc_mean_d2([v, v], j)
                                                          for j in range(n)],
                            "uniform_bound": 3/(2*2**n)})
    n = 2
    m = 2**n
    energies = (2.**np.arange(2*m)).reshape(2, m)
    bases = [ready_preserving_basis(n, 41), ready_preserving_basis(n, 71)]
    grid = 2*np.pi*np.arange(512)/512
    periodic = {"analytic_nrc_mean_d2": nrc_mean_d2(bases, 0),
                "direct_period_mean_d2": float(np.mean([record_d2(energies, bases, t, 0)
                                                         for t in grid])),
                "gap_gram_period_mean_d2": finite_mean_d2(energies, bases, 2*np.pi, 0),
                "source_coherence_squared_period_mean": float(np.mean([
                    abs(np.vdot(*states_at(energies, bases, t)))**2 for t in grid]))}
    # Fixed product eigenvectors; tiny generic spectral perturbation breaks
    # repeated gaps but cannot change dynamics appreciably before t ~ 1/epsilon.
    e0 = np.array([product_spectra([.17, .43]), .083+product_spectra([1.17, 1.43])])
    rng = np.random.default_rng(38)
    perturbation = rng.uniform(-1, 1, e0.shape)
    perturbation /= np.max(np.abs(perturbation))
    product = hadamard_basis(n)
    controls = []
    for epsilon in (0., 1e-5, .01, .1):
        e = e0 + epsilon*perturbation
        controls.append({"epsilon_operator_norm": epsilon,
                         "minimum_ordered_gap_spacing": minimum_gap_spacing(e),
                         "mean_d2_T_100": finite_mean_d2(e, [product, product], 100., 0),
                         "nrc_infinite_mean_d2_if_nonresonant": .25 if epsilon else None,
                         "uniform_T_100_bound": finite_uniform_bound(e, 100.)})
    criterion_comparison = [{"basis": label, "nrc_record_mean_d2": nrc_mean_d2([v, v], 0),
                             "nrc_conditional_environment_otoc_mean": nrc_otoc_mean(v)}
                            for label, v in (("product", hadamard_basis(2)),
                                             ("graph", graph_basis(2)))]
    rng = np.random.default_rng(196)
    entropy_examples = []
    for dimension in (16, 256, 4096):
        p = rng.exponential(size=dimension)
        p /= p.sum()
        delta = float(np.log2(dimension)-shannon(p))
        entropy_examples.append({"total_dimension": dimension,
                                 "one_fixed_dirichlet_sample_deficit_bits": delta,
                                 "ensemble_expected_deficit_bits": float(
                                     np.log2(dimension)-(np.sum(1/np.arange(1, dimension+1))-1)/np.log(2)),
                                 "equilibrium_record_count_bound_if_balanced_error_01":
                                     delta/(1-shannon([.01, .99]))})
    return {"status": "known-equilibration-method diagnostic; priority unestablished",
            "nrc_flat_state_assumptions": ["fixed flat energy probabilities", "stationary equal-rank pointer",
                            "fixed factorization over time", "qubit fragments"],
            "nrc_scaling": scaling, "independent_period_check": periodic,
            "near_resonant_controls": controls, "criterion_comparison": criterion_comparison,
            "nonflat_spectral_budget_examples": entropy_examples}


if __name__ == "__main__":
    result = run()
    Path(__file__).with_name("spectral_record_rigidity_results.json").write_text(
        json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
