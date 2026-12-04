# Fuzzy-sphere stability is not a receiver gap closure

2026-09-07. Verified admission calculation; no original common-origin
mechanism established. This continues MATRIX_SOURCE_RESPONSE_RESULT.md.

## Source scope

[Kawahara, Nishimura, Takeuchi, 0704.3183v2](https://arxiv.org/html/0704.3183)
provides the flux-only three-matrix model and leading-large-N equilibrium
effective action used here. Sections2,3.1,3.3-7 were read; Section3.2 was
inspected, not independently reproduced. Its phase discussion includes
hysteresis and identifies the calculated curve as the lower critical point.
Thus we use a local stability boundary, not an asserted unique coexistence
curve. Background flux and time are inputs. No real-time record channel
is constructed in that work. Its footnote6 omits an off-shell quadratic
term from the displayed determinant; we retain it in the finite-N Hessian.
The thermodynamic expression is used only in its stated large-N regime.

[Jatkar et al., hep-th/0110172v2](https://arxiv.org/html/hep-th/0110172)
Section3.1 already separates gauge zero modes and physical multipole modes
around the irreducible sphere. Our on-shell spectrum is a reproduction of
that known result. The HTML around Eq3.5 has internally inconsistent
frequency/multiplicity notation; the tables, adjoint Laplacian and following
explanation agree with the direct calculation below. We do not claim
priority for the off-shell continuation either.

## Independent finite-N calculation

Use three traceless Hermitian matrices and potential

    V = tr[-(1/4) sum_ij [X_i,X_j]^2
           +(2 i alpha/3) sum_ijk epsilon_ijk X_i X_j X_k].

The action has common factor N in potential and kinetic terms. No BMN
mass term is present. Put X_i=kappa L_i+A_i and define D_i=[L_i, .].
Direct differentiation gives

    G_i = [X_j,[X_j,X_i]] + i alpha epsilon_ijk [X_j,X_k],
    G_i(kappa L) = 2 kappa^2 (kappa-alpha) L_i,
    (K A)_i = kappa^2(D^2 A_i-D_i D_j A_j)
              +2 i kappa(alpha-kappa) epsilon_ijk D_j A_k.

On the real Hermitian tangent space, remove gauge directions i[T,kappa L_i].
Their orthogonal complement obeys D_i A_i=0, as does the linearized Gauss
constraint on physical momenta. It has 2(N^2-1) coordinates. Angular momentum
addition, checked against explicit matrices for N=2,3,4, gives

    lambda_(l,+) = kappa*l*[kappa*(l-1)+2*alpha], degeneracy 2*l+3,
    lambda_(l,-) = kappa*(l+1)*[kappa*(l+2)-2*alpha], degeneracy 2*l-1,
    l=1,...,N-1.

At kappa=alpha these combine to alpha^2*l*(l+1), multiplicity 2*(2*l+1).
All N^2-1 longitudinal eigenvalues vanish on shell. Off shell they equal
2*kappa*(kappa-alpha); this is not gauge-symmetry breaking. Along a curved
gauge orbit, A.K.A + G.orbit_acceleration = 0. Both this identity and exact
finite rotations are tested.

The radial mode A_i proportional to L_i is l=1,j=0. Restoring the action
normalization, its mass and bare potential are

    M_kappa = N^2*(N^2-1)/4,
    U(kappa) = M_kappa*[kappa^4/2-2*alpha*kappa^3/3],
    lambda_rad = U''/M_kappa = 2*kappa*(3*kappa-2*alpha).

At kappa=2*alpha/3 only this mode is soft. The minimum nonradial eigenvalue
is 4*alpha^2/3, not zero. For 2/3 <= kappa/alpha <= 3/4 it is 2*kappa*alpha.

These are bare Cartesian-slice curvatures and a linearized constraint
reduction. They are not the quantum-corrected excitation spectrum or a
full nonlinear reduced Hamiltonian. A stationary off-shell background
requires a holding source; a moving radius requires the corresponding
kinetic/constraint terms. Holding tr(X^2) rather than a slice coordinate
also changes second-order conditional constructions. Do not ignore these
qualifications when defining receiver subsystems.

## Compare the equilibrium boundary

All quantities in this subsection are the paper's SCALED variables, with
tildes suppressed: kappa=N^(1/3)*kappa_original and T=N^(-2/3)*T_original.
We evaluate the real integral form of its thermal function, avoiding
complex polylogarithm branches:

    Phi(x) = 4 integral_0^1 u*log[sinh(x*u/2)] du,
    F = kappa^4/8-alpha*kappa^3/6 + T*Phi(kappa/T).

Write s=partial_kappa(T Phi), c=partial_kappa^2(T Phi). Then

    s = 2 integral_0^1 u^2*coth(kappa*u/(2T)) du,
    c = -(1/T) integral_0^1 u^3*csch(kappa*u/(2T))^2 du.

At zero T, s=2/3 and c=0. In particular the zero-temperature linear term
is 2*kappa/3, NOT kappa/3. The integral fixes this normalization directly.
The local minimum disappears where

    alpha = kappa + 2*s/kappa^2,
    kappa^2/2 - 2*s/kappa + c = 0.

Since 0 <= -kappa*c <= s (use z*csch(z)^2 <= coth(z)), these imply

    4*s <= kappa^3 <= 6*s,
    2/3 <= kappa/alpha <= 3/4.

The zero-T limit is alpha_c=9^(1/3), kappa_c=2*alpha_c/3. The high-T limit
is alpha_c=(1024*T/27)^(1/4), kappa_c=3*alpha_c/4. Numerical quadrature and
root finding recover both independently of the displayed asymptotic values.

| Scaled T | kappa/alpha | Bare radial curvature | Minimum nonradial curvature |
| ---: | ---: | ---: | ---: |
| 0 | 0.66666667 | 0 | 5.76899828 |
| 0.1 | 0.66842649 | 0.03064659 | 5.80487223 |
| 1 | 0.73401673 | 1.95507108 | 9.67616493 |
| 10 | 0.74943171 | 7.26419535 | 29.25629558 |

The effective radial curvature is zero in every row. Bare radial curvature
is positive at nonzero T, balanced by negative thermal curvature. Nonradial
bare modes stay positive throughout this boundary in coupling units. This
does NOT assert a uniform unscaled large-N gap: physical low-l frequencies
scale as N^(-1/3) at fixed scaled parameters on either side of the boundary.

The omitted spin-dependent Hessian term is relatively O(1/l) at high l
for fixed alpha/kappa. Its small relative size is compatible with leading
large-N thermodynamics, but does not justify dropping it in low-l physical
mode calculations. We have not derived the full finite-N off-shell quantum
effective action, particularly near its radial zero mode. No source error
is claimed based on comparing different approximations.

## Consequence and next test

This candidate does not automatically identify the geometric branch loss
with a gap closure of nonradial receiver modes. A finite equilibrium
susceptibility of each such mode does not imply a public record, and a
soft collective radius is not itself an environment recording that radius.
This is a useful exclusion of one shortcut, not a no-go for common origin.

NEXT: derive the radial-force operator and its real-time spectral/noise
kernel from these physical modes. Ask whether modes responsible for the
equilibrium radius shift actually have low-frequency channels able to
decohere and record slow radial histories. Separate static zero-point
forces, thermal occupation noise, reversible phase encoding and exported
records. The quadratic bath can fail to have a relaxation continuum even
when its determinant shifts the stability boundary. Audit this against
the existing influence-functional/critical-decoherence literature before
promoting any claim. Do not add an arbitrary Ohmic bath or external meters.

A nearby primary lead was inspected:
[Trinchero and Scholtz, 2212.01449v2](https://arxiv.org/html/2212.01449),
SectionsII.4-II.6 and conclusion. Their position measurements probe the
left-action sector of a fixed noncommutative state space; the unprobed
right sector supplies an internal environment interpretation. This is
relevant to access restrictions but does not derive the coordinate algebra
or its geometric transition. The interference and many-particle derivations
have NOT been fully read; no further conclusion is drawn from the abstract.
Do not open a second implementation merely because its title sounds close.

## Reproduction

    python fuzzy_sphere_physical_modes.py
    python -m unittest test_fuzzy_sphere_physical_modes -v

Seven tests pass in0.847s: direct potential and gradient finite differences,
independent analytic Hessian, radial normalization, Gauss dimension and
spectra, gauge-orbit cancellation, thermal derivatives and boundary limits.
The first run exposed an invalid NumPy ellipsis reduction in the inner
product helper. Replaced it with explicit trace-product summation; no
analytic expectation changed. Full suite not rerun. Goal active/unmet.
