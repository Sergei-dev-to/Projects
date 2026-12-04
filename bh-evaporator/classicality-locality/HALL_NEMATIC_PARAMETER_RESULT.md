# Split-zero parameter is not the nematic tensor

Date: 2026-09-07. Exact finite-particle audit; no thermodynamic or novelty claim.

## Source question

[Pu et al., 2401.17352v3](https://arxiv.org/html/2401.17352v3)
use a bosonic split-zero Laughlin trial state and fit its zero separation
alpha to a square-root onset in Fig.4(a). Their main text associates this
with mean-field behavior. The same paper provides independent spectral
evidence for a nematic critical point and studies geometric quenches in
Supplement SIII. Those results are not challenged by the calculation below.
The source's extrapolated energy uses substantially larger systems than ours.

The issue is whether alpha itself can be treated as the spin-two order
parameter. A critical exponent depends on the observable, not just a
convenient coordinate on a variational family.

## Exact finite-N selection rule (our derivation)

In magnetic-length units, include the rotationally invariant Gaussian and
write the bosonic polynomial as

    Psi(alpha) = product_(i<j) [(z_i-z_j)^2-alpha^2]
               = sum_k lambda^k P_k(z),  lambda=alpha^2.

P_k has total angular momentum N(N-1)-2k. Different k are orthogonal.
For any rotationally invariant Hamiltonian on this finite planar family,

    E(alpha) = [sum_k h_k |alpha|^(4k)]
               / [sum_k n_k |alpha|^(4k)].

Here n_k is the positive sector norm and h_k its energy numerator.
Consequently the regular finite-N small-alpha expansion contains alpha^4,
alpha^8, etc., but not alpha^2 or alpha^6. A rotationally invariant radial
confinement or background changes h_k, not this selection rule.

Under spatial rotation lambda transforms with spin two. A spin-two
observable can connect adjacent k sectors and generically starts at
lambda (or its conjugate), not alpha. Its actual microscopic coefficient
must still be checked; symmetry alone does not ensure it is nonzero.

For a regular Landau onset with a linearly crossing alpha^4 coefficient
and a positive alpha^8 coefficient, minimization gives

    |lambda_*| proportional to |control-control_c|^(1/2),
    |alpha_*|  proportional to |control-control_c|^(1/4).

These are variational-coordinate exponents, not new critical exponents.
Nonuniform thermodynamic limits or a different definition of plotted alpha
could change the comparison. A fit over a finite interval need not reveal
the asymptotic behavior. We have not resolved these possibilities in the
published data and have not contacted the authors.

## Reproducible finite example

`hall_nematic_parameter.py` uses exact SymPy polynomial integration for
N=2,3,4. It rotates the first particle pair into orthonormal relative and
center coordinates. Bose symmetry gives the full pair energy from that
pair's relative-angular-momentum weights. There is no orbital partition,
Monte Carlo fitting of energies, or assumed environment.

Use planar Coulomb pseudopotentials

    V_m = Gamma(m+1/2)/(2 m!) + delta*1_(m=0).

No neutralizing background or confinement is included in this illustrative
finite example. It does NOT reproduce the source's bulk transition scale.
Let x=|alpha|^4. For N=3 the exact norm polynomial is

    Z(x)=101376 + 5184*x + 144*x^2 + x^3.

The coefficient of x in E(x)-E(0) is

    81*delta/1408 + 26649*sqrt(pi)/1441792.

It vanishes at delta_c=-329*sqrt(pi)/1024=-0.56947003608.
At that value the exact entire energy difference is

    E(x)-E(0) = 9*sqrt(pi)*x^2*(37*x+7056)/(8192*Z(x)).

This is positive for every x>0. Its x^2 coefficient is positive, so the
small new minimum just below delta_c is a genuine onset within this
variational family, not an arbitrary stationary-point fit. This is not
spontaneous symmetry breaking in a finite exact quantum ground state.

Minimizing at delta_c-delta = 1e-5,1e-6,1e-7,1e-8 gives

    alpha = .214639539, .120698340, .067873533, .038168085
    fitted alpha exponent  = .250002891
    fitted lambda exponent = .500005781.

N=2 supplies a useful negative control: its crossing makes the entire
variational energy flat, with no stabilizing alpha^8 term. Thus a zero
quadratic coefficient in lambda alone does not establish an ordered phase.

Verification: `python -m unittest test_hall_nematic_parameter -v`:
9 tests pass in 2.807 s. `python hall_nematic_parameter.py` reproduces the
coefficients and numerical slopes. Full repository suite not rerun.

## Relevance and limit

Before searching for a public/private transition scale, use an actual
observable rather than a nonlinear trial-state parameter. This audit
protects that comparison; it does not supply public records, a horizon,
emergent locality, or a common origin of classicality and gravity.
Limited searches for discussion of this exponent did not establish
priority. The polynomial selection rule is standard symmetry mathematics.

Next: continue the operational gate in `HALL_GEOMETRY_RECORD_GATE.md`.
Do not expand this into a finite-N exponent sweep as a substitute for
the user's common-mechanism aspiration.
