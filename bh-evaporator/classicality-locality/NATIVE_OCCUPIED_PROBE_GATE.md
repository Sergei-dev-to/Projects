# Occupied-probe calculation: admission and decision

This is the next test, not a new definition of the original goal. Vacuum
shape readout failed the label/private-phase criterion in the native leading
quantum block. Occupied probes could acquire dispersive records without
requiring source decay, but may themselves drive radial/shape conversion.

## Operator first

Use the existing all-physical trace-normalized basis, cubic tensor and gauge
metric derivatives in `fuzzy_sphere_low_band_quantum.py`. For N3, bands l1
and l2 have6 and10 modes. The one-low/one-high degenerate sector has60 states.
It is small enough to compute its full second-order cubic virtual sum.

Construct the complete native quartic interaction on vacuum, one-quantum
and two-quantum sectors. Include quartic potential and reduced kinetic terms.
For a common energy E use

    K_E = P_E H4 P_E + P_E H3 Q_E (E-H2)^(-1) Q_E H3 P_E.

Do not retain just source-number times probe-number. Reconstruct the
number-preserving one- and two-body coefficients from these blocks: after
consistent vacuum subtraction, the genuine two-body operator is K2-dGamma(K1).
Without vacuum subtraction it is K2-dGamma(K1)+K0 I. This allows later
finite-occupation dynamics without repeatedly summing huge virtual spaces.

Potential implementation: the native quartic potential has a fully symmetric
fourth derivative tensor; obtain it by exact Hessian polarization. The kinetic
symbol is .5 q_a q_b p_i p_j (D_a G D_b^T)_ij. Substitute creation/annihilation
phase-space vectors and symmetrize its four slots. Wick contractions supply
the one-body term. This avoids a giant symbolic polynomial and must be
checked against the already verified low-band block.

## Physical comparisons

- Prepare different radial source labels with the SAME initially occupied
  probe state. A probe vacuum/one-quantum superposition is a minimal phase
  reference. Distinguish source labels from their relative phases explicitly.
- Track radial population disturbance, not only total low-band action. Check
  terms a_r^dagger a_s a_probe^dagger a_probe' and their conjugates; frequency
  resonance permits them. Do not assume a nondemolition source coupling.
- Recover the classical radial Floquet coefficient in the appropriate
  occupation limit. In the unit-inertia convention the radial/probe
  cross-action coefficient should match sqrt(2)*c_l/3, with c_l from the
  nondegenerate Floquet calculation. Extra angular mixing must also be tested.
- Multiple normal modes are not automatically spatially distinct receivers.
  Any eventual public-record claim must reconnect to admitted relational
  regional observables and their noncommuting-algebra obstruction.
- Quote source/probe energy, occupation, N, h and duration. A long slow-time
  result needs a native preparation/observable dressing and remainder budget,
  not only unitary evolution of a projected block.

## Decision

A native relation between readable records, low disturbance and common probe
response is worth further testing. A diagonal phase-meter model chosen by
discarding other equally important vertices is not progress toward that
relation. Even a successful relation about an assumed sphere remains only
one component of the original aspiration; dynamical background/access
selection and originality still require separate evidence.
