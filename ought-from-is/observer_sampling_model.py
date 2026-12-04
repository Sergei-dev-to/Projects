#!/usr/bin/env python3
"""A finite marked-point-process model of anthropic sampling.

The script keeps three ingredients separate:

1. a physical process that generates civilization origins and lifetimes;
2. a measure over candidate self-locations;
3. an observation model for the absence of detectable predecessors.

It uses only the Python standard library.  Results are Monte Carlo estimates with
analytic checks for the all-civilization baseline.
"""

from __future__ import annotations

import argparse
import csv
import math
import random
from dataclasses import dataclass, fields
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Config:
    worlds: int
    seed: int
    present: float
    mean_lifetime: float
    birth_a: float
    birth_b: float
    detection: tuple[float, ...]
    growth: tuple[float, ...]


@dataclass
class Accumulator:
    worlds: int = 0
    nonempty_worlds: int = 0
    total_mass: float = 0.0
    total_mass_sq: float = 0.0
    world_rank_fraction: float = 0.0
    world_origin_time: float = 0.0
    world_selected_n: float = 0.0
    pooled_rank_mass: float = 0.0
    pooled_origin_mass: float = 0.0
    pooled_n_mass: float = 0.0
    world_match: list[float] | None = None
    world_match_sq: list[float] | None = None
    pooled_match: list[float] | None = None
    pooled_match_sq: list[float] | None = None
    pooled_match_weight_cross: list[float] | None = None

    def initialize(self, n_detection: int) -> None:
        self.world_match = [0.0] * n_detection
        self.world_match_sq = [0.0] * n_detection
        self.pooled_match = [0.0] * n_detection
        self.pooled_match_sq = [0.0] * n_detection
        self.pooled_match_weight_cross = [0.0] * n_detection

    def add_world(
        self,
        total_n: int,
        candidates: list[tuple[float, int, float]],
        detection: tuple[float, ...],
    ) -> None:
        """Add candidates as (origin_time, rank, weight)."""
        self.worlds += 1
        if not candidates:
            return

        assert self.world_match is not None
        assert self.world_match_sq is not None
        assert self.pooled_match is not None
        assert self.pooled_match_sq is not None
        assert self.pooled_match_weight_cross is not None

        total_weight = sum(weight for _, _, weight in candidates)
        if not total_weight > 0.0:
            raise ValueError("Candidate weights must have positive total mass")

        rank_mass = 0.0
        origin_mass = 0.0
        match_mass = [0.0] * len(detection)
        for origin, rank, weight in candidates:
            rank_fraction = (rank - 0.5) / total_n
            rank_mass += weight * rank_fraction
            origin_mass += weight * origin
            for j, detectability in enumerate(detection):
                match_mass[j] += weight * ((1.0 - detectability) ** (rank - 1))

        self.nonempty_worlds += 1
        self.total_mass += total_weight
        self.total_mass_sq += total_weight * total_weight

        world_rank = rank_mass / total_weight
        world_origin = origin_mass / total_weight
        self.world_rank_fraction += world_rank
        self.world_origin_time += world_origin
        self.world_selected_n += total_n

        self.pooled_rank_mass += rank_mass
        self.pooled_origin_mass += origin_mass
        self.pooled_n_mass += total_weight * total_n

        for j, mass in enumerate(match_mass):
            world_value = mass / total_weight
            self.world_match[j] += world_value
            self.world_match_sq[j] += world_value * world_value
            self.pooled_match[j] += mass
            self.pooled_match_sq[j] += mass * mass
            self.pooled_match_weight_cross[j] += mass * total_weight


@dataclass(frozen=True)
class Result:
    hypothesis: str
    mean_civilizations: float
    sample_unit: str
    growth_rate: float
    framework: str
    detectability: float
    worlds: int
    nonempty_fraction: float
    mean_candidate_mass: float
    conditional_likelihood: float
    conditional_mc_se: float
    comparison_score: float
    mean_rank_fraction: float
    mean_origin_time: float
    mean_selected_world_size: float


