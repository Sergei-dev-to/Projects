# Physical force noise and the ensemble mismatch

2026-09-07. Continuation of FUZZY_SPHERE_PHYSICAL_MODES_RESULT.md. This is
a local quadratic calculation, not a full unitary matrix simulation or
an original common-origin mechanism. It changes which transition the
program is entitled to compare with classical record formation.

## The operator that actually couples to radius

For the physical nonradial modes verified in the preceding result, use
canonical coordinates q_a,p_a with

    H_b(kappa) = sum_a [p_a^2+lambda_a(kappa)*q_a^2]/2,
    F = partial_kappa H_b = sum_a lambda_a'*q_a^2/2.

The collective radial oscillator is excluded. The angular eigenvectors can
be chosen independent of kappa in this local slice. This is consequently
a diagonal sum of oscillator-square couplings, not a freely chosen bath.
Let omega_a=sqrt(lambda_a), n_a=(exp(omega_a/T)-1)^(-1). For one mode,

    F = lambda'/(4*omega) [a^2+a^dagger^2+2*N+1],
    <F> = (n+1/2)*omega'.

With hbar=1 and centered F, the symmetrized force correlation is

    C_sym(t) = A*cos(2*omega*t)+B,
    A = lambda'^2/(8*omega^2)*[(n+1)^2+n^2],
    B = omega'^2*n*(n+1).

The commutator is

    <[F(t),F(0)]> = -i*lambda'^2/(4*omega^2)*(2*n+1)*sin(2*omega*t).

Thus the Fourier transform of C_sym, using integral dt exp(i*nu*t), is

    pi*A*[delta(nu-2*omega)+delta(nu+2*omega)] + 2*pi*B*delta(nu).

Degeneracies multiply these expressions and independent modes add. Explicit
thermal Fock traces check the mean, symmetric correlation and commutator.
The zero-frequency piece is conserved occupation noise. It has no matching
commutator term and is not a relaxation rate or an Ohmic continuum.

At the canonical spinodal, the minimum nonradial pair frequency is

    nu_pair,min = 2*sqrt(2*kappa*alpha),
    nu_pair,min/alpha >= 4/sqrt(3).

At zero temperature B vanishes. Slow histories below this pair threshold
have no on-shell quadratic pair production. This excludes neither virtual
dressing nor finite-duration switching effects. It is a finite-N/coupling-unit
statement, not a uniform unscaled large-N gap or a full interacting no-go.

## Static response is not a dynamical relaxation channel

For each oscillator the free energy and its second derivative are

    f = omega/2 + T*log(1-exp(-omega/T)),
    f'' = (n+1/2)*omega'' - (1/T)*n*(n+1)*omega'^2.

The slow collisionless response keeps the occupation probabilities fixed:

    K_collisionless = (n+1/2)*omega'',
    K_isothermal = K_collisionless-B/T.

The first expression includes both the explicit H_b'' contact term and
virtual pair response. Keeping only the force-force commutator would miss
the contact contribution. The second, extra term requires the isothermal
readjustment of occupations. We verified the isothermal expression by
direct second differences of the physical oscillator free-energy sum.

This comparison does not use that finite-N oscillator sum as a replacement
for the published full gauge-fixed effective action. It checks the local
physical oscillator response. Gauge measure, collective quantization and
nonlinear constraint corrections have not been completed.

## Why the leading thermal spinodal is not yet our unitary transition

For high angular momentum in the leading-large-N determinant,
omega_l is proportional to kappa. For exactly linear frequencies,
omega''=0. The bath then has zero collisionless radial curvature even at
nonzero temperature, while its isothermal curvature is negative.

This is not fixed merely by allowing internal collisions. In a closed
adiabatic breathing process, energy/entropy balance must also be respected.
For uniformly scaling frequencies a thermal distribution remains thermal
with T(kappa)=T0*kappa/kappa0 and unchanged individual occupations.
Its entropy is constant, and the bath energy is linear in kappa. Therefore
the bath's isentropic curvature vanishes as well at this order.

