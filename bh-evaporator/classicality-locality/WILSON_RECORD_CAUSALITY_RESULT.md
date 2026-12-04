# Weak Wilson-loop records: a causality constraint, not emergent causality

Date: 2026-09-07. Verified finite-dimensional extension of explicit prior
art. No claim of original priority or a common-emergence mechanism.

## Prior and the target channel

[Beckman, Gottesman, Kitaev and Preskill, hep-th/0110205](https://arxiv.org/html/hep-th/0110205)
show that instantaneous nondemolition measurement of some non-Abelian
Wilson loops permits signalling. Later assembly of the outcome does not
repair an already acausal state change. Their quaternion-group example
uses locally created singlet flux loops: with one linked loop the Wilson
value is fixed; with two, measuring it can create locally detectable
electric charge. Section III supplies a general finite-group calculation.
Sections I-IV were read, IV through the class-averaged local flux operator.
The preparation and weak-coupling restrictions matter; this is not a
strong-coupling, large-N holographic code-subspace theorem. Destructive or
time-extended measurements are not excluded by this result.

Our calculation replaces orthogonal outcome records with imperfect pure
records. It is a globally unitary dilation of a counterfactual channel,
NOT an implementation using simultaneous spacelike local interactions.
No causal structure is derived by assuming this channel is inadmissible.

## Exact weak-record calculation

Alice has three states: no linked flux, and two opposite fluxes. Bob has
two opposite fluxes, initially their equal coherent superposition. The
loop-outcome table is

```
             Bob +   Bob -
Alice none      0       0
Alice +         -       +
Alice -         +       -
```

For Alice's second preparation, use the equal coherent superposition of
her two flux states. A controlled unitary correlates each outcome w with
a normalized record e_w. Let <e_+|e_-> = q, real and in [0,1]. After R
fresh, conditionally product record interactions, Gamma = q^R. Direct
partial traces give Bob's charge probabilities

    p0 = 0,  p1 = chi = (1-Gamma)/2.

The trace distance of his two output states is also chi. The optimal
equal-prior discrimination error of the TWO JOINT outcome-record states is

    e = (1-sqrt(1-Gamma^2))/2,
    chi = 1/2-sqrt(e*(1-e)).

This joint discrimination error is not the error available to each
individual observer of one weak fragment.

For any causal replacement channel, Bob's output must be the same for
these two Alice choices with the same Bob input. If each replacement
output approximates its target in trace distance by at most delta, the
triangle inequality gives

    delta >= chi/2 = (1-Gamma)/4
          = 1/4 - sqrt(e*(1-e))/2.

Trace distance here means half the trace norm. At perfect recording the
bound is 1/4. The midpoint saturates the bound for this pair of Bob states;
we have NOT optimized a full causal channel on all inputs or established
that this is its optimal diamond-norm distance. With a complex joint
overlap gamma, replacing Re(gamma) by |gamma| gives the same lower bound
in terms of record distinguishability. The code tests real overlaps.

## Redundancy is not repeated measurement

R independent interactions with the source multiply the overlaps and
increase chi. A unitary on an already captured record and fresh memories
instead preserves its inner products. It cannot produce q^R from q.

An explicit control coherently copies the initial record's Helstrom-basis
outcome into several registers. Every register then has the original
single-readout discrimination error, their errors are correlated, and
the source disturbance is unchanged. The outcome itself is redundantly
available. Repeated observers need not repeatedly interrogate the source.

Consequently there is NO universal disturbance proportional to the number
of public copies. This prevents using this calculation as a universal
classicality threshold or a redundancy-based argument for gravity.

## General finite-group weights

Under the source witness's identical row-distribution condition, let p_i
be the loop-outcome weights and K_ij = <e_i|e_j> their record Gram matrix.
Our direct extension is

    p_charged = 1 - p^dagger K p
              = 1 - ||sum_i p_i e_i||^2.

Orthogonal records recover 1-sum_i p_i^2. If every off-diagonal real Gram
entry is at most q, p_charged >= (1-q)*(1-sum_i p_i^2). An independent S3
transposition calculation gives 4*(1-q)/9 for weights (1/3,2/3).
There is no inference from finite group order to a large-N gravity limit.

## Verification and decision

`wilson_record_causality.py`, `test_wilson_record_causality.py`:
8 tests, including actual unitary extensions, partial traces, Helstrom
projectors, independent interactions versus fanout, and S3 weights.

    python -m unittest test_wilson_record_causality test_symmetry_reference_access test_observer_reference_gate test_public_record_cut

33 tests passed in 0.113s. The full repository suite was not rerun.

Retain as an instrument-admissibility check. Do not commission another
finite-group sweep or describe this elementary extension as the sought
new framing. It supplies no geometry-controlling order parameter, metric,
causal emergence, Planck scale or G. The large-N readout question remains
open, with its specific scope recorded in HIGHER_FORM_RECORD_GATE.md.
