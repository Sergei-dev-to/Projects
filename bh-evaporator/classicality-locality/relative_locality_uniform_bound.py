"""Conservative size-uniform Hartree bounds at a fixed oscillator cutoff.

The preparation here is a bounded-depth unitary circuit, not the exponential
filter used by HartreeModel.prepare. Circuit edges must have length one in the
chosen reference graph. Bounds are L-free, not cutoff-free or finite-N bounds.
Log reporting protects final exponentiation, not every extreme intermediate
floating-point operation; infinite bounds remain possible.
"""
from dataclasses import dataclass
import argparse
import json
import math
from numbers import Integral, Real
from pathlib import Path

import numpy as np
from scipy.sparse.linalg import expm_multiply

from relative_locality_parity import oscillator
from relative_locality_rigidity import HartreeModel


def _real(name, value, nonnegative=False):
    if not isinstance(value, Real) or isinstance(value, (bool, np.bool_)):
        raise ValueError(f"{name} must be a finite real number")
    value = float(value)
    if not math.isfinite(value) or (nonnegative and value < 0):
        raise ValueError(f"{name} must be finite" + (" and nonnegative" if nonnegative else ""))
    return value


def _index(name, value, upper=None):
    if not isinstance(value, Integral) or isinstance(value, (bool, np.bool_)):
        raise ValueError(f"{name} must be an integer")
    value = int(value)
    if value < 0 or (upper is not None and value >= upper):
        raise ValueError(f"{name} is out of range")
    return value


def _exp(log_value):
    if log_value > math.log(np.finfo(float).max):
        return math.inf
    return math.exp(log_value)


def _layers(layers, sites=None):
    if sites is not None:
        sites = _index("sites", sites)
        if sites == 0:
            raise ValueError("sites must be positive")
    result = []
    for layer in layers:
        edges, occupied = [], set()
        for edge in layer:
            if len(edge) != 3:
                raise ValueError("Each edge needs two indices and a real angle")
            first = _index("first endpoint", edge[0], sites)
            second = _index("second endpoint", edge[1], sites)
            if first == second or first in occupied or second in occupied:
                raise ValueError("Each layer must be a matching of distinct endpoints")
            occupied.update((first, second))
            edges.append((first, second, _real("gate angle", edge[2])))
        result.append(tuple(edges))
    return tuple(result)


def circuit_alpha(layers, qnorm, pnorm, mu, sites=None):
    """Weighted preparation budget; disjoint gates cost their maximum, not sum."""
    qnorm = _real("qnorm", qnorm, True)
    pnorm = _real("pnorm", pnorm, True)
    mu = _real("mu", mu, True)
    layers = _layers(layers, sites)
    budget = sum(max((abs(edge[2]) for edge in layer), default=0.) for layer in layers)
    if budget == 0 or qnorm == 0 or pnorm == 0:
        return 0.
    value = _exp(math.log(budget) + math.log(qnorm) + math.log(pnorm) + mu)
    if not math.isfinite(value):
        raise ValueError("Preparation budget exceeds floating-point range")
    return value


def volume_bound(max_degree, eta):
    """Uniform exponential shell sum for graphs of maximum degree max_degree."""
    degree = _index("max_degree", max_degree)
    eta = _real("eta", eta)
    if eta <= 0:
        raise ValueError("eta must be positive")
    if degree == 0:
        return 1.
    decay = math.exp(-eta)
    if degree == 1:
        return 1. + decay
    log_ratio = math.log(degree - 1) - eta
    if log_ratio >= 0:
        raise ValueError("Exponential decay must exceed the graph growth rate")
    return 1. + degree * decay / (-math.expm1(log_ratio))


