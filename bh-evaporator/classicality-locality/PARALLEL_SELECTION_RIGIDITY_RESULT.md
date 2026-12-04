# Parallel selection and coarse-graining gates

Date: 2026-09-10. User-approved directions 1 and 2, executed independently
with a shared microscopic Hamiltonian and a separate analytic audit.

## Outcome

Neither gate produces the sought common origin of classical records and
geometric organization. Direction 1 gives a limited negative selection
result. Direction 2 establishes a finite-system virtual interaction
correction, but does not decide large-system rigidity. Neither result is
claimed novel or priority-cleared.

The useful controls are concrete: a small-cutoff apparent instability
disappears, and a non-product low-energy projection can falsely suggest an
interaction even for exactly independent microscopic systems. Both would
have been misleading positive results without the controls.

## Shared model, different regimes

Both calculations use the full positive-square microscopic Hamiltonian:

    H+ = U sum_ia p_ia^2 + (lambda/N) sum_i Qhat_ii^2
         + g sum_ia q_ia^4
         + (gamma/N) sum_ij (Qhat_ij-s Phat_ij)^2,
    Qhat_ij = sum_a q_ia q_ja,  Phat_ij = sum_a p_ia p_ja.

The ordered i,j sum and the same-flavor contractions are retained. This is
not the older flavor-excluded native model. U, lambda, s, gamma are positive
and g is nonnegative. N counts flavors, L counts sites, and d is the onsite
oscillator cutoff. These are dimensionless model units, not Planck units.

Direction 1 studies its leading large-N Hartree equation at gamma=.5.
Direction 2 studies N=1, L=2 at weak gamma, plus an N=2 projection control.
These are not two observations of the same phase or a fixed-parameter
large-N sequence. Their combination cannot establish a macroscopic no-go.

## 1. Spontaneous organization

See [the selection analysis](COLLECTIVE_SELECTION_GATE.md), implementation
`collective_selection_gate.py`, and `collective_selection_gate_results.json`.

The starting state is an identical parity-even excited onsite product with
no preferred graph. The canonical g=0 analysis covers scaled even oscillator
levels; the regulated non-Gaussian check follows the n=2 branch at g=.2,.5.
It retains the full odd-odd tangent basis for each pair, not a Gaussian
closure or chosen graph ansatz.

For canonical g=0 every active pair has positive nonzero squared
frequencies. At n=2, U=lambda=s=1, gamma=.5 they are approximately 98.9252
and 306.2481. There is also a zero-mode Jordan chain. Thus there is no
exponential pair onset, but this is NOT a nonlinear stability theorem.

The secular direction is tangent to an exact stationary orbit generated
by passive adapted-mode rotations. The states on that orbit can differ
substantially in higher moments and entanglement while preserving Q, P,
and the Hartree generator. This is physical degeneracy, not a gauge claim
or selected geometry.

At g=0 the apparent growth rate falls from .0538 at d=10 to .000783 at
d=14 and about 1.8e-6 at d=20; the canonical formula excludes the claimed
instability. The sampled g=.2,.5 branches have no growing pair modes at
d=10,14,20,28. Their lowest squared frequencies approach .105073 and
.432423. This is cutoff-convergence evidence, not a continuum theorem.

All L(L-1)/2 pair blocks are identical. Even if a growing mode had appeared,
nonlinear competition would still be needed to distinguish spatial, dense,
and disconnected organizations. No such competition was inferred from
permutation symmetry. No record formation was calculated.

Decision: stop this homogeneous excited-state onset route at this gate.
Finite-amplitude selection and other branches remain untested; they need
a specific physical motivation before another scan.

## 2. Coarse-graining and rigidity

See [the coarse-graining analysis](SQUARE_COARSE_GRAINING_GATE.md),
`square_coarse_graining_gate.py`, and its result JSON.

At N=1,L=2, first restrict to the exactly invariant even parity at each
site, then retain the lowest two EVEN onsite energy eigenstates. Parity
restriction is not called energy elimination. The resulting four-state
band is genuinely below the eliminated states, with gap about 2.41079 at
d=40. Both retained levels can be connected by even operators.

In a canonical Schrieffer-Wolff expansion H_eff=H0+gamma V_low+gamma^2 W,
the connected diagonal coefficients at d=40 are

    J(V_low) =  37.9141264   already-bare interaction,
    J(W)     = -545.808342  virtual high-sector correction.

The second number is not the first-order same-flavor contraction renamed.
However, it renormalizes an interaction already present; it is not an
interaction appearing out of an otherwise autonomous finite-N model.
Nor has failure of closure under all Hamiltonian reparametrizations been
proved. The perturbative method is standard
[Schrieffer-Wolff theory](https://arxiv.org/abs/1105.0675).

Exact diagonalization verifies an actual change to low-band spectral
nonadditivity beyond simply projecting H into the retained band. The
second-order Hamiltonian error scales numerically as gamma^3. Transforming
both the state and observable reproduces full evolution within 2e-13 in
the reported checks. This representation check uses an entangled initial
state; it is NOT a local source/receiver signalling experiment.

The N=2 extension fails a crucial interpretation control: its spectral low
band is not a product. Four selected diagonal entries give an apparent
connected correction even for the onsite-only perturbation. No physical
intersite interaction, large-N density term, or rigidity failure is inferred
from those entries. Increasing that scan would not fix the interpretation.

The already-bare pair contraction is O(1) in total energy for independent
flavor-product preparations, or O(1/N) per flavor. Summing pairs gives an
O(L/N) relative per-site correction. Direct product-energy evaluations at
N=1,2,4,16,64 reproduce that identity. This is not a bound on dynamics or
on the generated second-order term. Its large-N scaling remains unknown.

Even the clean N=1 product low band ceases to be spectrally isolated at
L=3. A many-site extension needs a different justified energy-window or
local effective-theory construction, not extrapolation of this band.

## Consequences for the program

The prerequisite questions were legitimate, but this round has not found
a positive opening toward common emergence. The tested state family does
not spontaneously amplify a graph, and finite-system virtual interactions
do not settle whether macroscopic autonomous blocks are protected.

If work continues in H+, the next technically justified rigidity task is
a specified low-excitation, flavor-controlled expansion with matched
physical local operations. It must pass the onsite-only countercontrol and
track both N and L. That is a prerequisite audit, not a promising common
mechanism by itself. Selection needs a separately motivated finite-amplitude
or different-branch mechanism; a larger unstructured search is not admitted
by the present results.

The original aspiration remains one unitary physical process that both
organizes propagation and exports robust records of the organizing
variables. No records, spacetime, gravitational dynamics, universal state
count, or Planck-scale crossover have been derived in this round.

## Verification

Twenty new tests and nearby model, parity, rigidity, continuum, and uniform
bound regressions: 71 tests passed in 6.426 seconds. The older full-suite
count in the program log is historical, not a fresh full-suite run.

    python -m unittest test_collective_selection_gate test_square_coarse_graining_gate test_relative_locality_square_model test_relative_locality_uniform_bound test_relative_locality_continuum_gate test_relative_locality_rigidity test_relative_locality_parity

Checks include full-wavefunction variational derivatives, finite differences,
pair-sector decomposition, microscopic square reconstruction, energy gaps,
SW denominators, exact dressed spectra, and the onsite projection control.
All reported numerical results use floating point, not interval certificates.
No shared microscopic model implementation was changed.
