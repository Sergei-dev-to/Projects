# Kernel realization, signature, and conditioning

Continuation of COHERENCE_KERNEL_NORMALIZATION_AUDIT.md. Independent
derivations and executable controls, not a common-origin mechanism or a
claim of priority. The earlier F0 audit already distinguished covariance
positivity from Lorentzian geometry. The contribution here is an explicit
scope, operator-realization check, and quantitative first-derivative bound.

## Published-source verification

The published PDF was read, including pp5-8, Eqs27,30,61-64 and the proof
of Theorem2: https://inspirehep.net/files/5a88005c89f303cdb849629023f0fc05
It confirms the factorization and separately normalized metrics used in
our previous counterexample. This is not an HTML transcription issue.
Browser PDF screenshots timed out for this source; verification used its
extracted PDF text, not a successful visual comparison.

## Exact local criterion

Write C=D+O, d=D(x,x), o=O(x,x), A=partial_x partial_y D|,
B=partial_x partial_y O|. For the paper's prescription and nonzero
d and d+o:

    g[C]-g[D] = (o*A-d*B)/(d*(d+o)).

Consequently the necessary and sufficient pointwise condition for a change
in these coordinate components is o*A != d*B. Nonzero O and B are not
sufficient. O=aD for coordinate-independent a cancels exactly. This is
not a criterion for physically inequivalent spacetimes: coordinate/gauge
equivalence and causal dynamics still require separate tests.

## Regular Hermitian kernels do not give a Lorentzian metric this way

Assume fixed rho>=0, Tr rho=1; a Hermitian family Phi(x), differentiable
in the weighted Hilbert-Schmidt norm; and finite C(x,x)=Tr rho Phi(x)^2>0.
The finite-dimensional implementation satisfies these regularity conditions.
For real v and B_v=sum_mu v_mu partial_mu Phi:

    v^T Re(partial_x partial_y C|) v = Tr rho B_v^2 >= 0.

Thus -Re(partial_x partial_y C|)/C(x,x) is negative semidefinite, not
Lorentzian in dimension >=2. Flipping the overall sign does not fix this.
State positivity, operator Hermiticity, and regular coincidence are essential.
This does not apply unchanged to renormalized composite operators, arbitrary
Green functions, or distributional short-distance limits.

There is also a normalization issue independent of signature. Define
a_mu=Re Tr rho Phi partial_mu Phi and G_mu,nu=Re Tr rho partial_mu Phi
partial_nu Phi. The real normalized-feature kernel gives

    q_mu,nu = G_mu,nu/C - a_mu*a_nu/C^2 >= 0.

This is the Gram metric of Phi/sqrt(C) in the real weighted operator space.
It is invariant under a smooth positive local rescaling Phi(x)->f(x)Phi(x).
The paper's raw derivative prescription generally is not. Neither metric
supplies light cones merely by being called geometric. q is a useful
distinguishability geometry, not a proposed replacement spacetime metric.

## Closed operator factorization has an additional rigidity

Suppose the stronger FULL operator identity holds on a finite Hilbert space:

    Phi(x)Phi(y)=K(x,y)H,

with Hermitian Phi, nonzero H>=0, and K(x0,x0)=k0>0. Set A=Phi(x0).
Then A^2=k0 H. The common null space of H is killed by every Phi(x), since
Phi(x)^2=K(x,x)H and Phi(x) is Hermitian. Restrict to its orthogonal support;
A is invertible there. The identity at y=x0 implies

    Phi(x)A=K(x,x0)H,
    Phi(x)=[K(x,x0)/k0] A = f(x)A.

Hermiticity makes f real. Hence K(x,y)=k0 f(x)f(y). Wherever f!=0,
the raw derivative metric has rank at most one, and the normalized-feature
metric q is identically zero. A nondegenerate smooth multicoordinate metric
cannot be chosen arbitrarily while retaining this closed realization.