def poisson(rng: random.Random, mean: float) -> int:
    """Knuth sampler; the configured means are deliberately modest."""
    threshold = math.exp(-mean)
    product = 1.0
    count = 0
    while product > threshold:
        count += 1
        product *= rng.random()
    return count - 1


def stable_seed(base_seed: int, mean: float) -> int:
    return base_seed + 1_000_003 * int(round(mean * 1_000_000))


def sample_birth(rng: random.Random, a: float, b: float) -> float:
    if a == 1.0 and b == 1.0:
        return rng.random()
    return rng.betavariate(a, b)


def candidate_sets(
    events: list[tuple[float, float]], config: Config
) -> dict[tuple[str, float], list[tuple[float, int, float]]]:
    """Build candidate sets after events have been sorted by origin time."""
    origins: list[tuple[float, int, float]] = []
    extant: list[tuple[float, int, float]] = []
    moments: dict[float, list[tuple[float, int, float]]] = {
        growth: [] for growth in config.growth
    }

    for index, (origin, lifetime) in enumerate(events):
        rank = index + 1
        origins.append((origin, rank, 1.0))
        age = config.present - origin
        alive = age >= 0.0 and age < lifetime
        if not alive:
            continue
        extant.append((origin, rank, 1.0))
        for growth in config.growth:
            moments[growth].append((origin, rank, math.exp(growth * age)))

    result: dict[tuple[str, float], list[tuple[float, int, float]]] = {
        ("civilization_origins", 0.0): origins,
        ("extant_civilizations", 0.0): extant,
    }
    for growth, values in moments.items():
        result[("current_observer_moments", growth)] = values
    return result


def simulate(mean: float, config: Config) -> dict[tuple[str, float], Accumulator]:
    rng = random.Random(stable_seed(config.seed, mean))
    keys = [
        ("civilization_origins", 0.0),
        ("extant_civilizations", 0.0),
        *(("current_observer_moments", growth) for growth in config.growth),
    ]
    accumulators = {key: Accumulator() for key in keys}
    for accumulator in accumulators.values():
        accumulator.initialize(len(config.detection))

    for _ in range(config.worlds):
        n = poisson(rng, mean)
        events = [
            (
                sample_birth(rng, config.birth_a, config.birth_b),
                rng.expovariate(1.0 / config.mean_lifetime),
            )
            for _ in range(n)
        ]
        events.sort(key=lambda event: event[0])
        sets = candidate_sets(events, config)
        for key, candidates in sets.items():
            accumulators[key].add_world(n, candidates, config.detection)

    return accumulators


def sample_variance(total: float, total_sq: float, count: int) -> float:
    if count < 2:
        return float("nan")
    return max(0.0, (total_sq - total * total / count) / (count - 1))


