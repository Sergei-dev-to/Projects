# Second-order phase access and a moment-matched coherent-state control

2026-09-08 UTC. Status: fixed-fast-time perturbative coefficient verified.
This corrects interpretation of the averaged record benchmark. It is not
a common classicality/geometry mechanism or a native slow-time certificate.

## Native reduction for this coefficient

Let epsilon=sqrt(h), and use the radial oscillator coordinate r and one
prepared minus-polarization probe coordinate q. Native N3 tensors give

    H0 = sqrt(2) n_r + sqrt(6) n_q,
    H1 = a r^3 + r (b q^2 + beta),
    H2 = c r^2 q^2 + source-only terms,
    a=.54433105395, b=3.67423461417, c=1,
    beta=5.30502116982.

The full Hamiltonian expansion is H0+epsilon H1+epsilon^2 H2+... . These
two-oscillator operators compute the selected phase coefficient only, not
an exact invariant quantum subspace of the matrix model.

Why the reduction is allowed for the |0> +/- |2> source contrast:

- The native two-radial/one-other cubic tensor vanishes. A single cubic
  interaction with the receiver can change radial number only by one.
- Radial coordinate and momentum rows of the leading reduced kinetic
  correction vanish. Native residual1.13e-15 verifies this condition.
- The prepared probe is an eigenvector of both radial quadratic coupling
  matrices. Residuals are3.56e-14 and1.43e-14. There is no radial-mediated
  cubic mixing between this probe and its orthogonal complement.
- Two cubic interactions can reach the phase contrast through r B twice,
  or r^3 and r B. Terms with no radial factor cannot contribute to this
  radial coherence at this order. Source-only terms disappear after tracing
  the source, with all density cross terms retained.
- Other oscillators enter a probe-dependent cross term only through their
  one-point mean of B. For the given two probes, the selected vacuum
  subtraction cancels the other probe's added half quantum. This yields beta
  above. An explicit second quantum probe reproduces the reduced coefficient.

`fuzzy_sphere_second_order_phase.py` uses a block-triangular sparse exponential
to calculate the ordered Dyson vectors u+epsilon v+epsilon^2 w. The reduced
second coefficient includes wu^dagger+uw^dagger+vv^dagger. Omitting vv^dagger
would spoil cancellations. Source9/probe6 levels cover both cubic actions
on the k2 input without a path cutoff; larger source11/probe8 agrees.

## Results

For a single prepared probe, D_phase=h*d2(tau)+O(h^(3/2)) at FIXED fast time:

| tau | d2 |
|---|---:|
| .5 | .70051191349 |
| 1 | 1.19882943775 |
| 2 | 1.36464635678 |

Phase guessing advantage is D/2. At tau1, direct quartic alone gives.20428588,
double-cubic plus its density cross term gives1.22090946, and the complete
coefficient is1.19882944. Distances do not add, so these are controls, not a
decomposition of the final trace distance. Native first-order k1 readout is
independently reproduced by the reduced operators.

The finite reduced polynomial model gives D/h=1.19509430,1.19845514,1.19879200
for h=1e-3,1e-4,1e-5. This verifies the derivative calculation, NOT finite-h
evolution of the full matrix Hamiltonian. All slow-time remainder and dressed
preparation/readout limitations from the preceding notes remain open.

## Actual averaging differs from a resonant Hamiltonian truncation

At tau1, number probabilities alone have phase-distance coefficient.00094308.
Uniformly average the reduced density difference over tau in[0,20] BEFORE
taking its trace norm. The resulting coefficients are

    optimal single-probe distance: .10780425856 h,
    number-readout distance:       .10104666950 h.

The128/192-node Gauss-Legendre density matrices agree to2.13e-13. An earlier
48-node calculation was insufficiently resolved and is not the reported
result. Averaging does not eliminate the phase signal in this fixed window.
This corrects the suggestion that bandwidth restriction alone explains the
effective model's exact privacy. The result does not establish an infinite-
time limit or permit taking this fixed-time expansion to tau~1/h.

## The signal does not witness the cat's nonclassical structure

For any receiver observable, its first Heisenberg correction has radial
polynomial degree at most1. The second has degree at most2. In particular,
[r(t)^3,r(s)] is proportional to r(t)^2, not a fourth-degree source operator.
The other nested cubic commutators and direct quartic commutators obey the
same degree bound. Thus the receiver channel through order h depends only
on the radial source's first two canonical moments. Numerical k3 and k4
phase contrasts cancel through this order, including the apparent r^3/r B
paths for k4. This is not a proved all-orders hierarchy.

The k2 cats have <a>=0, <a^dagger a>=1 and <a^2>=+/-1/sqrt(2). Define

    x_sigma^2=(1+sigma/sqrt(2))/2,
    y_sigma^2=(1-sigma/sqrt(2))/2,
    rho_sigma=(1/4) sum_(sx,sy=+/-1)
               |sx*x_sigma+i*sy*y_sigma><sx*x_sigma+i*sy*y_sigma|.

These positive mixtures of four coherent states have exactly the same
first two moments. Their computed output density contrast agrees with
the cats' second-order contrast to1.83e-13. Their mean occupation also equals1.
A smooth positive Gaussian distribution of coherent amplitudes, with real
and imaginary variances x_sigma^2 and y_sigma^2, matches these moments too;
the conclusion does not depend on allowing discrete positive P measures.
They are NOT orthogonal source labels and are not a resource-matched
substitute for the whole source discrimination task. What this establishes
is that this particular phase signal cannot distinguish a cat from the
corresponding positive coherent-state mixture.

Positive coherent-state mixtures are classical under a phase-space criterion,
not automatically classical public records. Ferraro and Paris explicitly
distinguish that criterion from locally broadcastable classical correlations:
https://arxiv.org/html/1203.2661 (body criteria P/C and Eqs1-4 read).
Do not conflate the two notions or call this control a classical simulation
of the entire native model.

## Prior and program decision

Thompson et al., *Strong dispersive coupling of a high finesse cavity to a
micromechanical membrane*, already distinguish position-squared coupling
from its number-conserving rotating-wave approximation, and calculate
corrections from discarded terms. Body p5 and supplement Eqs7-14 read:
https://arxiv.org/pdf/0707.1724
The generic distinction is known optomechanics, not a new horizon mechanism.

This branch now supplies calibration and counterexamples, not positive
common-emergence evidence. The assumed spherical geometry does not emerge
when the receiver becomes accurate; privacy depends on approximation order
and the measured source moments. Further fine-tuning these meters is not
the next central research task. Native slow-time admission remains unfinished
but is not to be mistaken for the missing geometry-selection mechanism.
NEXT: COHERENCE_GEOMETRY_REENTRY_GATE.md.

Nine added tests; focused163/70.004s pass, session82848 exit0. Separate
coherence-kernel audit tests are reported in their own result/checkpoint.
