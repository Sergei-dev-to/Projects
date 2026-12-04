"""Finite horizon-field readouts, not a bulk detector or emergent-geometry model.

See HORIZON_RECORDS.md for normalization, access restrictions, and limitations.
"""
import argparse
import json
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.special import erfc


def radial_field(radius, distance, charge=1.0):
    if distance <= 0:
        raise ValueError("distance must be positive")
    radius = np.asarray(radius)
    return 2 * charge * distance**2 / (np.pi * (distance**2 + radius**2)**2)


def memory_profile(radius, distance, displacement, charge=1.0):
    """Regular radial solution of div(h) = -(E_U(D+d) - E_U(D))."""
    if min(distance, distance + displacement) <= 0:
        raise ValueError("both charge positions must have positive distance")
    radius = np.asarray(radius)
    return (charge * radius * displacement * (2 * distance + displacement)
            / (np.pi * (distance**2 + radius**2)
               * ((distance + displacement)**2 + radius**2)))


def radial_fraction(radius_over_distance):
    """Small-displacement fraction of integral |h|^2 inside a disk."""
    u = np.asarray(radius_over_distance)
    if np.any(u < 0):
        raise ValueError("radius must be nonnegative")
    z = u**2 / (1 + u**2)
    return z**2 * (3 - 2 * z)


def sector_fraction(inner, outer, angle):
    if not 0 <= inner < outer or not 0 <= angle <= 2 * np.pi:
        raise ValueError("invalid annular sector")
    return float((radial_fraction(outer) - radial_fraction(inner))
                 * angle / (2 * np.pi))


def helstrom_error(norm_squared):
    """Equal priors, pure coherent states, all temporal modes in one patch."""
    n = np.asarray(norm_squared)
    if np.any(n < 0):
        raise ValueError("squared norm must be nonnegative")
    overlap_squared = np.exp(-n)
    return overlap_squared / (2 * (1 + np.sqrt(-np.expm1(-n))))


def gaussian_error(mahalanobis_squared):
    d2 = np.asarray(mahalanobis_squared)
    if np.any(d2 < 0):
        raise ValueError("squared distance must be nonnegative")
    return 0.5 * erfc(np.sqrt(d2 / 8))


def ramp_rate(v, start, width):
    if width <= 0:
        raise ValueError("width must be positive")
    u = (np.asarray(v) - start) / width
    return np.where((u > 0) & (u < 1),
                    np.pi / (2 * width) * np.sin(np.pi * u), 0.0)


def ramp_transform(omega, start, width):
    """Integral exp(i*omega*V) ramp_rate(V) dV; removable poles via sinc."""
    if width <= 0:
        raise ValueError("width must be positive")
    omega = np.asarray(omega)
    plus = omega * width + np.pi
    minus = omega * width - np.pi
    return (np.pi / (4j) * np.exp(1j * omega * start)
            * (np.exp(0.5j * plus) * np.sinc(plus / (2 * np.pi))
               - np.exp(0.5j * minus) * np.sinc(minus / (2 * np.pi))))


@dataclass(frozen=True)
class Pulse:
    on_start: float = 1.0
    on_width: float = 1.0
    off_start: float = 6.0
    off_width: float = 1.0

    def __post_init__(self):
        if self.on_start <= 0 or min(self.on_width, self.off_width) <= 0:
            raise ValueError("positive affine support and widths required")
        if self.off_start <= self.on_start + self.on_width:
            raise ValueError("ramps must be separated by a nonzero plateau")

    @property
    def span(self):
        return self.off_start + self.off_width - self.on_start


