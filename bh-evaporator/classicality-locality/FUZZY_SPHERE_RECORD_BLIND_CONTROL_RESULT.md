# Identical record states need not determine transverse propagation

Status: exact harmonic counter-control to a records-only inference.
Not an alternative phase of the native matrix Hamiltonian, not a new
physical mechanism, and not a no-go theorem for constrained emergence.

## Construction

The diagonal-sector audit identified an N-1-dimensional active mode space
A inside the 2(N^2-1) physical oscillator modes. The native frequency
matrix Omega preserves A. The source coherent displacements lie in A;
all complementary modes start in the vacuum and remain unexcited.

Let P_A project onto A, choose a real unit vector v in its orthogonal
complement, and add to the common Hamiltonian

    Delta H=a^dagger Delta a, Delta=eta v v^T, eta>=0.

Then Delta P_A=0. Both H0 and H0+Delta H have the SAME vacuum, and both
produce exactly the same full evolving coherent branch states. Their
normalized cat superpositions are consequently also identical. This is
stronger than matching one selected readout: every single-time state
measurement and every record already encoded in these states agrees.

However, a probe can excite the previously unoccupied complement.
Its propagation depends on exp[-i(Omega+Delta)t], rather than
exp[-i Omega t]. Identical states therefore do not determine the
unmeasured dynamics. This is elementary Hamiltonian underdetermination
outside the explored subspace, not a new theorem about quantum Darwinism.

It does NOT assert equality of all multi-time experiments. Sequential
measurements, probes, or suitable two-time correlations can distinguish
the Hamiltonians. That is precisely the additional information missing
from the current record benchmark.

## Reproducible control

`fuzzy_sphere_record_blind_control.py` chooses v from transverse emitter
and receiver shape gradients, projected out of A. The added matrix is
positive semidefinite, so the common number-conserving Hamiltonian stays
stable. At N6 there are5 active modes and65 complementary modes.

The transverse test displaces along the FULL physical gradient of the
left-cap shape observable and reads the right-cap shape observable.
This is not the earlier emitter that translated only X1. Its response is

    (g_R/sqrt(omega))^T Re[exp(-i h_one_particle t)]
                            (sqrt(omega) g_E).

For eta=2, input log inverse fidelity32:

| tau | native harmonic response | changed response |
| --- | --- | --- |
| .2 | .004354175 | -.675539104 |
| .6 | .138845094 | -.145225480 |
| 1 | -.223818376 | 2.091644195 |

These response units are set by the chosen gradients, not normalized
channel probabilities. Meanwhile the differences in evolved source
coherent amplitudes are below1.8e-14. The active-subspace annihilation
error is7.3e-17; its invariance error is9.0e-15. The smallest frequency
remains sqrt(2). Tests also check the zero-control case and positivity.

## The important restriction

In the original physical oscillator q,p variables, the added operator
is, for real Delta,

    Delta H=(1/2) q^T sqrt(Omega) Delta sqrt(Omega) q
             +(1/2) p^T Omega^(-1/2) Delta Omega^(-1/2) p
             -(1/2) Tr Delta.

It changes BOTH the potential and kinetic quadratic forms. It does not
belong to the original fixed-flat-kinetic, quartic/Myers matrix action.
Nor does it preserve every geometric symmetry. Those restrictions could
remove the freedom used in this control and must not be silently dropped
when discussing the actual native theory.

For example, knowing an exact Gaussian ground-state covariance together
with a fixed flat kinetic operator strongly constrains a quadratic
potential. Our control deliberately relaxes that kinetic assumption.
The relevant lesson is that such additional dynamical assumptions are
doing work; the existence of redundant classical records alone is not.

## What to pursue next

The program needs a joint test of public records AND physical response,
not another demonstration of state broadcasting. Specify which dynamical
restrictions are inputs and what record-accessible histories or interventions
would identify a common causal response within that class. Distinguish
single-time public state variables from publicly inferable propagation.

For the native matrix branch, use the admitted mixed strain/transverse
response and direct-record channel together. Determine whether one
recorded geometric parameter predicts multiple independent probe responses
through a shared field-like relation, or whether the result is simply an
ordinary source-dependent interaction. This still does not derive geometry
formation or establish a common quantum-to-classical/gravitational transition.

The exact chain and record-identical spectator control are reusable null
tests. They explain why the preceding positive record benchmark was
insufficient, rather than converting that insufficiency into a success.
