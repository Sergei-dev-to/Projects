# The 0.1137056 coefficient is a saddle action gain

Date: 2026-09-07. Source verification, not an original transition scale.

## What was checked

[Ivo, Li and Maldacena,2409.14218](https://arxiv.org/html/2409.14218),
Sections1,2.3,3.1-3.2,3.7-3.9, provides a concrete regional gravitational
calculation. Its trace-out saddle matches both fields and conjugate
momenta across the two histories. Their agreement then extends through
the domain of dependence using the supplied equations of motion.
This uses causal dynamics; it does not derive causality from tracing.

The fixed-area example has a singular intrinsic curvature at the ideal
zero-width observation surface, explicitly noted in the paper. The paper
computes classical saddle actions, not one-loop determinants or a
record-producing detector interaction. This limits our use of its result.

## Independent coefficient check

Use the source's SO(3)-invariant harmonics and spectral weights

    Y_l(theta)=sin((l+1)*theta)/sin(theta),
    lambda_l=l(l+1)(l+2),
    A=8*pi^2*epsilon_r*M_pl^2/H_r^2=epsilon_r*S_r.

At the equator, Y_l=0 for odd l and Y_l=(-1)^(l/2) for even l.
Write y_l=Y_l(pi/2). Fixing only the area imposes
c_0=-sum_(l>0) y_l*c_l. The part of the leading action bracket that depends
on these modes can therefore be minimized directly:

    2*c_0 + (1/2) sum_l lambda_l*c_l^2
      = (1/2) sum_l lambda_l*(c_l-2*y_l/lambda_l)^2
        -2 sum_l y_l^2/lambda_l.

The homogeneous full-slice condition fixes every c_l to zero. Relaxing all
but the equatorial constraint increases the leading log density by

    Delta log rho = A*a,
    a = 2 sum_(l=2,4,...) 1/[l(l+1)(l+2)]
      = 3/2 - 2*log(2) = 0.11370563888010943.

The last identity follows from the partial fractions

    2/[l(l+1)(l+2)] = 1/l - 2/(l+1) + 1/(l+2)

and the alternating harmonic series. This reproduces the difference of
the source's Eqs63 and68 within its leading slow-roll approximation, without
using the dimensionally inconsistent prefactor printed in Eq73.

Direct finite sums, evaluated locally:

| Maximum l | Coefficient | Difference from a |
| --- | --- | --- |
| 10 | 0.11024531024531023 | 0.003460328634799198 |
| 100 | 0.11365758275021726 | 0.00004805612989217112 |
| 1000 | 0.11370514087437335 | 0.0000004980057360798318 |

The convergence is compatible with an O(l_max^-2) tail. No additional
physical claim rests on these numerical sums.

## What this does and does not count

The enhancement follows from relaxing a geometric boundary condition and
allowing a lower-action field profile. It is already present at saddle
level. It is not, by this derivation, log of a count of independently
readable records, a density-matrix entropy, or a universal Hilbert-space
threshold. The two boundary-value problems impose different amounts of
data. Probability-density prefactors and measures must also be specified
before treating their leading exponential comparison as an exact
normalized probability ratio.

Source2602.13387v3 footnote11 invokes this difference when discussing an
O(1)*S_unobs contribution. The algebra confirms its numerical coefficient;
it does not independently establish that interpretation as state counting.

The conditional geometry is nontrivial. To connect it to our aspiration,
we would still need an actual unitary record interaction, the conditional
gravitational saddle for that interaction, and an operational fragment
readout. No such interaction has been extracted from these equations yet.
