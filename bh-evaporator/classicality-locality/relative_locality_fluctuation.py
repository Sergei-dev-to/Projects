"""Native flavor-symmetric Hamiltonian with a total-excitation projection.

Unlike a per-oscillator truncation, intermediate levels are padded before
products are formed. Rectangular output includes every quartic escape from
the input excitation subspace, allowing residual checks.
"""

from dataclasses import dataclass
from itertools import permutations
from functools import lru_cache
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from relative_locality_parity import oscillator


@dataclass
class FlavorBasis:
    flavors: int
    cap: int
    modes: tuple
    occupations: np.ndarray
    energy: np.ndarray

    @property
    def dimension(self):
        return len(self.energy)


def flavor_basis(flavors, cap):
    if flavors < 2 or cap < 0 or cap % 2:
        raise ValueError("Need N>=2 and a nonnegative even excitation cap")
    modes = tuple((a, total - a) for total in range(0, cap + 1, 2)
                  for a in range(total + 1))
    weights = np.array([a + b for a, b in modes])
    counts = np.zeros(len(modes), dtype=int)
    states = []

    def visit(start, remaining, used):
        counts[0] = flavors - used
        states.append(counts.copy())
        if used == flavors:
            return
        for index in range(start, len(modes)):
            if weights[index] > remaining:
                break
            counts[index] += 1
            visit(index, remaining - weights[index], used + 1)
            counts[index] -= 1

    visit(1, cap, 0)
    occupations = np.array(states)
    energy = occupations @ weights
    order = np.argsort(energy, kind="stable")
    return FlavorBasis(flavors, cap, modes, occupations[order], energy[order])


@lru_cache(maxsize=8)
def single_flavor_operators(cap):
    # A quartic operator needs two intermediate ladder levels beyond cap.
    cutoff = cap + 3
    q, p = oscillator(cutoff)
    eye = sparse.eye(cutoff, format="csr")
    qs = [sparse.kron(q, eye, format="csr"), sparse.kron(eye, q, format="csr")]
    ps = [sparse.kron(p, eye, format="csr"), sparse.kron(eye, p, format="csr")]
    modes = tuple((a, total - a) for total in range(0, cap + 1, 2)
                  for a in range(total + 1))
    selected = [a * cutoff + b for a, b in modes]
    qops = [qs[0] @ qs[0], qs[1] @ qs[1], qs[0] @ qs[1]]
    pops = [ps[0] @ ps[0], ps[1] @ ps[1], ps[0] @ ps[1]]
    result = []
    for qop, pop in zip(qops, pops):
        result.append(tuple(op[selected, :][:, selected].tocsc()
                            for op in [qop, pop, qop @ pop]))
    return tuple(result)


def second_quantize(operator, basis, columns=None):
    lookup = {tuple(row): i for i, row in enumerate(basis.occupations)}
    rows, cols, values = [], [], []
    operator = operator.tocsc()
    if columns is None:
        columns = np.arange(basis.dimension)
    for column, source_index in enumerate(columns):
        occupation = basis.occupations[source_index]
        for source in np.flatnonzero(occupation):
            for pointer in range(operator.indptr[source], operator.indptr[source + 1]):
                target = operator.indices[pointer]
                value = operator.data[pointer]
                if abs(value) < 1e-14:
                    continue
                if target == source:
                    row = source_index
                    factor = occupation[source]
                else:
                    changed = occupation.copy()
                    changed[source] -= 1
                    changed[target] += 1
                    row = lookup.get(tuple(changed))
                    if row is None:
                        continue
                    factor = np.sqrt(occupation[source] * (occupation[target] + 1))
                rows.append(row)
                cols.append(column)
                values.append(value * factor)
    return sparse.coo_matrix((values, (rows, cols)),
                             shape=(basis.dimension, len(columns))).tocsr()


def native_rectangle(flavors, cap, coupling=1., kinetic=1., quartic=1., trial_only=False,
                     operator_triples=None, extra_onebody=()):
    """Return H: input degree<=cap -> output degree<=cap+4, centered on vacuum."""
    basis = flavor_basis(flavors, cap + 4)
    columns = np.flatnonzero(basis.energy <= cap)
    if trial_only:
        allowed = {basis.modes.index(mode) for mode in [(0, 0), (0, 2), (1, 1), (2, 0)]}
        columns = np.array([index for index in columns if all(
            count == 0 for mode, count in enumerate(basis.occupations[index]) if mode not in allowed)])
    shape = (basis.dimension, len(columns))
    h = sparse.csr_matrix(shape, dtype=complex)
    triples = single_flavor_operators(cap + 4) if operator_triples is None else operator_triples
    for i, (q, p, qp) in enumerate(triples):
        qn = second_quantize(q, basis, columns)
        pn = second_quantize(p, basis, columns)
        qpn = second_quantize(qp, basis, columns)
        intermediate = np.unique(pn.nonzero()[0])
        product_qp = second_quantize(q, basis, intermediate) @ pn[intermediate, :]
        factor = 1 if i < 2 else 2
        h -= coupling * factor / (flavors - 1) * (product_qp - qpn)
        if i < 2:
            intermediate = np.unique(qn.nonzero()[0])
            product_qq = second_quantize(q, basis, intermediate) @ qn[intermediate, :]
            h += kinetic * pn + quartic / flavors * product_qq
    for coefficient, operator in extra_onebody:
        h += coefficient * second_quantize(operator, basis, columns)
    vacuum_energy = float(h[0, 0].real)
    identity = sparse.coo_matrix((np.ones(len(columns)), (columns, np.arange(len(columns)))), shape=shape)
    h = (h - vacuum_energy * identity).tocsr()
    return basis, columns, h, vacuum_energy


