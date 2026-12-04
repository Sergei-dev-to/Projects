# Excited Collective-State Selection Gate

Date: 2026-09-10. One bounded stage in the EXACT existing positive-square
`SquareHartreeModel`, not the native indefinite Hamiltonian.

## Result and decision

The sampled homogeneous excited-product family does NOT supply an
exponentially growing intersite correlation mode from which to develop a
pattern-selection calculation. The canonical g=0 result is analytic; the
g=.2 and .5 results are fixed-cutoff spectra with convergence checks.

This is a failed admission test for this particular instability route, not
a no-go for nonlinear selection, all excited states, or all positive-square
models. There is no endogenous record mechanism, derived geometry, or
novelty claim. No prepared graph transport was simulated.

An important control: a small oscillator cutoff produces an apparent g=0
instability which disappears as the cutoff grows. It must not be counted
as evidence for collective organization.

## Model and homogeneous stationary states

Keep the implemented Hartree energy

    e = U Tr(P) + lambda sum_i Q_ii^2 + g sum_i <q_i^4>
        + gamma ||Q-s P||_F^2.

The underlying finite-N model has full collective squares, including
same-flavor contractions. No flavor-excluded replacement is made here.
All numerical checks use U=lambda=s=1, gamma=.5, so the inherited cross
coefficient R=2 gamma s=1. This note does not estimate finite-N errors.

Begin with |phi>^tensor L, where |phi> is a parity-even stationary onsite
state. There is no neighbor graph, and all sites are identical. Its onsite
self-consistent generator is

    h0 = A p^2 + B q^2 + g q^4,
    A = U-2 gamma s (Q-sP),
    B = 2 lambda Q+2 gamma (Q-sP).

At g=0 take the scaled number state |n_r>, with even n and

    nu = n+1/2,  Q=nu*r,  P=nu/r,
    2 nu (lambda+gamma) r^4 - U r - 2 gamma nu s^2 = 0,
    Omega = 2 sqrt(A B),  A=B r^2>0.

The scalar equation has exactly one positive root: its derivative first
decreases then increases the polynomial, whose value at zero is negative.
Thus these are exact canonical stationary products. For n>0 the onsite
state is already non-Gaussian even when g=0: its fourth cumulant is
-(3/2)n(n+1)r^2. The added g term removes quadratic onsite dynamics.

For n=2 and the stated parameters:

    r=.8153959195655002, Q=2.0384897989137505,
    P=3.065995230062194, A=2.0275054311484437,
    B=3.0494741666790572, Omega=4.973057584661036.

At nonzero g, the code solves the two moment self-consistency equations
using the second eigenstate of the EVEN onsite parity block. This follows
the n=2 branch in the tested range, not all stationary excited solutions.
Both A and B remain positive. The complete onsite eigenvector is retained;
there is no Gaussian or bilocal wavefunction closure.

## Full pair-odd tangent block

Let D_ij=Q_ij-sP_ij and O_ij=q_i q_j-s p_i p_j. On a parity-even product,
distinct odd-odd site-pair sectors are orthogonal. A tangent in one such
sector changes neither onsite even moments nor another pair's D at first
order. The exact linearized flow is consequently the same independent
block for EACH of the L(L-1)/2 unordered pairs.

In the full odd onsite eigenbasis, let

    Delta_mk = E_m+E_k-2 E_phi,
    b_mk = <m,k|O_ij|phi,phi>,  eta=x+i y.

The chosen real parity eigenbasis makes b real, and the full tangent is

    dot x = Delta y,
    dot y = -(Delta+8 gamma b b^T) x.

The factor 8 includes the ordered-pair weight in the ORIGINAL model.
Tests compare this expression to the full wavefunction variational
equation, including derivatives of all self-consistent coefficients, and
to finite differences of that equation. This is not frozen propagation
misidentified as nonlinear response. The rotating-frame eigenvalue is
held fixed in the derivative.

For the canonical g=0 state, the nontrivial block has

    Delta = (-2 Omega,0,0,2 Omega),
    b = (u n, v sqrt[n(n+1)], v sqrt[n(n+1)], u(n+1)),
    u=(r+s/r)/2, v=(r-s/r)/2.

Its two nonzero squared frequencies are

    4 Omega^2,
    4 Omega^2+16 gamma Omega u^2(2n+1),

both positive. Other odd-odd oscillator basis states have no feedback
matrix element and evolve at their unperturbed real frequencies. For n=0
only the raising channel is present. The n=2 values are 98.92520696141862
and 306.2481377576332. No graph mode is exponentially amplified.

## Zero modes are not a stability theorem

