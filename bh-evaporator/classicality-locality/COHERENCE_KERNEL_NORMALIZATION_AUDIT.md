# Normalization audit of a recent coherence-to-geometry claim

2026-09-08 UTC. Independent algebraic/numerical audit; no claim that this
invalidates emergent geometry generally or establishes our original goal.

Source: A. T. Patrascu, *Quantum corrections to the AdS bulk from a
semiclassical description of D-branes*, EPJC86,466 (4 May2026):
https://link.springer.com/article/10.1140/epjc/s10052-026-15724-x
Publisher HTML sections2-4, Theorems1/2 and proofs were read directly.
Follow-up: published PDF pp5-8 also confirms the relevant assumptions and
metric definitions. See KERNEL_REALIZATION_AND_SIGNATURE.md for the exact
shape criterion, conditional operator-realization rigidity, signature scope,
and approximate conditioning bound. The expanded audit now has twelve tests.

The paper's Eq27 factorizes the two-point matrix elements into a spacetime
kernel and a mode kernel. Its Eq47 normalizes the mixed derivative by the
coincident correlator. Theorem2 claims that nonzero off-diagonal coherence
and a nonzero mixed derivative imply different coherent/decohered metrics.

## Exact cancellation

Under those assumptions the correlator has the form

    C_M(U,U')=S_M K(U,U'),

where S_M is independent of U,U'. Wherever the denominators are nonzero,

    -partial_U partial_U' C_M / C_M(U,U)
       = -partial_U partial_U' K / K(U,U).

Deleting mode off-diagonals changes S_M but not this metric. The normalized
metric therefore remains EXACTLY unchanged, including for nonzero mixed
derivatives of the off-diagonal part. A nonzero numerator contribution does
not suffice when its denominator changes proportionally. Equation50 introduces
coordinate dependence in Xi_M that is absent from the factorization.

This is a structural identity for any admissible K, not a numerical assertion
about a special spacetime. A simple Hermitian-operator example checks it:

    M=2, c_n proportional to exp[-n^2/(2M^2)], phases=0,
    G_nm=exp[-((n-m)/M)^2], Phi(x)=exp(x)*sqrt(G).

Then Phi(x)Phi(y)=exp(x+y)G. At x=y=0, the coherent correlation is1.72707632,
the diagonal one1, and the off-diagonal mixed derivative.72707632. Both
normalized one-coordinate metrics equal-1. This example realizes the
algebraic assumptions; it is not an AdS construction. The cancellation above
also applies to any reference kernel selected to reproduce AdS.

## Independent scaling check

Even allowing absorption of the leading coherent normalization (sum c_n)^2,
the claimed inverse-square correction is not obtained from the stated
amplitude width and slow-phase assumptions. For h(z)=1 and phi_n=n/M, the
rescaled sum tends to

    |integral_0^1 exp(-u^2/2+i*u) du|^2
      / [integral_0^1 exp(-u^2/2) du]^2 = .92287981655,

not1. At M32,64,128,256, M^2*(1-ratio) is78.85,315.70,1263.24,5053.63.
With the positive Gaussian kernel h(z)=exp(-z^2) and CONSTANT phases, the
same rescaling tends to.86693066267; at M256 it is.86694344509. Thus the
issue is not peculiar to a constant mode kernel. The amplitude profile has
width of order M; normalized moments of n-m do not remain order one.

`coherence_kernel_audit.py` and four tests verify the symbolic cancellation,
an explicit Hermitian realization, discrete sums and independent quadrature
limits. A search for a correction/comment returned the publication and
copies, not an independently verified response. That search is not proof of
novelty. This audit has not been sent to the author or published.

## Consequence for our program

This paper cannot currently supply the missing common mechanism under its
stated assumptions. A geometry claim must survive normalization and must
derive changes of kernel SHAPE, not merely of a scalar coherence amplitude.
A prescribed kernel chosen to give AdS also does not establish dynamical
selection or the formation of redundant records.

Four audit tests pass in.053s. The fuzzy-sphere focused163 tests separately
passed70.004s; no broad full-suite rerun was made at this checkpoint.