def native_odd_mask(basis):
    odd = np.array([b % 2 for _, b in basis.modes])
    return basis.occupations @ odd > 0


def cartesian_embedding(basis, columns, cutoff):
    """Small-N verification only: symmetric flavor occupations -> site order."""
    rows, cols, values = [], [], []
    for column, index in enumerate(columns):
        occupied = [mode for mode, count in zip(basis.modes, basis.occupations[index])
                    for _ in range(count)]
        arrangements = set(permutations(occupied))
        factor = 1 / np.sqrt(len(arrangements))
        for arrangement in arrangements:
            digits = [mode[0] for mode in arrangement] + [mode[1] for mode in arrangement]
            if max(digits) >= cutoff:
                raise ValueError("Cartesian cutoff too small")
            row = 0
            for digit in digits:
                row = row * cutoff + digit
            rows.append(row)
            cols.append(column)
            values.append(factor)
    return sparse.coo_matrix((values, (rows, cols)),
                             shape=(cutoff**(2 * basis.flavors), len(columns))).tocsr()


def squeezed_coefficients(time, diagonal, pair, maximum):
    """Exact vacuum evolution of A b†b+B(b†²+b²)/2, including phase."""
    omega = np.sqrt(diagonal**2 - pair**2)
    denominator = np.cos(omega * time) + 1j * diagonal / omega * np.sin(omega * time)
    z = -1j * pair / omega * np.sin(omega * time) / denominator
    angle = omega * time
    continuous_phase = angle + np.arctan2(
        (diagonal / omega - 1) * np.sin(angle) * np.cos(angle),
        np.cos(angle)**2 + diagonal / omega * np.sin(angle)**2)
    coefficients = np.zeros(maximum + 1, dtype=complex)
    coefficients[0] = np.exp(.5j * (diagonal * time - continuous_phase)) / np.sqrt(abs(denominator))
    for number in range(0, maximum - 1, 2):
        coefficients[number + 2] = coefficients[number] * z * np.sqrt((number + 1) / (number + 2))
    return coefficients


def fluctuation_trial(basis, cap, time, derivative=False):
    """Three independent squeezed modes, projected on native degree<=cap."""
    maximum = cap // 2 + 2
    specs = [(4., 2.), (3., 1.), (4., 2.)]
    coefficients = [squeezed_coefficients(time, a, b, maximum) for a, b in specs]
    derivatives = []
    if derivative:
        numbers = np.arange(maximum + 1)
        for (a, b), vector in zip(specs, coefficients):
            hv = a * numbers * vector
            hv[:-2] += b / 2 * np.sqrt((numbers[:-2] + 1) * (numbers[:-2] + 2)) * vector[2:]
            hv[2:] += b / 2 * np.sqrt(numbers[2:] * (numbers[2:] - 1)) * vector[:-2]
            derivatives.append(-1j * hv)
    mode_indices = [basis.modes.index(mode) for mode in [(0, 2), (1, 1), (2, 0)]]
    allowed = set([0] + mode_indices)
    vector = np.zeros(basis.dimension, dtype=complex)
    for index, occupation in enumerate(basis.occupations):
        if basis.energy[index] > cap or any(occupation[i] for i in range(len(occupation)) if i not in allowed):
            continue
        counts = occupation[mode_indices]
        if derivative:
            vector[index] = sum(derivatives[k][counts[k]] * np.prod([
                coefficients[j][counts[j]] for j in range(3) if j != k]) for k in range(3))
        else:
            vector[index] = np.prod([coefficients[j][counts[j]] for j in range(3)])
    return vector


def predicted_odd_probability(time):
    return 1 - 1 / np.sqrt(1 + np.sin(np.sqrt(8) * time)**2 / 8)


