"""Initial reduced-coherence curvature for a strongly squeezed cold bosonic fluid.

Uses the spectrum in early_dark_modes.py. Run with Python from any directory.
All k are comoving Mpc^-1. The selected real cosine points along the z axis.
For a product growing-mode Gaussian, report the leading phase contribution only.
The coefficient of time squared is proportional to
P(k) sum_p P(p)P(r) [2 |k cross p|^2/(k^2 p^2 r^2)]^2 / volume,
where r = -k-p. All omitted factors are common in a given comparison.
Both real quadratures of the partner modes are included by the signed lattice
sum. Permutations and real-mode normalization yield only common factors.
"""
import numpy as np

from early_dark_modes import power_at_unit_growth


def triangle_weight(k, spacing, cutoff):
    axis = spacing * np.arange(-round(cutoff/spacing), round(cutoff/spacing)+1)
    x, y = np.meshgrid(axis, axis, indexing="ij", sparse=True)
    transverse = x*x + y*y
    total = 0.0
    short_pairs = 0.0
    for z in axis:
        p2 = transverse + z*z
        r2 = transverse + (z+k)**2
        use = (transverse > 0) & (p2 <= cutoff**2) & (r2 <= cutoff**2)
        p = np.sqrt(p2[use])
        r = np.sqrt(r2[use])
        vertex = 2*transverse[use]/(p*r)**2
        # Compare the geometric form with the cyclic sum from delta (grad Pi)^2.
        cyclic = (p2[use]+k*z)/(p*r)**2 + (k+z)/(k*r**2) - z/(k*p**2)
        np.testing.assert_allclose(vertex, cyclic, rtol=1e-9, atol=1e-14)
        weights = power_at_unit_growth(p)*power_at_unit_growth(r)*vertex**2
        total += weights.sum()
        short_pairs += weights[(p >= 10) & (r >= 10)].sum()
    return power_at_unit_growth(k)*total*spacing**3, short_pairs/total


def main():
    for spacing, cutoff in [(0.5,20), (0.5,30), (0.25,20)]:
        results = {k: triangle_weight(k,spacing,cutoff) for k in [0.5,1,2,5,10]}
        print(f"Grid {spacing:g}, cutoff {cutoff:g} (comoving Mpc^-1)")
        for k, (weight, fraction) in results.items():
            print(f"  k={k:4g}  relative curvature={weight/results[1][0]:.5g}"
                  f"  fraction with both partners k>=10: {fraction:.4g}")


if __name__ == "__main__":
    main()