@dataclass(frozen=True)
class UniformBound:
    """Finite-window constants; a finite bound can still be physically vacuous.

    qnorm and pnorm are bounded single-site operator norms. The comparison
    domain is y0 exp(16 K time) < 1. mu and max_degree refer to the initial
    graph, whose edges must include all preparation gates. The source is
    exp(i theta A_source), with ||A_source|| <= source_norm.
    """

    alpha: float
    time: float
    mu: float
    beta: float
    max_degree: int
    qnorm: float
    pnorm: float
    coupling: float = 1.
    quartic: float = 1.
    source_norm: float = 1.

    def __post_init__(self):
        for name in ("alpha", "time", "qnorm", "pnorm", "source_norm"):
            object.__setattr__(self, name, _real(name, getattr(self, name), True))
        for name in ("mu", "beta", "coupling", "quartic"):
            object.__setattr__(self, name, _real(name, getattr(self, name)))
        object.__setattr__(self, "max_degree", _index("max_degree", self.max_degree))
        if self.mu <= 0 or self.beta <= 0 or self.beta >= self.mu / 4:
            raise ValueError("Need 0 < beta < mu / 4")
        if not math.isfinite(self.K):
            raise ValueError("K exceeds floating-point range")
        self.V
        self.log_A

    @property
    def K(self):
        if self.coupling == 0 or self.qnorm == 0 or self.pnorm == 0:
            return 0.
        return _exp(math.log(16.) + math.log(abs(self.coupling))
                    + 2 * math.log(self.qnorm) + 2 * math.log(self.pnorm))

    @property
    def y0(self):
        return -math.expm1(-16 * self.alpha)

    @property
    def log_y0(self):
        if self.alpha == 0:
            return -math.inf
        x = 16 * self.alpha
        return math.log(-math.expm1(-x)) if x < math.log(2.) else math.log1p(-math.exp(-x))

    @property
    def log_yT(self):
        if self.alpha == 0:
            return -math.inf
        return self.log_y0 + 16 * self.K * self.time

    @property
    def yT(self):
        return math.exp(self.log_yT)

    @property
    def log_A(self):
        if self.time == 0 or self.K == 0:
            return 8 * self.alpha
        if self.log_yT >= 0:
            raise ValueError("Time lies outside the comparison domain yT < 1")
        return -.5 * math.log(-math.expm1(self.log_yT))

    @property
    def A(self):
        return _exp(self.log_A)

    @property
    def jT(self):
        if self.K == 0 or self.alpha == 0:
            return 0.
        return _exp(math.log(self.K) + self.log_yT + 2 * self.log_A)

    @property
    def integrated_j(self):
        return (self.log_A - 8 * self.alpha) / 8

    @property
    def kappa(self):
        return self.mu / 4

    @property
    def eta(self):
        return self.kappa - self.beta

    @property
    def V(self):
        return volume_bound(self.max_degree, self.eta)

    @property
    def log_Cmix(self):
        return float(np.logaddexp(math.log(8.) + self.log_A,
                                  math.log(16.) + 2 * self.log_A))

    @property
    def Cmix(self):
        return _exp(self.log_Cmix)

    @property
    def log_C0(self):
        if self.source_norm == 0:
            return -math.inf
        return math.log(8.) + self.log_A + math.log(self.source_norm)

    @property
    def C0(self):
        return _exp(self.log_C0)

    @property
    def log_B(self):
        strength = abs(self.coupling) + abs(self.quartic)
        norm = max(self.qnorm, self.pnorm)
        if strength == 0 or norm == 0:
            return -math.inf
        return (math.log(8.) + math.log(strength) + self.log_Cmix
                + 4 * math.log(norm) + 2 * math.log(self.V))

    @property
    def B(self):
        return _exp(self.log_B)

    def log_response_bound(self, theta, distance):
        """Log of |theta| C0 exp(B T - beta distance), not a nonvacuity claim."""
        theta = _real("theta", theta)
        distance = _real("distance", distance, True)
        if theta == 0 or self.source_norm == 0:
            return -math.inf
        growth = self.B * self.time if self.time else 0.
        return math.log(abs(theta)) + self.log_C0 + growth - self.beta * distance

    def response_bound(self, theta, distance):
        return _exp(self.log_response_bound(theta, distance))

    def trace_distance_bound(self, theta, distance):
        """Half trace norm for a single-site receiver; capped by its trivial bound."""
        log_bound = self.log_response_bound(theta, distance) - math.log(2.)
        return 1. if log_bound >= 0 else _exp(log_bound)

    def report(self, theta, distance):
        return {"scope": "Fixed-cutoff, finite-window Hartree bound; not finite N",
                "K": self.K, "y0": self.y0, "yT": self.yT, "log_A": self.log_A,
                "jT": self.jT, "eta": self.eta, "V": self.V,
                "log_Cmix": self.log_Cmix, "log_C0": self.log_C0,
                "log_B": self.log_B, "log_response_bound": self.log_response_bound(theta, distance),
                "trace_distance_bound": self.trace_distance_bound(theta, distance)}