def results_for(
    mean: float,
    accumulators: dict[tuple[str, float], Accumulator],
    config: Config,
) -> list[Result]:
    rows: list[Result] = []
    hypothesis = f"mean_{mean:g}"
    for (sample_unit, growth), accumulator in accumulators.items():
        if accumulator.nonempty_worlds == 0 or accumulator.total_mass == 0.0:
            continue
        assert accumulator.world_match is not None
        assert accumulator.world_match_sq is not None
        assert accumulator.pooled_match is not None
        assert accumulator.pooled_match_sq is not None
        assert accumulator.pooled_match_weight_cross is not None

        p_nonempty = accumulator.nonempty_worlds / accumulator.worlds
        mean_mass = accumulator.total_mass / accumulator.worlds
        world_rank = accumulator.world_rank_fraction / accumulator.nonempty_worlds
        world_origin = accumulator.world_origin_time / accumulator.nonempty_worlds
        world_n = accumulator.world_selected_n / accumulator.nonempty_worlds
        pooled_rank = accumulator.pooled_rank_mass / accumulator.total_mass
        pooled_origin = accumulator.pooled_origin_mass / accumulator.total_mass
        pooled_n = accumulator.pooled_n_mass / accumulator.total_mass

        for j, detectability in enumerate(config.detection):
            world_likelihood = (
                accumulator.world_match[j] / accumulator.nonempty_worlds
            )
            variance = sample_variance(
                accumulator.world_match[j],
                accumulator.world_match_sq[j],
                accumulator.nonempty_worlds,
            )
            world_se = math.sqrt(variance / accumulator.nonempty_worlds)
            rows.append(
                Result(
                    hypothesis=hypothesis,
                    mean_civilizations=mean,
                    sample_unit=sample_unit,
                    growth_rate=growth,
                    framework="world_normalized",
                    detectability=detectability,
                    worlds=accumulator.worlds,
                    nonempty_fraction=p_nonempty,
                    mean_candidate_mass=mean_mass,
                    conditional_likelihood=world_likelihood,
                    conditional_mc_se=world_se,
                    comparison_score=world_likelihood,
                    mean_rank_fraction=world_rank,
                    mean_origin_time=world_origin,
                    mean_selected_world_size=world_n,
                )
            )

            pooled_likelihood = accumulator.pooled_match[j] / accumulator.total_mass
            residual_sq_sum = (
                accumulator.pooled_match_sq[j]
                - 2.0
                * pooled_likelihood
                * accumulator.pooled_match_weight_cross[j]
                + pooled_likelihood
                * pooled_likelihood
                * accumulator.total_mass_sq
            )
            residual_variance = max(
                0.0, residual_sq_sum / (accumulator.worlds - 1)
            )
            mean_weight = accumulator.total_mass / accumulator.worlds
            pooled_se = (
                math.sqrt(residual_variance / accumulator.worlds) / mean_weight
            )
            # Ensemble pooling multiplies raw model weight by expected matching
            # candidate mass: a joint selection/data score, not a silence likelihood.
            pooled_score = accumulator.pooled_match[j] / accumulator.worlds
            rows.append(
                Result(
                    hypothesis=hypothesis,
                    mean_civilizations=mean,
                    sample_unit=sample_unit,
                    growth_rate=growth,
                    framework="ensemble_pooled",
                    detectability=detectability,
                    worlds=accumulator.worlds,
                    nonempty_fraction=p_nonempty,
                    mean_candidate_mass=mean_mass,
                    conditional_likelihood=pooled_likelihood,
                    conditional_mc_se=pooled_se,
                    comparison_score=pooled_score,
                    mean_rank_fraction=pooled_rank,
                    mean_origin_time=pooled_origin,
                    mean_selected_world_size=pooled_n,
                )
            )
    return rows


def analytic_world_silence(mean: float, detectability: float) -> float:
    """World-normalized all-origin likelihood, conditional on N > 0."""
    if detectability == 0.0:
        return 1.0
    p_n = math.exp(-mean)
    numerator = 0.0
    n = 0
    while n < 10000:
        n += 1
        p_n *= mean / n
        rank_average = (1.0 - (1.0 - detectability) ** n) / (
            n * detectability
        )
        numerator += p_n * rank_average
        if n > mean and p_n < 1e-16:
            break
    return numerator / (1.0 - math.exp(-mean))


def analytic_pooled_silence(mean: float, detectability: float) -> float:
    """Event-pooled all-origin likelihood."""
    if detectability == 0.0:
        return 1.0
    return (1.0 - math.exp(-mean * detectability)) / (
        mean * detectability
    )


def find_row(
    rows: Iterable[Result],
    mean: float,
    sample_unit: str,
    growth: float,
    framework: str,
    detectability: float,
) -> Result:
    for row in rows:
        if (
            row.mean_civilizations == mean
            and row.sample_unit == sample_unit
            and row.growth_rate == growth
            and row.framework == framework
            and row.detectability == detectability
        ):
            return row
    raise KeyError((mean, sample_unit, growth, framework, detectability))