In the scaled free-energy notation of the preceding result, at the
canonical spinodal

    F_kk|T = 0,
    K_closed,adiabatic = 3*kappa^2/2-alpha*kappa = -c > 0 (T>0),

where c=partial_kappa^2[T*Phi(kappa/T)] at fixed T. This equals one quarter
of the preceding result's bare radial eigenvalue in scaled units. At T=0
the distinction disappears. The equality s(kappa,T)=s(b*kappa,b*T) for
the bath force s is checked numerically for several temperatures/scales.

Consequently the canonical local-minimum loss cannot simply be labelled
the onset of unstable isolated breathing, even before asking about records.
This statement is restricted to the leading uniform-scaling approximation
and its radial sector. It does not establish a full microcanonical phase
diagram, prove dynamical stability against all perturbations, or contradict
the canonical Monte Carlo result. Nonuniform modes and intrinsic
interactions can change the question.

## Records and the prior audit

Our earlier PHONON_RECORD_GATE.md already distinguished thermal decoherence
from accessible information, including an exact degenerate-pair control.
Do NOT recount that distinction as new progress. We reread the main
information/decoherence equations in
[Zwolak, Quan, Zurek, 0904.0418](https://arxiv.org/html/0904.0418).
The orientation and initial entropy of an environment affect its ability
to record pointer information; a decoherence factor alone does not certify
a readable record.

For example, closed adiabatic radius histories that return to the same
endpoint act as occupation-dependent phases in the quadratic approximation.
On a number-diagonal thermal input the conditional final bath states are
identical even when the phase-averaged source visibility decreases. This
is a known controlled-unitary observation, not a new theorem. An accessible
purification, nonadiabatic excitations or different final-radius dressing
changes what information can be read. No global information destruction
or absence of all correlations is asserted.

[Chiba, Asano, Shimizu, 1911.02456v3](https://arxiv.org/html/1911.02456),
Introduction, Setup and initial Main Results read, directly distinguishes
quench, adiabatic and isothermal susceptibilities in isolated spin systems.
Its uniform/nonuniform response and ETH-dependent conclusions are relevant
conceptual prior. Its lattice assumptions and conditions away from critical
points have not been established here; we do not apply its theorem to the
matrix spinodal. R.M. Wilcox's 1968 susceptibility-bounds paper was found
as an earlier primary lead; only its abstract was inspected.

## Decision and next action

We have now rejected two shortcuts in this actual geometric regime:
nonradial receiver gap closure at the radial spinodal, and automatically
identifying the isothermal spinodal with the isolated dynamical boundary.
Neither rejection is a no-go for a common record/geometry mechanism.

NEXT: formulate the energy-conserving radial branch comparison first,
including its entropy/energy relation and fluctuation validity. Determine
whether it has an independently meaningful isolated stability boundary.
Audit existing microcanonical fuzzy-sphere work before claiming novelty.
Only then derive intrinsic mode-conversion/relaxation or nonuniform shape
couplings relevant to that boundary. A positive record result must use
conditional physical receiver states under the same Hamiltonian, and
eventually address operational locality, not just global radius sensing.

Do not add a fixed-temperature reservoir, insert an arbitrary linewidth,
or interpret an equilibrium determinant as an information channel. Do not
infer novelty from searches that failed to find an exact title match.

## Reproduction

    python -m unittest test_fuzzy_sphere_force_kernel test_fuzzy_sphere_physical_modes test_matrix_source_response test_matrix_joint_singlet test_matrix_invariant_readout -q

35 tests passed in8.560s. Six new force-kernel tests cover direct physical
spectra, thermal Fock traces, free-energy derivatives, pair thresholds,
linear-frequency response and entropy-preserving uniform scaling. Together
with the seven physical-mode tests this turn adds thirteen tests. The
earlier combined run was29/8.528s. Full739-test historical suite not rerun.
All command sessions completed. Goal remains active and unmet.