For n>0 and v!=0 the real eight-dimensional active block has zero
eigenvalue of algebraic multiplicity four and geometric multiplicity
three: one length-two Jordan chain remains. It produces linear secular
state-vector drift. We therefore do NOT infer Lyapunov or nonlinear
stability from the absence of exponentially growing eigenvalues.

There is an exact nonlinear interpretation of its drift direction. In
adapted oscillator modes a_i, passive U(L) mixing of |n>^tensor L preserves

    <a_i^dagger a_j>=n delta_ij,  <a_i a_j>=0.

It therefore preserves Q, P and the self-consistent h0, as well as total
adapted number Ln. Every state on that orbit is another exact stationary
Hartree state, although its higher moments and entanglement can differ.
The relevant secular direction is tangent to this stationary orbit; it
does not grow a Q/P graph at first order. This is not a gauge equivalence
when the microscopic site algebras are held fixed.

The helper checks a two-site passive orbit in a finite adapted-number
basis containing its ENTIRE support and all levels required by fourth
moments. This canonical algebra check is separate from the standard-basis
oscillator-cutoff calculations below.

An additional exact identity makes the limitation explicit. With rho0 the
stationary reference, for any normalized comparison state rho,

    e(rho)-e(rho0) = Tr[h0 (rho-rho0)]
        + lambda sum_i (delta Q_ii)^2 + gamma ||delta Q-s delta P||_F^2.

At g=0, restricting the comparison to the SAME total adapted-number shell
makes the first term zero. This gives a nonnegative constrained energy
difference, not full nonlinear stability: general perturbations leave that
shell, and that shell is not claimed dynamically invariant for every state.

## Regulator and non-Gaussian controls

All rows use n=2 and the same bare parameters stated above. d is the
standard onsite oscillator cutoff. Spectra include ALL odd-odd onsite
eigenstate pairs, not only the nearest levels.

| g | d | Maximum growth rate | Minimum squared-frequency real part |
|---:|---:|---:|---:|
| 0 | 10 | .0537957 | -.00289398 |
| 0 | 14 | .000782958 | -6.13023e-7 |
| 0 | 20 | 1.78941e-6 | -3.20200e-12 |
| 0 | 28 | 0 | 1.32837e-12 |
| .2 | 14 | 0 | .1050207794 |
| .2 | 20 | 0 | .1050725112 |
| .2 | 28 | 0 | .1050726551 |
| .5 | 14 | 0 | .4299601523 |
| .5 | 20 | 0 | .4323953675 |
| .5 | 28 | 0 | .4324225912 |

Near a zero Jordan block, small truncation or numerical errors can produce
square-root-sized eigenvalue splitting. The analytic g=0 answer settles
that case; the small-cutoff growing root is not a continuum instability.
The g>0 spectra in this sample instead lift the zero modes to nonzero
oscillatory frequencies. This is numerical evidence for these regulated
branches, not a theorem covering all positive g or cutoff removal.

At d=28, moment self-consistency residuals are below 1.4e-14, onsite
eigenvector residuals below 5.7e-14, and probability in the top two levels
is below 1.8e-11 across the three g values. The JSON includes low-cutoff
tails and all unrounded results. Tail smallness alone is not a spectral
error certificate; no interval arithmetic or uniform regulator theorem
was used.

## Relation to the aspiration

The proposed opening was spontaneous organization from a nongeometric
homogeneous excited state. No exponentially growing correlation mode
appeared in this bounded test, so no unstable-mode saturation or graph
pattern scan is justified by its results.

Even a growing mode would not select a graph at linear order here: every
site pair has the same tangent block. Nonlinear competition would have to
distinguish dense, disconnected and extended organizations. It has NOT
been calculated or inferred from permutation symmetry.

The surviving distinctions are:

- This tests one excited-state onset route, not the known product minimum.
- Canonical zero-mode drift is not growing covariance geometry.
- Non-Gaussian onsite dynamics was retained in the tested tangent blocks.
- Other stationary branches, finite-amplitude organization and nonlinear
  resonances remain untested, not established candidates.
- There is no record formation, geometric phase, finite-N selection law,
  autonomous-cluster selection, or gravity result.

Stop this stage here. Further work requires a specifically motivated
branch or finite-amplitude mechanism; increasing random samples or drawing
graphs from neutral eigenvectors would not address the original goal.

## Reproduce

    python collective_selection_gate.py --output collective_selection_gate_results.json
    python -m unittest test_collective_selection_gate

Eleven focused tests cover stationarity, full variational derivatives,
pair-sector decomposition on all three edges of a three-site system,
canonical frequencies/Jordan multiplicities, the exact stationary orbit,
parameter guards and regulator controls. No shared model file was changed.