def validate(rows: list[Result], means: tuple[float, ...], config: Config) -> None:
    for mean in means:
        for detectability in config.detection:
            for framework, analytic in (
                ("world_normalized", analytic_world_silence(mean, detectability)),
                ("ensemble_pooled", analytic_pooled_silence(mean, detectability)),
            ):
                row = find_row(
                    rows,
                    mean,
                    "civilization_origins",
                    0.0,
                    framework,
                    detectability,
                )
                tolerance = max(6.0 * row.conditional_mc_se, 0.002)
                if abs(row.conditional_likelihood - analytic) > tolerance:
                    raise AssertionError(
                        f"Analytic check failed for mean={mean}, d={detectability}, "
                        f"framework={framework}: got {row.conditional_likelihood}, "
                        f"expected {analytic}, tolerance {tolerance}"
                    )

        origin = find_row(
            rows, mean, "civilization_origins", 0.0, "ensemble_pooled", 0.0
        )
        expected_selected_n = mean + 1.0
        tolerance = max(0.04, 10.0 * math.sqrt(max(mean, 1.0) / config.worlds))
        if abs(origin.mean_selected_world_size - expected_selected_n) > tolerance:
            raise AssertionError(
                f"Size-bias check failed for mean={mean}: got "
                f"{origin.mean_selected_world_size}, expected {expected_selected_n}"
            )

        expected_nonempty = 1.0 - math.exp(-mean)
        world_origin = find_row(
            rows, mean, "civilization_origins", 0.0, "world_normalized", 0.0
        )
        if abs(world_origin.nonempty_fraction - expected_nonempty) > max(
            0.004, 6.0 / math.sqrt(config.worlds)
        ):
            raise AssertionError("Poisson nonempty-world check failed")

    if 0.0 in config.growth:
        for mean in means:
            for framework in ("world_normalized", "ensemble_pooled"):
                for detectability in config.detection:
                    extant = find_row(
                        rows,
                        mean,
                        "extant_civilizations",
                        0.0,
                        framework,
                        detectability,
                    )
                    flat = find_row(
                        rows,
                        mean,
                        "current_observer_moments",
                        0.0,
                        framework,
                        detectability,
                    )
                    if abs(extant.conditional_likelihood - flat.conditional_likelihood) > 1e-12:
                        raise AssertionError("Flat observer moments must equal extant weighting")


def write_csv(path: Path, rows: list[Result]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    names = [field.name for field in fields(Result)]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=names)
        writer.writeheader()
        for row in rows:
            writer.writerow({name: getattr(row, name) for name in names})


def label(sample_unit: str, growth: float) -> str:
    if sample_unit == "civilization_origins":
        return "civilization origins"
    if sample_unit == "extant_civilizations":
        return "extant civilizations"
    if growth < 0:
        return f"current observer-moments, declining (g={growth:g})"
    if growth > 0:
        return f"current observer-moments, growing (g=+{growth:g})"
    return "current observer-moments, flat (g=0)"


