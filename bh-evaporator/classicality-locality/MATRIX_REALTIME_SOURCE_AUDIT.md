# Real-time matrix probes: what can actually carry a record?

Date: 2026-09-07. Status: source audit completed for the sections below.
No new physical mechanism or priority claim. CTM remains parked.

UPDATE: the proposed bounded joint benchmark below has been implemented
and reviewed in `MATRIX_JOINT_SINGLET_RESULT.md`. It includes an
equal-energy/equal-quadratic-moment source control. Consult that result
and RESEARCH_PROGRAM.md's top checkpoint for the current next action.

## Fixed-radius quantum probe

[Iizuka et al., hep-th/0108006v3](https://arxiv.org/html/hep-th/0108006),
main text Sections 1-8 read; appendices not audited. Correct the earlier
description of this as an available fully dynamical probe calculation.
The mean-field construction evaluates equilibrium propagators at fixed
radius. Its spectral reconstruction can violate positivity before imposing
a positivity constraint. Probe entropy is estimated from oscillator spectral
weights, not computed as distinguishability of source-conditioned records.
Section 8 leaves nonzero-velocity response and causal reconstruction to
future work. Thus neither a physical record channel nor its joint unitary
evolution is supplied by these computed quantities.

## Real-time Gaussian BFSS

[Buividovich, Hanada, Schafer, 1810.03378v1](https://arxiv.org/html/1810.03378),
Introduction, Section II, beginning of III, V.2 and opening of Appendix C
read. Full numerical equations and other appendices are not yet audited.
The approximation preserves Gaussian purity but works with the ungauged
model. Section V.2 explicitly excludes quantum entanglement between bosons
and fermions in its chosen closure: their communication uses classical
expectation values. Its subsystem entropies are bosonic matrix-component
partitions. Those results therefore cannot be reused as a matrix-source to
fermionic-probe quantum record calculation without extending and validating
the approximation. This is not a limitation proved for exact BFSS.

## Recent exact-reference benchmark

[Hartnett, Liao, Rinaldi, 2604.14094v2](https://arxiv.org/html/2604.14094),
Introduction and Sections 2-3.2 read. This is a SINGLE matrix quartic model,
not the interacting multi-matrix BFSS potential. Its SU(2) physical sector
reduces to a radial anharmonic oscillator. The reported qubit encoding uses
modewise Fock cutoffs, with finite-cutoff gauge violations acknowledged.
The radial reduction is a useful numerical reference, not an existing
multi-receiver record/geometry transition. Hardware results and appendices
have not been reviewed here.

## Avoid repeated routes

The search also returned Viennot/Aubourg 1802.08541. This is already audited
in `KOOPMAN_LIFT_AUDIT.md`, with a separate driven-system limitation and
an explicit representation obstruction. Do not reopen it based on its
coherence-horizon title. Likewise, the older conditional matrix readout,
supersymmetric valley and export calculations remain in force:

- `MATRIX_INVARIANT_READOUT.md`: receiver-only invariant momentum statistic.
- `SUPERSYMMETRIC_VALLEY.md`: known protected cancellation with information.
- `VALLEY_RECORD_EXPORT.md`: clamped-source export and effective recoil.

The latter explicitly does not evolve the source during readout. Check
subsequent local continuations before treating that omission as unfinished
work; a historical next-step sentence is not the current program.

## Next bounded calculation and its scientific role

The useful question is now whether the previously calculated invariant
receiver signal survives **joint nonadiabatic dynamics**, rather than whether
another proxy rises near a putative horizon. This is our proposed test, not
a result of the cited sources.

1. Read the Hamiltonian/truncation construction for the two-matrix SU(2)
   model in [Rinaldi et al., PRX Quantum 3, 010324](https://doi.org/10.1103/PRXQuantum.3.010324).
   Inspect existing local moving-source work before commissioning code.
2. Specify two physical initial source alternatives and the same initially
   uncorrelated receiver preparation where the constraints permit it.
   Use a common linear unitary evolution, not separate self-consistent
   trajectories silently interpreted as a quantum channel.
3. Reuse receiver-only Tr(P_Y^2), or an explicitly justified invariant
   receiver algebra. Calculate binary readout error, not just conditional
   Fisher information or total entropy. State which source time the record
   concerns: initial, contemporaneous, or time-averaged.
4. Track source motion, noncommutativity, and failure of the adiabatic
   approximation in the same evolution. Noncommutativity and gap loss are
   diagnostics, not independently established spacetime horizons.
5. Require cutoff convergence of the readout, gauge-constraint control,
   norm conservation, energy conservation where applicable, and agreement
   with the existing frozen-source limit before interpreting a crossover.

A total-occupation cutoff or direct singlet basis is worth checking because
an arbitrary componentwise cutoff need not preserve the physical sector.
This is a numerical design question to derive, not an assertion that a
finite projected model is already a converged continuum result.

Stop before a large scan if the only receiver is an externally appended
meter with an arbitrary coupling, or if the proposed result duplicates a
completed local moving-source calculation. Additional matrix species cannot
be counted as emergently local observers merely because their algebras
commute. Public redundancy, locality and GR-like dynamics remain unmet.

No fresh source search established originality. The present progress is
identifying exactly which available approximations cannot answer the
intended question, and locating a testable next dynamical comparison.