def bound_from_model(model, layers, time, mu, beta, max_degree, source_norm=None):
    """Build constants for the native model; nonlocal density feedback is excluded."""
    if type(model) is not HartreeModel:
        raise ValueError("These constants apply only to the native HartreeModel, not modified subclasses")
    if model.density != 0:
        raise ValueError("The bound excludes the nonlocal density interaction")
    layers = _layers(layers, model.sites)
    degree = _index("max_degree", max_degree)
    neighbors = [set() for _ in range(model.sites)]
    for layer in layers:
        for first, second, _ in layer:
            neighbors[first].add(second)
            neighbors[second].add(first)
    if max(map(len, neighbors)) > degree:
        raise ValueError("max_degree is smaller than the preparation graph degree")
    q, p = oscillator(model.cutoff)
    qnorm = float(np.max(np.abs(np.linalg.eigvalsh(q.toarray()))))
    pnorm = float(np.max(np.abs(np.linalg.eigvalsh(p.toarray()))))
    return UniformBound(circuit_alpha(layers, qnorm, pnorm, mu, model.sites),
                        time, mu, beta, degree, qnorm, pnorm, model.coupling,
                        model.quartic, qnorm**2 / 2 if source_norm is None else source_norm)


def prepare_unitary_circuit(model, layers, theta=0., source=0):
    """Prepare matching layers of exp[-i eps (q_i p_j+p_i q_j)/2] on vacuum.

    This unitary preparation replaces neither HartreeModel.prepare nor its
    filtered-state claims. An optional even local chirp is applied last.
    """
    layers = _layers(layers, model.sites)
    theta = _real("theta", theta)
    source = _index("source", source, model.sites)
    state = np.zeros(model.dimension, dtype=complex)
    state[0] = 1.
    for layer in layers:
        for first, second, epsilon in layer:
            generator = (model.qs[first] @ model.ps[second]
                         + model.ps[first] @ model.qs[second]) * .5
            state = expm_multiply(-1j * epsilon * generator, state)
    if theta:
        state = expm_multiply(.5j * theta * model.qq[model.diagonal[source]], state)
    return state


def example_report():
    """Reproducible conservative example, evaluated in ordinary floating point."""
    qnorm = pnorm = math.sqrt(1.5)
    epsilon, depth, mu = 1e-8, 2, 12.
    alpha = depth * epsilon * qnorm * pnorm * math.exp(mu)
    bound = UniformBound(alpha, .001, mu, 1.5, 2, qnorm, pnorm,
                         coupling=1., quartic=1., source_norm=.75)
    theta = .3
    constants = bound.report(theta, 0)
    constants.pop("log_response_bound")
    constants.pop("trace_distance_bound")
    constants.update({"A": bound.A, "kappa": bound.kappa,
                      "Cmix": bound.Cmix, "C0": bound.C0, "B": bound.B})
    q10, p10 = oscillator(10)
    old_qnorm = float(np.max(np.abs(np.linalg.eigvalsh(q10.toarray()))))
    old_pnorm = float(np.max(np.abs(np.linalg.eigvalsh(p10.toarray()))))
    old_alpha_lower = 2 * .08 * old_qnorm * old_pnorm
    old_K = 16 * old_qnorm**2 * old_pnorm**2
    old_log_y0_lower = math.log1p(-math.exp(-16 * old_alpha_lower))
    old_log_yT_lower = old_log_y0_lower + 16 * old_K * .3
    return {
        "evaluation": "Floating-point evaluation of analytic inequalities; not an interval certificate",
        "parameters": {"cutoff": 3, "qnorm": qnorm, "pnorm": pnorm,
                       "coupling": 1., "quartic": 1., "source_norm": .75,
                       "preparation": "Two nearest-neighbor matching layers on a path",
                       "max_gate_angle_per_layer": epsilon, "depth": depth,
                       "alpha": alpha, "mu": mu, "beta": bound.beta,
                       "max_degree": 2, "time": bound.time, "theta": theta},
        "constants": constants,
        "responses": [{"distance": distance,
                       "log_response_bound": bound.log_response_bound(theta, distance),
                       "response_bound": bound.response_bound(theta, distance),
                       "trace_distance_bound": bound.trace_distance_bound(theta, distance)}
                      for distance in (1, 4, 8)],
        "earlier_parameter_comparison": {
            "cutoff": 10, "gate_angle": .08, "depth": 2, "time": .3,
            "qnorm": old_qnorm, "pnorm": old_pnorm,
            "alpha_lower_bound_over_mu_positive": old_alpha_lower,
            "log_yT_lower_bound_over_mu_positive": old_log_yT_lower,
            "comparison_domain_available": old_log_yT_lower < 0,
            "scope": ("The original filtered preparation is not covered. Even a depth-two "
                      "unitary preparation with these gate angles fails yT < 1 for every mu > 0. "
                      "No response bound is reported for it.")},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    serialized = json.dumps(example_report(), indent=2, allow_nan=False) + "\n"
    print(serialized, end="")
    if args.output:
        args.output.write_text(serialized, encoding="utf-8")
