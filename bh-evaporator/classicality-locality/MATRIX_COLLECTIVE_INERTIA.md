# More information does not automatically yield a slow geometry

Date: 2026-09-06. A8: an analytic self-consistency test, not a novelty claim.

## What is being tested

Can many fast degrees of freedom both encode a common coordinate and supply
enough induced inertia to make it a stable, slowly varying geometric variable?
This is closer to the original aspiration than adding a large external M.

Take D independent real vacuum oscillators with omega=g*r, with hbar=1.
This models multiplying the conditional Gaussian modes, not a solved large-N
interacting matrix system. From the already checked A1 spectral formulas:

    E0(r) = D*g*r/2
    |F0| = D*g/2
    QFI(r) = D/(2*r^2)
    delta_M(r) = D/(8*g*r^3).

The squared vacuum fidelity between r0 and r1 is

    F(r0,r1) = [2*sqrt(r0*r1)/(r0+r1)]^D.

Thus conditional distinguishability improves with D. Fragment accessibility
and persistence are further requirements; this formula alone is not a count
of public records. A2 provides a separate gauge-invariant single-fragment
readout, but no autonomous record-production result is assumed here.

## Self-consistency calculation

Use the leading effective action

    L_eff = (M0+delta_M(r))*rdot^2/2 - E0(r),

and release r from rest at r0. Energy conservation, including the
position-dependent mass, gives

    rdot^2 = D*g*(r0-r)/(M0+D/(8*g*r^3)).

The adiabatic expansion parameter of a fast oscillator is

    epsilon^2 = [omega_dot/omega^2]^2
              = 8*(r0/r-1) / [1+8*M0*g*r^3/D].

In the formally induced-only limit M0=0, the mode count CANCELS:

    epsilon^2 = 8*(1/c-1),       r=c*r0.

At half-contraction epsilon=sqrt(8), independently of D, g and r0. This is
outside the expansion's domain. Even at c=0.9 it is about 0.943. To keep
epsilon below 0.1 requires a fractional contraction below about 0.00125.
With fixed nonzero M0, increasing D increases epsilon toward the same limit.
It improves conditional distinguishability but does not generate a better
time-scale separation in this family.

IMPORTANT: the induced-only action is a bootstrap consistency test. It is
not obtained by setting the mass to zero in a p^2/(2M) Hamiltonian. Once
epsilon becomes order one, these equations cannot predict the exact ensuing
dynamics. They show that this proposed adiabatic explanation is not
self-consistent over an order-one change, NOT that the exact theory cannot
form classical organization by another mechanism.

## Relevance and next discriminant

This supplies a specific failure of a tempting scaling argument: multiplying
the same informative vacuum modes multiplies their force and their inertia
together. A large state space alone does not solve the dynamical problem.
The numerical constant 8 is tied to this spectrum, vacuum, and coordinate
coupling; it is not a universal public/private threshold or a Planck number.

Ways this test could be evaded include symmetry-enforced cancellation of
the vacuum force, collective modes with different inertia/force scaling,
stable many-body configurations, and genuinely nonadiabatic mechanisms.
Adding an arbitrary compensating potential would not explain the aspiration.

The next useful test is a COMPLETE symmetry-protected model: determine
whether cancellation of vacuum forces also cancels induced kinetic terms,
while positive distinguishability remains. Track actual accessible records
separately. This could discriminate mechanisms rather than restate that
decoherence and effective geometry both use quantum correlations.

The ingredients are known Born-Oppenheimer response theory; this cancellation
is an application. No priority for the application has been established.
See [A1's primary-source audit](MATRIX_RECORD_RESPONSE.md) and
[A7's motion-mediated-interaction audit](MATRIX_QUANTUM_RADIUS.md).

## Checks

    python -m unittest test_matrix_collective_inertia -v

Four tests match the two-real-mode coefficients to A1, verify the energy
conservation derivation, check D-independence in the induced-only limit, and
contrast increasing distinguishability with worsening adiabaticity at fixed M0.