IMPORTANT LIMIT: the paper's finite superposition does not by itself prove
that intermediate operator states remain in that finite sector. This
rigidity is therefore a conditional statement, not an unconditional further
refutation of its infinite-dimensional construction.

An explicit Hermitian dilation shows why the distinction matters. Let P
retain M states, H>0 there, and v(x) be a real feature vector of dimension r.
Set V(x)=v(x) tensor sqrt(H), mapping P into rM auxiliary states, and

    Phi(x) = [ 0       V(x)^T ]
             [ V(x)   0      ].

Then P Phi(x)Phi(y) P = [v(x).v(y)] H. The compressed product factorizes,
although the full product does not. For v(x)=(1,x1,x2), rho=P/M and x=0,
the raw metric is -I_2 and q=I_2. Intermediate modes restore nondegenerate
positive geometry, but not Lorentzian signature and not dynamical emergence.
Changing coherence in P still only multiplies this factorized kernel.

## Approximate first-derivative bound

On a closed finite support with invertible Hermitian A=Phi(x0), let

    E_mu = partial_mu Phi - s_mu A,
    R_mu = E_mu A,
    sigma = smallest singular value of A,
    C = Tr rho A^2 > 0.

The real slopes s_mu can be any proposed scalar-factor derivatives.
Projecting normalized operator derivatives perpendicular to A eliminates
s_mu A. Using ||E_mu|| <= ||R_mu||/sigma gives

    lambda_max(q) <= sum_mu ||R_mu||_op^2 / (sigma^2 C).

This follows from the norm of the derivative map and Cauchy-Schwarz; it
does not assume rho commutes with A or has full rank. It is a bound on
specified first-derivative residuals, NOT a derivative estimate inferred
from small sampled kernel-value errors.

Tests distinguish two regimes:

- A=I, derivatives 2I+epsilon X and -3I+epsilon Z, rho=I/2:
  q=epsilon^2 I; the bound is 2epsilon^2.
- A=diag(1,delta,delta), rho=I/3, with X,Z acting in the last two states:
  sum ||R_mu||^2=2delta^2 ->0, but q=2I/(1+2delta^2) ->2I.
  The inverse-sigma factor is necessary. This controls only the local
  first derivative at the anchor, not a fixed-size neighborhood: products
  of two derivative terms need not be small away from it.

The second example is a constructed conditioning control, not a dynamical
critical point or a state-count threshold. A singular large-system limit
must not be rejected using a bound whose constants diverge in that limit.

## Why propagator reconstruction is different

Saravani, Aslanbeigi and Kempf, arXiv:1510.02725, body SecII, Eq10,
SecIII and Appendix C were inspected: https://arxiv.org/pdf/1510.02725
Their reconstruction differentiates a negative power of the propagator
before taking the coincidence limit. It is not the raw normalized Gram
prescription. Their Lorentzian discussion uses the Feynman propagator;
their hard-cutoff calculations are Euclidean and explicitly leave the
Lorentzian cutoff problem open. This work reconstructs a supplied metric
from field propagation; it does not derive public records with spacetime.

Our symbolic check uses G=1/(4*pi^2*squared_interval) in D=4, away from
the null cone. Then -(1/(8*pi^2))*partial_x partial_y G^-1 returns the
Minkowski metric components. This illustrates a different functional,
not a calculation of its distributional i-epsilon limit. It prevents
overstating the smooth-Gram obstruction.

## Decision and verification

Twelve kernel-audit tests pass in 0.088s, including the original four.
No broad suite was rerun. The quantitative result is reproducible but its
priority is unestablished. No author contact or external publication.

Retain these tests as candidate admission checks. Do not build another
simulator around an arbitrary positive kernel, a supplied geometric probe,
or the dilation above. Noise versus retarded response/contact-term controls
already exist in RECEIVER_RESPONSE_BOUND.md and PHONON_RECORD_GATE.md.
The next physical calculation must explain both changes in propagation
organization and fragment-accessible records using the same admitted
unitary dynamics. A spectral softness or geometric order parameter alone
does not do that. The original goal remains active and unmet.
