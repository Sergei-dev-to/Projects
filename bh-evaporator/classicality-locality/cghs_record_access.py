"""Conformal radiation distinguishability; fixed-background diagnostic only."""

import argparse
import json
from pathlib import Path

import mpmath as mp


def interval_relative_entropy(mapping, derivative, schwarzian, left, right,
                              central_charge=1):
    """Relative entropy of a conformal vacuum pullback versus vacuum."""
    left, right, c = map(mp.mpf, (left, right, central_charge))
    if not all(mp.isfinite(x) for x in (left, right, c)):
        raise ValueError("finite endpoints and central charge required")
    if right <= left or c <= 0:
        raise ValueError("ordered interval and positive central charge required")
    length = right - left
    image_length = mapping(right) - mapping(left)
    edge_product = derivative(left) * derivative(right)
    if image_length <= 0 or edge_product <= 0:
        raise ValueError("orientation-preserving map required")
    weight = lambda x: (x - left) * (right - x) / length
    energy = -c / 12 * mp.quad(lambda x: weight(x) * schwarzian(x), [left, right])
    entropy = c / 12 * mp.log(image_length**2 / (length**2 * edge_product))
    return {"relative_entropy": energy - entropy,
            "modular_energy_difference": energy, "entropy_difference": entropy}


def ray_coordinate(time, collapse):
    return -mp.log1p(mp.exp(-time) / collapse)


def ray_derivative(time, collapse):
    return 1 / (1 + collapse * mp.exp(time))


def ray_schwarzian(time, collapse):
    return (ray_derivative(time, collapse)**2 - 1) / 2


def collapse_relative_entropy(collapse_a, collapse_b, start, end=None,
                             central_charge=1, precision=60):
    """A relative to B on (start,end), or ALL times after start if end=None.

    Times are dimensionless lambda*u. Precision is needed because the
    modular energy and entropy terms cancel at leading late-time order.
    """
    with mp.workdps(precision):
        a, b, start, c = map(mp.mpf, (collapse_a, collapse_b, start, central_charge))
        if not all(mp.isfinite(x) for x in (a, b, start, c)) or min(a, b, c) <= 0:
            raise ValueError("positive finite collapse parameters and central charge required")
        if end is not None and (not mp.isfinite(end) or end <= start):
            raise ValueError("end must be finite and exceed start")
        ratio = b / a
        mapping = lambda x: -mp.log1p(ratio * mp.expm1(-x))
        derivative = lambda x: ratio * mp.exp(-x) / (1 + ratio * mp.expm1(-x))
        schwarzian = lambda x: (derivative(x)**2 - 1) / 2
        left = ray_coordinate(start, b)
        right = mp.mpf(0) if end is None else ray_coordinate(mp.mpf(end), b)
        result = interval_relative_entropy(mapping, derivative, schwarzian, left, right, c)
        return {key: +value for key, value in result.items()}


def outgoing_coordinate_check(collapse_a, collapse_b, start, end,
                              central_charge=1, precision=60):
    """Independent finite-window modular-energy integral in outgoing time."""
    with mp.workdps(precision):
        a, b, start, end, c = map(mp.mpf, (collapse_a, collapse_b, start, end, central_charge))
        if min(a, b, c) <= 0 or end <= start:
            raise ValueError("positive parameters and ordered interval required")
        qa0, qa1 = ray_coordinate(start, a), ray_coordinate(end, a)
        qb0, qb1 = ray_coordinate(start, b), ray_coordinate(end, b)
        def kernel(t):
            q = ray_coordinate(t, b)
            return (q - qb0) * (qb1 - q) / ((qb1 - qb0) * ray_derivative(t, b))
        energy = -c / 12 * mp.quad(
            lambda t: kernel(t) * (ray_schwarzian(t, a) - ray_schwarzian(t, b)),
            [start, end])
        relative_endpoint_scale = (
            ((qa1 - qa0) / (qb1 - qb0))**2
            * ray_derivative(start, b) * ray_derivative(end, b)
            / (ray_derivative(start, a) * ray_derivative(end, a)))
        entropy = c / 12 * mp.log(relative_endpoint_scale)
        return +(energy - entropy)


def late_tail_coefficient(collapse_a, collapse_b, central_charge=1):
    """Predicted coefficient of exp(-4*start); independently tested."""
    a, b, c = map(mp.mpf, (collapse_a, collapse_b, central_charge))
    if min(a, b, c) <= 0:
        raise ValueError("positive parameters required")
    return c * (a**-2 - b**-2)**2 / 17280


def complete_radiation_relative_entropy(collapse_a, collapse_b,
                                        central_charge=1, precision=60):
    """All outgoing times, obtained as the increasing union of finite tails."""
    with mp.workdps(precision):
        a, b, c = map(mp.mpf, (collapse_a, collapse_b, central_charge))
        if not all(mp.isfinite(x) for x in (a, b, c)) or min(a, b, c) <= 0:
            raise ValueError("positive finite parameters required")
        ratio = b/a
        return +(c/24 * (mp.log(ratio) - mp.polylog(2, 1 - 1/ratio)))


def error_lower_bound(relative_entropy):
    """Equal-prior binary error bound from Pinsker; natural-log entropy."""
    d = mp.mpf(relative_entropy)
    if d < 0:
        raise ValueError("relative entropy must be nonnegative")
    return max(mp.mpf(0), (1 - mp.sqrt(d / 2)) / 2)


def benchmarks():
    rows = []
    for start in (0, 1, 2, 4, 8):
        forward = collapse_relative_entropy(1, 2, start)["relative_entropy"]
        reverse = collapse_relative_entropy(2, 1, start)["relative_entropy"]
        rows.append({"start": start, "forward_relative_entropy": float(forward),
                     "reverse_relative_entropy": float(reverse),
                     "binary_error_lower_bound": float(error_lower_bound(min(forward, reverse))),
                     "scaled_forward": float(forward * mp.exp(4 * start))})
    all_forward = complete_radiation_relative_entropy(1, 2)
    all_reverse = complete_radiation_relative_entropy(2, 1)
    return {"scope": "No-backreaction local conformal vacuum-pullback states; not horizon mass tracking",
            "collapse_parameters": [1, 2], "central_charge": 1,
            "complete_radiation_forward": float(all_forward),
            "complete_radiation_reverse": float(all_reverse),
            "complete_radiation_error_lower_bound": float(error_lower_bound(min(all_forward, all_reverse))),
            "late_tail_coefficient": float(late_tail_coefficient(1, 2)), "rows": rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = json.dumps(benchmarks(), indent=2)
    if args.output:
        args.output.write_text(result + "\n", encoding="ascii")
    print(result)