def print_summary(
    rows: list[Result], means: tuple[float, ...], config: Config
) -> None:
    print("# Observer-sampling sensitivity model")
    print()
    print(
        f"worlds per hypothesis: {config.worlds:,}; present={config.present:g}; "
        f"mean lifetime={config.mean_lifetime:g}; seed={config.seed}"
    )
    print()
    print("Analytic check for the all-civilization measure:")
    print()
    print("| mean N | d | world MC | world exact | pooled MC | pooled exact |")
    print("|---:|---:|---:|---:|---:|---:|")
    for mean in means:
        for detectability in config.detection:
            world = find_row(
                rows,
                mean,
                "civilization_origins",
                0.0,
                "world_normalized",
                detectability,
            )
            pooled = find_row(
                rows,
                mean,
                "civilization_origins",
                0.0,
                "ensemble_pooled",
                detectability,
            )
            print(
                f"| {mean:g} | {detectability:g} | "
                f"{world.conditional_likelihood:.6f} | "
                f"{analytic_world_silence(mean, detectability):.6f} | "
                f"{pooled.conditional_likelihood:.6f} | "
                f"{analytic_pooled_silence(mean, detectability):.6f} |"
            )

    if 0.5 not in means or 5.0 not in means:
        return

    print()
    print(
        "Posterior P(mean N = 5 | selected under framework, no detectable "
        "predecessor), with equal comparison-stage model weights:"
    )
    print()
    headers = " | ".join(f"d={value:g}" for value in config.detection)
    print(f"| sampled unit | framework | {headers} |")
    print("|---|---|" + "---:|" * len(config.detection))
    keys = [
        ("civilization_origins", 0.0),
        ("extant_civilizations", 0.0),
        *(("current_observer_moments", growth) for growth in config.growth),
    ]
    for sample_unit, growth in keys:
        for framework in ("world_normalized", "ensemble_pooled"):
            values = []
            for detectability in config.detection:
                rare = find_row(
                    rows, 0.5, sample_unit, growth, framework, detectability
                )
                common = find_row(
                    rows, 5.0, sample_unit, growth, framework, detectability
                )
                posterior = common.comparison_score / (
                    rare.comparison_score + common.comparison_score
                )
                values.append(f"{posterior:.4f}")
            framework_label = (
                "one nonempty world first"
                if framework == "world_normalized"
                else "pool all candidate mass"
            )
            print(
                f"| {label(sample_unit, growth)} | {framework_label} | "
                + " | ".join(values)
                + " |"
            )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--worlds", type=int, default=200_000)
    parser.add_argument("--seed", type=int, default=20260821)
    parser.add_argument(
        "--means",
        type=float,
        nargs="+",
        default=(0.3, 0.5, 1.0, 3.0, 5.0, 10.0, 30.0),
    )
    parser.add_argument("--present", type=float, default=0.2)
    parser.add_argument("--mean-lifetime", type=float, default=0.2)
    parser.add_argument("--birth-a", type=float, default=1.0)
    parser.add_argument("--birth-b", type=float, default=1.0)
    parser.add_argument(
        "--detection",
        type=float,
        nargs="+",
        default=(0.0, 0.1, 0.5, 1.0),
    )
    parser.add_argument(
        "--growth", type=float, nargs="+", default=(-5.0, 0.0, 5.0)
    )
    parser.add_argument("--csv", type=Path)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    means = tuple(args.means)
    detection = tuple(args.detection)
    growth = tuple(args.growth)
    if args.worlds < 2:
        raise SystemExit("--worlds must be at least 2")
    if any(mean <= 0.0 for mean in means):
        raise SystemExit("all --means must be positive")
    if not 0.0 < args.present <= 1.0:
        raise SystemExit("--present must lie in (0, 1]")
    if args.mean_lifetime <= 0.0:
        raise SystemExit("--mean-lifetime must be positive")
    if args.birth_a <= 0.0 or args.birth_b <= 0.0:
        raise SystemExit("beta birth parameters must be positive")
    if any(not 0.0 <= value <= 1.0 for value in detection):
        raise SystemExit("detectability values must lie in [0, 1]")

    config = Config(
        worlds=args.worlds,
        seed=args.seed,
        present=args.present,
        mean_lifetime=args.mean_lifetime,
        birth_a=args.birth_a,
        birth_b=args.birth_b,
        detection=detection,
        growth=growth,
    )

    rows: list[Result] = []
    for mean in means:
        rows.extend(results_for(mean, simulate(mean, config), config))

    validate(rows, means, config)
    if args.csv is not None:
        write_csv(args.csv, rows)
    print_summary(rows, means, config)


if __name__ == "__main__":
    main()
