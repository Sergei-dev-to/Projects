# Gaussian time derivatives and the cold-BMN direction decision

Date: 2026-09-07. Status: bounded matching check completed; common-emergence
candidate retired as the main direction. No original mechanism established.

Code: `bmn_time_derivative_audit.py`; eight focused tests pass.
Full verification: 732 tests in 368.862 s, all pass.
Predecessor: `BMN_FINITE_SOURCE_OPERATOR_GATE.md`.

## What was calculated

Use the complex-boson determinant normalization W = Tr sqrt(B), with the
boson, ghost and fermion weights inherited from the full mass operators.
The Euclidean two-frequency bubble is

    I_ij(k) = (omega_i+omega_j) /
              [2 omega_i omega_j ((omega_i+omega_j)^2+k^2)].

Expanding -Tr(G deltaB G deltaB)/2 to second order in external frequency
gives

    W_2,E = sum_ij dotB_ij dotB_ji /
                    [4 omega_i omega_j (omega_i+omega_j)^3].

For a scalar this is dotB^2/(32 B^(5/2)). The Lorentz continuation of the
time derivatives supplies a minus sign in addition to continuing the
velocity entries of B. Continued matrices need not be Hermitian: transform
with the inverse eigenvector matrix, and retain C_ij C_ji, not |C_ij|^2.
Eigenvector motion is physical here. For B=diag(4,9) and off-diagonal
dotB_12=dotB_21=5, this functional is 1/60 although both eigenvalue
derivatives vanish. Independent numerical bubble integration checks its
normalization.

## Reduced blocks

Set R=mu=M11=1 and D=r^2+n^2/36. For planar position, velocity and actual
acceleration, dotD=2 x.v. The mixed boson block, of weight n, is

    [D-1/36, 2i v4, 2i v5]
    [2i v4,   D,       0 ]
    [2i v5,   0,       D ].

Its derivative contains acceleration, not just the derivative of speed.
A fixed similarity diag(i,1,1) relates it to the general Lorentz block.
The remaining scalar squared masses and weights are

    D+n/18+1/36 : n+2       D-n/18+1/36 : n-2
    D-1/36      : -n        D           : 4n.

The last weight is 4n, since the mixed block supplies the extra D mode.
For sigma=+1,-1 the fermion block is

    (D+sigma*n/36+1/144) I + i(v4 sigma_x+v5 sigma_y),

with weight -2(n+sigma). Full-matrix mass sums and derivative terms agree
with these blocks at ranks 1,2,3 and generic planar data. Rotation
invariance is also tested. Formal negative rank-one multiplicities cancel
the corresponding spurious mode; they are not negative physical species.

## Exact finite-extent cancellation

Writing B=D I+Delta, the bivariate derivative-kernel coefficients are

    c_pq = (3/16) binomial(-5/2,p+q) (p+1)(q+1) /
                    [(p+q+1)(p+q+2)(p+q+3)].

They follow from (3/16) integral_0^1 dt t(1-t)
[t B_i+(1-t) B_j]^(-5/2). Summing at fixed p+q reproduces the scalar
coefficient binomial(-5/2,p+q)/32.

Scale r=n*rho and v=n*q. The exact n^-4 coefficient is extracted from
weighted trace polynomials, not fitted. For an on-shell planar oscillator
with co-rotating amplitude n*p and counter-rotating amplitude n*delta,
acceleration=-x/36. Angular averaging its delta^2 coefficient gives

    C_2,delta^2 = -1890 p^2 (117p^2+1)/(36p^2+1)^(11/2).

This exactly cancels the positive instantaneous coefficient in the
predecessor note, at every fixed finite p in the formal large-rank
expansion. At p=5/3, ranks 20,40,80 recover fractions
0.9996765912, 0.9999191377, 0.9999797838 of the asymptotic cancellation.
Explicit finite-step halving controls numerical differentiation.

Changing the eigenvectors is essential to this check. Substituting the
instantaneous eigenvalues into a collection of scalar derivative terms
would not calculate the same determinant.

## Which derivative orders matter

Independent velocities at three times give exact weighted identities

    STr I = STr Delta(t) = 0,
    STr Delta(t1) Delta(t2) = n/96,
    [n^4] STr Delta(t1) Delta(t2) Delta(t3) = 0.

With fixed rescaled shape and time scale, D is O(n^2), Delta is O(n).
For 2k time derivatives and m Delta insertions, the scalar denominator
and frequency integration give n^(1-2m-2k) times the weighted trace.
The identities remove the dangerous m=0,1 pieces and suppress m=2,3;
for m>=4 the trace is at most O(n^(m+1)). Thus four or more derivatives
start at n^-6, not n^-4. Two derivatives exhaust the formal n^-4
derivative correction.

This is asymptotic power counting, NOT a uniform real-time remainder or
a convergence theorem. Circular n^-6 artifacts require other terms too.
No n^-6 coefficient sweep is authorized by this result.

## Meaning and limits

The comparison is with established orbital cancellation in
[0409045](https://arxiv.org/abs/hep-th/0409045), and the mass-spectrum
construction and instantaneous approximation in
[0409264](https://arxiv.org/abs/hep-th/0409264). The finite-extent
coefficient check is reproducible work here; its research priority is
unestablished. Restoring a known cancellation is not a new interaction.

No receiver coefficients were changed. No full matrix channel, dressed
observable matching, higher-loop error, or control over the previously
required interval of order 10^30 was established. The prior effective
receiver bounds retain their conditional status.

## Direction decision

Retain the cold-BMN calculations as a compatibility and approximation
benchmark. Retire them as the main common-emergence candidate: the source
geometry and its gap were prepared before readout, and joint probe
distinguishability did not establish redundant public records. None of
the completed calculations makes the formation or validity of geometric
locality depend on native record production.

This is not a no-go for matrix models. Reopening requires a specific
microscopic state/dynamics in which geometric organization itself changes,
with a quantitatively linked record channel and a nontrivial control.
More precise sensing of the existing source does not meet that condition.
The next literature disposition is in `MEMORY_BURDEN_ACCESS_GATE.md`.
