# D2: a measurement boundary is not yet a causal horizon

Date: 2026-09-06. Status: primary-literature audit and checked radial measure
conversion. No novelty claim for the underlying measurement construction.

## The relevant existing construction

[Jackson and Caves, 2306.06167](https://arxiv.org/html/2306.06167) describe
continuous measurements using instrumental Lie groups. Isotropic spin
monitoring produces positive effects on a hyperbolic manifold, approaching
a spin-coherent phase-space boundary. Their construction has a unitary
meter dilation; stochastic outcomes need not be fundamental collapse.
The supplied observables and choice of meter readout matter. The same
unconditional channel can have a stochastic-unitary unraveling without
informative outcomes (appendix A). Their term "chaotic" concerns an
infinite-dimensional universal instrument, not a calculated Lyapunov exponent.

The detailed [spin paper, 2107.12396v3](https://arxiv.org/html/2107.12396v3),
sections 3.1.3 and 3.7-3.8, separates a frozen input-POVM direction from a
wandering postmeasurement direction. It explicitly distinguishes the Kraus
reference measure from actual outcome probabilities. It also gives the
sufficient anisotropy condition epsilon*gamma*T*j^2 << 1 and leaves a
more complete robustness analysis open. These facts are prior work.

This is closer to our motivating analogy than a fixed-background detector
calculation: a low-dimensional classical outcome manifold is selected by
measurement dynamics. But the hyperbolic radial coordinate is measurement
strength, not a physical spatial radius. There is no derived light cone,
gravitational field, area law, or irreversible causal exclusion. A limiting
rank-one effect also does not certify multiple observers' records.

## An operational scale check

Let tau=gamma*t, where gamma multiplies monitoring of UNNORMALIZED J_a.
Write the positive effect, up to its scalar measure, as

    E = U^dagger exp(2 a J_z) U,  a>=0.

The second-to-first eigenvalue ratio is exp(-2a). The radial reference
diffusion has drift coth(a) and unit diffusion coefficient in tau. Solving
its forward equation from the identity gives the normalized density

    P_0(a,tau) = sqrt(2/pi) a sinh(a) tau^(-3/2)
                 exp[-a^2/(2 tau)-tau/2].

To calculate actual outcomes, include the Born weight. At a fixed radius,
isotropy makes the averaged effect scalar by Schur's lemma. Thus the RADIAL
outcome law is independent of the initial density matrix within one spin-j
irrep, even though the angular outcome law generally is not. Setting d=2j+1,

    p_j(a,tau) = P_0(a,tau) exp[-2 tau j(j+1)]
                Tr(exp(2aJ_z))/d
              = sqrt(2/pi) a sinh(d a)/(d tau^(3/2))
                exp[-a^2/(2 tau)-d^2 tau/2].

The finite character sum provides an independent normalization check.
The subscript zero on P_0 denotes the reference law, not a spin-zero
purity experiment. Equivalently,

    a^2/tau has a noncentral chi-squared law with
    degrees of freedom 3 and noncentrality d^2 tau.

The reweighted density obeys

    partial_tau p = (1/2) partial_a^2 p
                    - partial_a[d coth(d a) p].

These formulas are a direct calculation from the known instrument and its
character weight, not a new physical mechanism. They make the probability
measure explicit before assigning a physical concentration time.

## What scale follows?

For failure probability .05 and eigenvalue ratio threshold .01, the exact
noncentral-chi CDF gives:

| j | gamma*t | (2j+1)*gamma*t | kappa*t if X=J/j |
| --- | --- | --- | --- |
| .5 | 1.96759832 | 3.93519664 | .49189958 |
| 1 | 1.23283017 | 3.69849051 | 1.23283017 |
| 10 | .13600276 | 2.85605800 | 13.60027621 |
| 100 | .01233897 | 2.48013286 | 123.38969430 |
| 1000 | .00117869 | 2.35855041 | 1178.68585995 |

At large j and fixed failure probability, (2j+1)gamma*t approaches
a_threshold=log(100)/2=2.30258509. Concentration is therefore of order
1/(gamma*j), not the order-1/gamma scale of the reference radial law.
This is compatible with the paper's sufficient reference-measure bound;
the paper explicitly does not equate that law with actual outcomes.

If instead the experimentally fixed monitoring strength is kappa for
X_a=J_a/j, then gamma=kappa/j^2 and the time is of order j/kappa.
The opposite size trends refer to different physical coupling conventions.
Neither yields a universal number of states or a Planck scale.

This is a final-time effect-rank concentration probability, NOT a
first-passage time, a direction-estimation error, or a redundant-record
threshold. Those questions require additional observables.

## Next bounded question

Test whether finite-resolution phase-space records remain stable at fixed
small anisotropy as j grows, despite loss of exact instrumental Lie-group
closure. Do not call a change of exact algebra dimension physical chaos.

The known epsilon << 1/j^2 condition is sufficient for a strict
representation-level comparison over time 1/gamma. It is not a necessary
condition for macroscopic classicality. Replacing its target by an operational
record criterion is deliberately a DIFFERENT question, not a stronger proof.

Before a simulation campaign:

1. Read the 2025 continuation [2510.13980](https://arxiv.org/abs/2510.13980)
   and citations for overlap; the abstract alone is not a priority audit.
2. Derive the tangent-plane Gaussian approximation for unequal monitoring
   rates, including its domain, time scales, and readout statistics.
3. Check whether packet width remains O(j^(-1/2)) while its squeezing is
   finite. If so, exact spin-coherent proximity and finite-resolution
   classicality differ even at fixed anisotropy.
4. Compare exact finite-spin instruments, not only conditional-state purity.
   Any claimed public variable needs separate finite output fragments and
   accumulated backaction. A supplied S^2 is still not spacetime emergence.

Potential value: an operational robustness criterion for a genuinely
measurement-generated boundary. Originality and a connection to causal
organization remain unestablished. Reject the direction if it reduces to
standard Gaussian filtering without an additional meaningful dependency.

## Reproducibility

`instrument_radial_measure.py` evaluates the stable density, CDF, and
fixed-confidence concentration time. Three tests check normalization,
independent character reweighting, the forward equation, and large-j scaling.
The initial finite-difference check needed a smaller temporal step in the
large-drift case; no tolerance was loosened to hide the discretization error.

    python -m unittest test_instrument_radial_measure -v