def temporal_readout(pulse, cutoff=256.0, oversampling=32):
    """Covariance of two compact ramp filters and full radiation norm.

    cutoff/min(widths) is a numerical UV cutoff, NOT a physical bandpass.
    The readout is one optimized quadrature in this two-filter span.
    """
    if cutoff <= 2 * np.pi or oversampling < 8:
        raise ValueError("insufficient spectral integration resolution")
    maximum = cutoff / min(pulse.on_width, pulse.off_width)
    count = 2 * int(np.ceil(maximum * pulse.span * oversampling / (4 * np.pi))) + 1
    omega = np.linspace(0, maximum, count)
    transforms = np.array([
        ramp_transform(omega, pulse.on_start, pulse.on_width),
        ramp_transform(omega, pulse.off_start, pulse.off_width),
    ])
    covariance = np.empty((2, 2))
    for i in range(2):
        for j in range(2):
            covariance[i, j] = simpson(
                omega * (transforms[i].conj() * transforms[j]).real / np.pi,
                x=omega)
    # f' = u_on - u_off. Its zero-frequency component vanishes exactly.
    norm_integrand = np.zeros_like(omega)
    norm_integrand[1:] = (np.abs(transforms[0, 1:] - transforms[1, 1:])**2
                          / (np.pi * omega[1:]))
    norm = float(simpson(norm_integrand, x=omega))
    mean = np.array([-np.pi**2 / (4 * pulse.on_width),
                     np.pi**2 / (4 * pulse.off_width)])
    coefficients = np.linalg.solve(covariance, mean)
    information = float(mean @ coefficients)
    return {
        "norm_per_spatial_norm": norm,
        "mahalanobis_squared_per_spatial_norm": information,
        "homodyne_efficiency": information / (4 * norm),
        "covariance_per_spatial_norm": covariance.tolist(),
        "mean_difference_per_spatial_norm": mean.tolist(),
        "filter_coefficients": coefficients.tolist(),
        "spectral_points": count,
        "numerical_frequency_cutoff": maximum,
        "affine_readout_interval": [pulse.on_start, pulse.off_start + pulse.off_width],
    }


def patch_readout(total_norm, fractions, efficiency, error=0.05):
    fractions = np.asarray(fractions, dtype=float)
    if (total_norm < 0 or np.any(fractions < 0) or fractions.sum() > 1 + 1e-12
            or not 0 <= efficiency <= 1 or not 0 < error < 0.5):
        raise ValueError("invalid record parameters")
    norms = total_norm * fractions
    ideal = helstrom_error(norms)
    actual = gaussian_error(4 * efficiency * norms)
    return {
        "total_norm": total_norm,
        "visibility_without_field_recovery": float(np.exp(-total_norm / 2)),
        "collected_fraction": float(fractions.sum()),
        "patch_norms": norms.tolist(),
        "ideal_patch_errors": ideal.tolist(),
        "finite_filter_errors": actual.tolist(),
        "ideal_readable_patch_count": int(np.count_nonzero(ideal <= error)),
        "finite_filter_readable_patch_count": int(np.count_nonzero(actual <= error)),
        "pooled_filter_error": float(gaussian_error(4 * efficiency * norms.sum())),
    }


def run_scan():
    annulus = sector_fraction(0.5, 2.0, 2 * np.pi)
    temporal = []
    patch_cases = []
    for scale in (1.0, 4.0, 16.0, 64.0):
        pulse = Pulse(off_start=2 + 4 * scale, off_width=scale)
        coarse = temporal_readout(pulse)
        fine = temporal_readout(pulse, cutoff=512, oversampling=64)
        fine["affine_scale"] = scale
        fine["refinement_relative_changes"] = {
            key: abs(fine[key] - coarse[key]) / abs(fine[key])
            for key in ("norm_per_spatial_norm", "mahalanobis_squared_per_spatial_norm")
        }
        # Fixed spatial strength: increasing the affine interval is not
        # compensated by decreasing the radiation amplitude in this table.
        fine["fixed_spatial_strength_16"] = patch_readout(
            16 * fine["norm_per_spatial_norm"], [annulus / 8] * 8,
            fine["homodyne_efficiency"])
        temporal.append(fine)
        for n in (1.0, 4.0, 16.0, 64.0):
            for patches in (1, 2, 4, 8, 16):
                row = patch_readout(n, [annulus / patches] * patches,
                                    fine["homodyne_efficiency"])
                row.update(affine_scale=scale, patch_count=patches)
                patch_cases.append(row)
    efficiency = temporal[0]["homodyne_efficiency"]
    equal_visibility = {
        "distributed": patch_readout(64, [annulus / 8] * 8, efficiency),
        "concentrated_control": patch_readout(64, [annulus] + [0] * 7, efficiency),
    }
    return {
        "status": "conditional horizon-data calculation; exterior detectors unresolved",
        "error_threshold": 0.05,
        "small_displacement_annulus_r_over_D": [0.5, 2.0],
        "annulus_fraction": annulus,
        "temporal_cases": temporal,
        "patch_cases": patch_cases,
        "same_visibility_controls": equal_visibility,
        "control_warning": "Concentrated profile is changed free radiation data, not the same charge trajectory.",
        "not_computed": ["bulk detector implementation", "exterior redundancy",
                         "optimal exterior coherence recovery", "matched material bath"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run_scan()
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="ascii")
    print(json.dumps({"annulus_fraction": result["annulus_fraction"],
                      "temporal_cases": result["temporal_cases"],
                      "same_visibility_controls": result["same_visibility_controls"]}, indent=2))