def fluctuation_operator(basis):
    """Quadratic three-mode operator, embedded into the native flavor basis."""
    modes = [basis.modes.index(mode) for mode in [(0, 2), (1, 1), (2, 0)]]
    allowed = {0, *modes}
    selected = np.array([i for i, occupation in enumerate(basis.occupations)
                         if all(occupation[j] == 0 for j in range(len(occupation)) if j not in allowed)])
    lookup = {tuple(row): i for i, row in enumerate(basis.occupations)}
    rows, cols, values = [], [], []
    for column in selected:
        occupation = basis.occupations[column]
        rows.append(column)
        cols.append(column)
        values.append(sum(a * occupation[mode] for mode, a in zip(modes, [4, 3, 4])))
        for mode, pair in zip(modes, [2, 1, 2]):
            for change in [-2, 2]:
                if occupation[mode] + change < 0 or occupation[0] - change < 0:
                    continue
                changed = occupation.copy()
                changed[mode] += change
                changed[0] -= change
                row = lookup.get(tuple(changed))
                if row is None:
                    continue
                n = occupation[mode]
                factor = np.sqrt((n + 1) * (n + 2)) if change == 2 else np.sqrt(n * (n - 1))
                rows.append(row)
                cols.append(column)
                values.append(pair / 2 * factor)
    h = sparse.coo_matrix((values, (rows, cols)), shape=(basis.dimension, basis.dimension)).tocsr()
    return h, selected


def coefficient_envelope(basis, time):
    modes = [basis.modes.index(mode) for mode in [(0, 2), (1, 1), (2, 0)]]
    allowed = {0, *modes}
    maximum = basis.cap // 2
    coefficients = []
    for a, b in [(4., 2.), (3., 1.), (4., 2.)]:
        omega = np.sqrt(a*a - b*b)
        mean_bound = (b / omega * np.sin(min(omega * abs(time), np.pi / 2)))**2
        ratio = np.sqrt(mean_bound / (1 + mean_bound))
        vector = np.zeros(maximum + 1)
        vector[0] = 1
        for n in range(0, maximum - 1, 2):
            vector[n + 2] = vector[n] * ratio * np.sqrt((n + 1) / (n + 2))
        coefficients.append(vector)
    envelope = np.zeros(basis.dimension)
    for index, occupation in enumerate(basis.occupations):
        if any(occupation[j] for j in range(len(occupation)) if j not in allowed):
            continue
        envelope[index] = np.prod([coefficients[j][occupation[mode]] for j, mode in enumerate(modes)])
    return envelope


def uniform_regulator_bound(flavors, cap, time):
    """Duhamel bound valid for every outer excitation cutoff >=cap+4.

    Uses exact finite matrices and analytic amplitude envelopes, evaluated
    in floating point. Not an interval-arithmetic rounding certificate.
    """
    if flavors < (cap + 4) // 2:
        raise ValueError("Need enough flavors for the fluctuation comparison subspace")
    basis, columns, native, _ = native_rectangle(flavors, cap, trial_only=True)
    fluctuation, _ = fluctuation_operator(basis)
    envelope = coefficient_envelope(basis, time)
    defect = native - fluctuation[:, columns]
    defect_bound = np.linalg.norm(abs(defect) @ envelope[columns])
    projection = sparse.diags((basis.energy <= cap).astype(float))
    boundary = fluctuation @ projection - projection @ fluctuation
    tail_bound = np.linalg.norm(abs(boundary) @ envelope)
    trial = fluctuation_trial(basis, cap, time)
    missing_norm2 = max(0., 1 - np.vdot(trial, trial).real)
    state_bound = abs(time) * (defect_bound + tail_bound)
    return {"N": flavors, "cap": cap, "time": time,
            "defect_bound": defect_bound, "boundary_bound": tail_bound,
            "missing_norm2": missing_norm2, "state_bound": state_bound,
            "probability_bound": 2 * state_bound + missing_norm2,
            "prediction": predicted_odd_probability(time)}


def evolution_report(flavors, cap, time):
    basis, columns, rectangle, _ = native_rectangle(flavors, cap)
    h = rectangle[columns, :]
    vacuum = np.zeros(len(columns), dtype=complex)
    vacuum[0] = 1
    evolved = expm_multiply(-1j * time * h, vacuum)
    odd = native_odd_mask(basis)
    probability = float(np.sum(np.abs(evolved[odd[columns]])**2))
    trial = fluctuation_trial(basis, cap, time)
    derivative = fluctuation_trial(basis, cap, time, derivative=True)
    residual = rectangle @ trial[columns] - 1j * derivative
    outside = basis.energy > cap
    return {"N": flavors, "cap": cap, "dimension": len(columns), "time": time,
            "probability": probability, "prediction": predicted_odd_probability(time),
            "trial_norm": np.linalg.norm(trial), "residual_norm": np.linalg.norm(residual),
            "projected_state_error": np.linalg.norm(evolved - trial[columns]),
            "escape_tangent_norm": np.linalg.norm((rectangle @ evolved)[outside])}


if __name__ == "__main__":
    for n in [8, 32, 128]:
        print(evolution_report(n, 8, .2), flush=True)
