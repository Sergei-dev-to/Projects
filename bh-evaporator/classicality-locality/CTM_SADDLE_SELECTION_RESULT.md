# Flat phase and singular fluctuation weights in the circle saddle family

Status: analytic and numerical prerequisite result, not an original common
mechanism, physical probability distribution, or classical record model.

CURRENT DECISION: the bounded continuation below is complete as a local
approximation test. This CTM realization is PARKED, not disproved. The
required physical selection, clock and unitary record sector remain missing.

## Analytic null direction

For the cutoff-2 orbit, remove its positive component amplitudes to obtain
x(theta)=(1,cos theta,sin theta,cos 2theta,sin 2theta). The cubic

    D(x)=x0^3-2*x0*(x1^2+x2^2)-x0*(x3^2+x4^2)
         +2*(x1^2-x2^2)*x3+4*x1*x2*x4

is the determinant of the Hermitian Toeplitz matrix with first column
(x0,x1+i*x2,x3+i*x4). On the orbit this matrix has rank one, so all its
cofactors vanish and grad D=0. Rescale back by the component amplitudes and
write D=W_abc x_a x_b x_c. Then W(v,v)=0. The implementation normalizes W
in the Frobenius norm and agrees, up to sign, with the previous SVD vector.

An exact rational parametrization of the circle gives a 45-by-35 integer
matrix for all coefficients of W(v,v). Its rank is 34. Thus the previously
numerical one-dimensional freedom is now established exactly at cutoff 2,
not just observed at sampled angles.

This determinant mechanism belongs to classical algebraic geometry, not a
new tensor-decomposition theorem. [Raicu,1011.1564](https://arxiv.org/abs/1011.1564),
introduction read, describes the rational quartic and its cubic secant
determinant. The phase application below makes no priority claim.

## Phase does not select the conjugate tensor

Use the real integration phase in
[2104.11845 Section 2](https://arxiv.org/html/2104.11845):

    S=-P:Q + sum_i [P:phi_i^3-k*|phi_i|^2*tilde_i+tilde_i^3].

For the fixed decomposition Q=sum phi_i^3, the P-dependent terms cancel
identically. Because W(phi_i,phi_i)=0, replacing P by P+tW retains all
saddle equations, not only the action value. With the normalization k=3,
Lambda=4 and equal positive replica weights used in the tests, S=-2 for
every t. Therefore this leading saddle phase cannot distinguish this family.
This does not imply the full integral weights all t equally.

## Why a Gaussian prefactor comparison is insufficient

We differentiated S in orthonormal symmetric P coordinates, the 14 five-
component phi vectors and 14 tilde variables. The real Hessian is 119-by-119.
Its P-W direction is exactly null. Other zero modes must also be treated.

| t in P+tW | Hessian nullity | Signature of nonzero eigenvalues |
| --- | --- | --- |
| -3 | 16 | 21 |
| 0 | 28 | 5 |
| 1 | 16 | -7 |

The numerical ranks are stable across relative thresholds 1e-8 to 1e-12.
Random directional second differences of the full action independently check
the Hessian quadratic form. A changing nullity means the same nondegenerate
Gaussian approximation cannot be used across the family. In particular,
pseudodeterminants at t=0 and t=1 have different numbers of factors; their
ratio is not a probability ratio. Even within one stratum, a physical answer
needs its induced integration measure, phase/signature, contour and zero-mode
integration. No full stationary-phase measure is asserted here.

The additional nullity at t=0 is consistent with its enlarged P symmetry,
but a complete analytic classification of all zero modes has not been done.
It does not establish dominance of the nonlocal branch.

## The regulator is not a physical selection rule

[2109.09896 Section 2](https://arxiv.org/html/2109.09896) introduces
exp(-|P|^2/(4*lambda_reg)); the finite smearing changes the wavefunction.
On our fixed slice, with |W|=1, its amplitude factor is

    const*exp(-(t-t_center)^2/(4*lambda_reg)),
    t_center=-P:W=4.028326688387432.

Its amplitude width sqrt(2*lambda_reg) grows in the removal limit. This
elementary slice calculation is NOT a Born distribution or the marginal
of the full oscillatory integral. At finite regulator, the original real
saddles need not remain saddles of the complex regulated exponent.

## Decision and bounded continuation

The circle saddle constraints and leading phase do not determine a unique
local deformation structure. Nor can the prefactor or regulator be turned
into a selection rule with the calculations available so far. This is a
specific obstruction to our proposed shortcut from CTM's geometric phase
to a public classical spacetime, not a refutation of CTM.

The only further CTM step presently justified is to identify the zero modes
and derive the leading coupled normal form at t=0, including the t-dependent
terms lifting its extra modes. Check whether the source supplies a physical
measure/contour interpretation sufficient to compare contributions. Do not
produce more pseudodeterminant sweeps or optimize one causal probe pair.

If that step cannot supply a controlled selection calculation, park this CTM
realization and return to the closest previously audited unitary models with
physical matter, comparing their missing common-origin requirements. Do not
rename indefinite saddle work as emergent records. Even successful selection
here would leave the physical clock, matter and records requirements unmet.

## Verification

    python ctm_saddle_selection.py
    python -m unittest test_ctm_saddle_selection

Seven tests: exact nullity, analytic/SVD agreement, flat action, independently
checked Hessian, null vector, rank changes, and regulator slice identity.
66 combined focused tests passed in 3.140s. Full historical suite not rerun.

## Bounded normal-form follow-through

Let Z span the 28-dimensional kernel of the base real phase Hessian and
H1=dH/dt for P+tW. The projected form Z^T H1 Z has twelve negative
eigenvalues and sixteen zeros. The nonzero slopes range from -0.714405071
to -0.228222552. Nearby eigenvalues follow t times these slopes on both
sides of zero. This identifies the first-order lifting subspace, not a
complete classification of the sixteen persistent zero modes.

For its coordinates z and the normalized W coordinate t, the leading
coupling is t*z^T*K*z/2, with K negative definite. Tests of the exact
cubic/quartic directional coefficients find no pure-z cubic or quartic
term on this selected straight subspace, while the mixed cubic agrees
with K. Couplings to the remaining modes are not thereby eliminated.

If one integrates these twelve modes as independent oscillatory Gaussians
at fixed t, the formal amplitude scales as |t|^(-6). This is the singular
operation we must not use for saddle selection. Keeping the restricted
homogeneous soft integral together and Gaussian-regulating t instead gives,
after rescaling z to absorb K, a radial factor proportional to

    sqrt(lambda_reg)*integral_0^infinity r^11 exp(-lambda_reg*r^4) dr
      = Gamma(3)/4 * lambda_reg^(-5/2).

Constants depend on normalization and K. Quadrature verifies this identity.
It is NOT a derived scaling of the full CTM wavefunction: the other zero
modes, induced measure, nonzero-mode elimination, contours, and joint
large-size/regulator limits are absent. The result only demonstrates why
the formal |t|^(-6) singularity is not by itself evidence of dominance.

The source's Section 7 discussion of time and Section 2 regulator caveats
have been reread. They do not provide the missing physical construction.
Stop this realization here rather than substituting a regulator-defined
distribution for emergent classical records. Four more tests pass;
70 combined focused tests passed in 8.217s. Full suite not rerun.
