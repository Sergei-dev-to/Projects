# Conditional dilaton-response stability

Date: 2026-09-07. Status: checked reduced-equation result; not a full IKKT
stability theorem, a record mechanism, or established research priority.

## Question and source boundary

[Manta and Steinacker, 2509.24753v2](https://arxiv.org/html/2509.24753v2)
give a late-time background equation with an unspecified loop response
F(rho), a rapidly rotating internal-space approximation, and a dilaton
definition (Eqs. 3.35-3.37, 3.53, 5.14). Sections 3.1-3.3, 4.2, 5.1-5.2
and the outlook were read. This note asks what stability information that
partially specified equation actually contains.

The geometry and its representation are already selected. Neither the
background ansatz nor this calculation produces public records.

## Reduction

Keep the leading late-time equation, omit the explicitly decaying internal
backreaction term and O(g^4), and slave the internal radius to its rotating
minimum. With A = alpha^2 this defines the conditional closure

    A'' + 5 A' + 6 A = K F(rho) exp(-2 tau) A^(-1/3),
    rho^2 = c (1 + epsilon) exp(3 tau) A^2,
    epsilon = A'/(2 A),

where K > 0 contains the coupling and conserved angular momentum; c > 0
absorbs the constant from sinh(tau)^3. Primes here mean d/dtau, NOT the
paper's x4 derivative. Fast radial oscillations, other geometric modes,
matter, memory effects and loop corrections to radial dynamics are absent.

Set A = B exp(-3 tau/2). Direct differentiation gives

    B'' + 2 B' + (3/4) B = K F(rho) B^(-1/3),
    rho^2 = c (B^2/4 + B B'/2).

For a constant B_star > 0 to exist, its amplitude must solve

    K F(rho_star) = (3/4) B_star^(4/3),
    rho_star = sqrt(c) B_star/2.

In particular F(rho_star) must be positive. Matching time exponents alone
does not establish this root or uniqueness of its amplitude.

Normalize b = B/B_star, and f(r) = F(rho_star r)/F(rho_star). The equation is

    b'' + 2 b' + (3/4) b = (3/4) b^(-1/3) f(sqrt(b^2 + 2 b b')).

The response of the (1 + epsilon) factor in rho is retained. Freezing it
would change the linearized damping, so it cannot be dropped in this test.
The local coordinate/dilaton domain requires b > 0 and b'/b > -1/2.

## Stability result

Let p = d log F / d log rho at the positive fixed point, and write b = 1+x.
To first order rho/rho_star = 1+x+x', yielding

    x'' + (2 - 3p/4) x' + (1 - 3p/4) x = 0,
    (d/dtau + 1)(d/dtau + 1 - 3p/4)x = 0.

The two characteristic exponents are therefore

    lambda_1 = -1,    lambda_2 = 3p/4 - 1.

Consequences WITHIN this closure:

- p < 4/3: local asymptotic stability of the positive fixed point.
- p > 4/3: a growing homogeneous perturbation.
- p = 4/3: marginal at linear order; nonlinear terms decide unless the
  response is exactly a power law. For f(r)=r^(4/3), every constant b is
  an equilibrium and there is no unique selected dilaton amplitude.
- p = 0: a repeated eigenvalue, with the usual possible tau exp(-tau)
  solution; it still decays.

The lambda_1 eigenmode leaves rho unchanged at first order since x+x'=0.
No assertion that it is a gauge mode is needed. At the background scaling,
physical cosmic time grows as exp(3 tau/4), so the other perturbation
scales as t^(p-4/3). This is an attractor exponent, NOT a universal
classicality threshold, state count, or Planck-mass prediction.

There is also a scaling loophole worth stating precisely. If F(rho) is a
power law rho^p, comparing the two time exponents for alpha ~ exp(epsilon tau)
gives

    (3 + 4 epsilon) (2/3 - p/2) = 0.

For p=4/3, matching powers does not fix epsilon. This does NOT establish
solutions for every epsilon, nor evade the separate joint requirements
of late-time weak coupling and a maintained UV/IR hierarchy. Those extra
requirements may still single out epsilon=-3/4. It does establish that
exponent matching with unspecified F is insufficient by itself.

## Verification

`ikkt_dilaton_response.py` integrates the normalized power-law closure in
variables h=log(b), v=h'. Five tests in `test_ikkt_dilaton_response.py`:

1. Symbolic change of variables in the original A equation and dilaton.
2. Independent symbolic linearization using b and b', not h and v.
3. Central-difference nonlinear Jacobian and eigenvalue comparison.
4. Small-amplitude nonlinear evolution and the critical equilibrium family.
5. Scaling identity and invalid-domain rejection.

At tau=4, initial h=1e-5 along the lambda_2 mode gives h(t)/h(0):

| p | Nonlinear ratio | Linear prediction |
|---|---:|---:|
| 0 | 0.01831545 | 0.01831564 |
| 1 | 0.36787961 | 0.36787944 |
| 4/3 | 1 | 1 |
| 2 | 7.38924256 | 7.38905610 |

The code is not intended to continue trajectories through epsilon=-1.
These tests validate the stated closure, not its omitted matrix physics.

## Does the cited loop work close the question?

[Steinacker and Tran, 2405.09804](https://arxiv.org/html/2405.09804),
Section 6.3, Eq. 6.28, is a normalized nonabelian gauge-field mass, not
the homogeneous background variation F. Section 7's displayed potential
expressions have additional internal/background-scale dependence. It is
not justified to insert the mass's rho power into the result above.
Relevant passages were read, not the full paper.

[Steinacker, 2601.08031v1](https://arxiv.org/html/2601.08031v1),
Sections 2.5, 3.3 and the discussion, retains an unresolved vacuum-energy
dependence and uses additional approximations for the cosmic background.
It does not supply the matched response used here. Its fluctuation
stability discussion is adjacent prior work, not something this test
supersedes. Other sections have not been fully audited.

Thus a positive fixed-point response AND its derivative are required
before a stable background can be claimed from this closure. Even those
would not establish records: a mean response is not a fragment-resolved
physical state or a noise/readout channel. No general IKKT instability is
claimed and no novelty claim is made from targeted searching.

Decision: retain this analytic check; do not add arbitrary F sweeps or
invent a bath to turn this into a common-emergence result. Move the main
investigation to explicit unitary dynamics with a known collective
spacetime map. See `C1_FOLD_ACCESS_PROGRAM.md`.
