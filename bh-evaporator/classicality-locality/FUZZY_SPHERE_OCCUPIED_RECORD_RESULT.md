# Occupied probes: native response match and redundancy test

Status: complete leading resonant finite-N interaction and effective-unitary
access benchmark. Not a native slow-time remainder certificate, spatially
local records, emergent background or original common mechanism.

## Operator reconstruction

`fuzzy_sphere_occupied_vertex.py` computes the full native quartic potential
tensor by exact Hessian polarization, plus the gauge-reduced kinetic tensor.
Creation/annihilation substitution gives the two-body matrix; vacuum Wick
contractions give the one-body matrix. All physical cubic virtual modes are
included in vacuum, one-quantum and two-quantum perturbation blocks.

After consistent vacuum subtraction, the genuine two-body vertex is

    V2=K2-dGamma(K1).

This is not a selected cross-phase model. The independent symbolic Weyl
quartic and the previous full low-band quantum block are recovered, up to
the irrelevant identity conventions. The extension to a three-quantum
sector also agrees with a direct virtual-cubic calculation on tested matrix
elements. Thus later occupied-sector propagation does not require a new
ansatz for the interaction.

All numbers below use K_tilde=C0 K, C0=Tr(L_i^2), and slow time
s=h tau/C0, h=1/(N kappa^3). A finite-s result is not automatically protected
against the omitted native terms over the corresponding long physical time.

## Same native coefficient predicts the classical probe response

At N3 the one-l1/one-l2 sector has60 states. The radial-source diagonal block
has phase eigenvalues

    chi_plus  = -.813539015676, multiplicity7,
    chi_minus = -1.863266777839, multiplicity3.

They agree with sqrt(2)c_l/3 from the independently derived and integrated
radial Floquet response. The factor converts radial action to mean squared
radius amplitude; c_l is the frequency-shift coefficient in the Floquet note.
The agreement is checked to2e-10, without fitting an interaction coefficient.

The radial-to-shape block is not zero. Its singular values are

    .785793811489 (seven values), .111356384353 (three values).

For one polarization the source-changing term is comparable to the desired
phase shift. Its dynamical significance also depends on one-body detunings
and source/probe occupations. Simply deleting it would produce the wrong
quantum measurement model.

## One probe: positive effective access benchmark

Source labels are vacuum and one radial quantum. Both branches use the SAME
probe state (|vac>+|1_v>)/sqrt(2), with mean occupation.5 and energy
sqrt(6)/2. The probe vector is a specified preparation: project the gradient
of Tr(X3^3)/3 to l2 and the chosen polarization. This removes dependence on
arbitrary eigenvector choices in a degenerate space.

`fuzzy_sphere_occupied_access.py` evolves the full native effective block,
including radial/shape conversion. It reports both whole-band and restricted
initial-oscillator readout. At the nominal pi-phase time s=pi/|chi|:

| polarization | s | whole-band label error | selected-mode error | radial population loss | source trace distance |
|---|---:|---:|---:|---:|---:|
| plus | 3.86163736 | .00692261 | .01072468 | .01897721 | .04962043 |
| minus | 1.68606701 | .0000534194 | .000137444 | .000544313 | .01036772 |

Initial label errors are1/2. Source-label superposition phase is inaccessible
to these high-band readouts in the resonant effective theory: the two branches
have different conserved total l1 number, even when radial quanta change into
shape quanta. Reduced plus/minus density matrices verify zero phase distance.
That is an EFFECTIVE selection rule, not an exact statement about arbitrary
native fast observables, finite-h dressing or unrestricted experiments.

A phase-only control obtained by deleting other vertices gives perfect
readout and no source disturbance at these times. It is not the native model.
The full model performs well for one occupied probe without making that
deletion. This is useful progress toward a joint records/response test, not
a derivation of classical spacetime or a new quantum-measurement principle.

## Two actual oscillator probes, including their mutual interaction

The next test was executed rather than assuming independent meters.
Prepare orthogonal polarization-projected gradients of Tr(X3^3)/3 and
Tr(X1^3)/3. Each oscillator starts in (|0>+|1>)/sqrt(2). Their total initial
occupation is1 and energy sqrt(6). They are two canonical oscillator factors,
not two spatially separated observers.

`fuzzy_sphere_two_probe_access.py` includes all reachable sectors with source
l1 number0 or1 and probe l2 number0,1,2. The largest sector has330 states.
This occupation closure follows from the leading resonant interaction, not
an arbitrary truncation of its dynamics. The full high/high interaction is
included. A passive Fock rotation and explicit partial traces restrict each
receiver to its prepared oscillator, including possible two-quantum output.

At the same nominal pi-phase times:

| polarization | each individual error | joint two-mode error | source trace distance |
|---|---:|---:|---:|
| plus | .36261081 | .02533068 | .09167102 |
| minus | .17313897 | .00533261 | .01348527 |

Both individual phase guessing advantages remain zero in the effective
theory. A good joint readout therefore does NOT imply two good public records.
For the minus preparation, artificially removing the high/high interaction
changes each error to.000195360 and joint error to.000110114. This identifies
the mutual interaction as a substantive part of the failure of this simple
redundancy construction, not a loss of norm or source-label overlap.

## Timing audit, not an impossibility claim

A161-point minus-polarization grid on0<=s<=8, step.05, found best individual
error.06779695 at s5.35. Joint error there is.01165616; source trace distance
is.01279436. No sampled point had both individual errors below.05 and source
distance below.05. This is neither a global optimum nor an exhaustive
interval search, and says nothing definitive about late recurrences or other
preparations. The thresholds are chosen diagnostics, not universal constants.

## Literature and the remaining original question

Riedel, Zurek and Zwolak, arXiv:1205.3197, Sec4 and discussion were read
directly: https://arxiv.org/html/1205.3197
They already show that interactions within an environment can move locally
accessible records into correlations, and emphasize separation between
recording and mixing times. Our observation of impaired redundancy is not
novel by itself. Here those competing interactions and the geometric-response
coefficient are fixed by one native matrix Hamiltonian, rather than chosen
as independent measurement and mixing parameters.

The useful next question is whether that SAME microscopic interaction admits
a controlled collective-source hierarchy: stronger source occupation could
accelerate recording relative to probe-probe mixing, but source self-evolution
and backaction must be retained. This is detailed in
`COLLECTIVE_SOURCE_RECORD_GATE.md`. Increasing source size is not evidence
for emergence unless its resource scaling and the competing native processes
are explicitly compared.

The sphere and access organization are still inputs. Mode readout is not a
construction of relational locality or a horizon. Native slow-time error,
preparation and observable dressing remain unbounded. No originality claim
is made for these effective records or the numerical coefficient table.

## Verification

Vertex3, one-probe3 and two-probe4 new tests cover symbolic/native recovery,
Floquet coefficient, three-quantum reconstruction, identical initial
receivers, unitarity, explicit phase traces, passive Fock rotation and the
probe-interaction control. Final focused-suite result is in the program.
