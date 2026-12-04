# Record export need not leave fast excitations

Date: 2026-09-06. A10: operational control, not a new measurement mechanism.

## Why this test

Conditional vacuum information is not yet a detached record. A possible
obstruction was that reading it must excite the fast modes and restore a
long-lived confining force. An impulsive measurement can do that, but the
following adiabatic unitary protocol defeats a general version of the claim.

This uses the LEADING CLAMPED fast sector of A9. It is not the full moving
radial Hamiltonian, an autonomous apparatus, or a fully supersymmetric driven
apparatus. The time-dependent pulse and meter are supplied resources.

## Explicit meter

A qubit starts in |+>. On its |0> branch the fast oscillator Hamiltonian is

    H0 = p_y^2/2 + omega^2*y^2/2 - omega/2.

On its |1> branch, a(t)=1+A*sin(pi*t/T)^2 changes the kinetic coefficient:

    H1(t) = a(t)*p_y^2/2 + omega^2*y^2/2 - omega/2.

This interaction accesses p_y^2 and does not require measuring r directly.
The instantaneous vacuum energy on branch 1 is

    E1(t) = omega*(sqrt(a(t))-1)/2.

For a slow closed pulse the oscillator returns to its original vacuum while
the meter acquires phase -omega*K, where

    K = integral_0^T (sqrt(a(t))-1)/2 dt.

The conditional meter states for omega0 and omega1 become orthogonal when
(omega1-omega0)*K=pi. No contradiction with nonorthogonal-state disturbance
bounds arises: the oscillator Hamiltonian, and not merely its initial state,
depends on the unknown parameter. The protocol interrogates that Hamiltonian
over time. It is not a parameter-independent channel copying two arbitrary
nonorthogonal states while preserving both.

As a comparator, replace the spin-sector subtraction on branch 1 by
-omega*sqrt(a(t))/2. This matches the fast zero-point energy throughout the
pulse. The real, nondegenerate instantaneous ground state has no Berry phase
on this cycle. Its leading meter signal therefore vanishes in the adiabatic
limit. This comparator requires controlling the r-dependent partner term;
it is not an equal-access universal measurement bound or a theorem about all
supersymmetry-preserving apparatuses. Nontrivial holonomies are not tested.

## Verified numbers

Calibrate K=pi/4, distinguish omega0=4 from omega1=8. The full oscillator
evolution is integrated, not replaced by its adiabatic phase:

| T | Ordinary meter error | Compensated meter error | Largest final excitation |
|---:|---:|---:|---:|
| 4 | 8.98e-6 | 0.499382 | 1.29e-4 |
| 16 | 3.87e-9 | 0.499983 | 5.50e-8 |
| 64 | below 1e-10 | 0.4999997 | below 2e-11 |

Excitation is the branch-1 mean number. Initial meter probabilities are 1/2,
so its contribution to the unconditional fast energy is half of this times
omega. The two protocols have the SAME excitation dynamics: their
Hamiltonians differ by a scalar on each branch. They differ in recorded
phase. Five tests check phase calibration, this exact scalar relation,
readout and excitation behavior, Fock-cutoff convergence, and the recoil
generator identity below. At the smallest reported errors the numerical norm
error limits precision; do not quote the raw JSON digits as physical accuracy.

## Recoil is not zero

If the clamped-coordinate phase is promoted to the corresponding effective
controlled unitary for quantum r, it is exp[-i*g*r*K*n_meter]. Consequently

    delta_p_r = -g*K*n_meter.

For R initially independent |+> meters, the conditional record QFI and added
momentum variance are

    I_record = R*(g*K)^2,
    Var(delta_p_r) = R*(g*K)^2/4 = I_record/4,
    mean(delta_p_r) = -R*g*K/2.

These are hbar=1 identities for the effective phase gate. They are not a
simulation of the source moving DURING the readout. A common deterministic
kick and its fluctuations must both be accounted for in that problem.
This is ordinary quantum measurement backaction, not emergent gravity.

Thus low final fast excitation is not low total disturbance. The time needed
for an adiabatic record also gives the dynamical source time to recoil and
spread. This is the next self-consistency test; the clamped calculation
cannot settle whether a source continues to support reliable records of its
initial or contemporaneous position.

## Literature and promotion decision

Adiabatic information extraction with little disturbance of a protected
energy eigenstate is established protective-measurement physics:
[Aharonov, Anandan and Vaidman, PRA 47, 4616 (1993)](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.47.4616)
and [Aharonov and Vaidman, hep-th/9411196](https://arxiv.org/abs/hep-th/9411196).
We use its operational idea, without adopting claims about wavefunction
ontology. The meter protocol, its recoil, and its basic adiabatic mechanism
are not being promoted as novel. The targeted searches did not establish
priority for the specific supersymmetric-valley application either way.

The useful candidate QUESTION is narrower than the original ambition and
must not replace it: can a self-consistent record-export process select a
stable geometric regime, rather than simply read an already supplied one?
An answer would still require independent physical fragments and a derived
spatial/causal organization. None has been obtained here.

    python valley_record_export.py --output valley_record_export_results.json
    python -m unittest test_valley_record_export -v
