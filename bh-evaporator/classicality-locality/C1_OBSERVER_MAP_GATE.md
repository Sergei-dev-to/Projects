# Observer-map gate after the spatial moment test

Date: 2026-09-07. No new physics claimed here.

Latest update: `C1_MAP_REGIME_RESULT.md` completes the classical regime
check using Section 5's actual kernels. The contact correction is not
uniformly small for the narrowed pulse; the SAME enhancement occurs
without a fold. Quantum ordering and higher kernels remain unresolved.
The next question is a matched physical contact prescription, not more
leading-kernel sweeps. 0406029 Section 5's stress-tensor prescription has
been read but does not by itself fix this target-field composite.
`C1_INCOMING_STATE_RESULT.md` supplies a quantum incoming-channel pulse,
with known phase-unitary particle-hole statistics and checked full energy
covariance. It does not resolve the contact map or create target records.

## Why this is next

`C1_SPATIAL_MOMENT_RESULT.md` supplies native count records and a measurable
extra moment after folding, not string-target receiver algebras. The
original aspiration concerns a common transition of classical access and
geometry, not failure of an arbitrary collective variable. Specify the
physical observables before interpreting their effective equations.

## Primary constructions read

[Natsuume and Polchinski, hep-th/9402156](https://arxiv.org/html/hep-th/9402156),
Sections 0-3: the asymptotic map has a real-frequency phase and noncompact
position-space tails. The phase matters for gravitational scattering.
Their pulse calculation assumes a single-valued Fermi surface and no
barrier crossing. It cannot simply be pasted onto the folded ring.

[Mazenc and Ranard, 1910.07449, published version](https://inspirehep.net/files/a5494a6bdec8b61f06993349c44d917b),
introduction/algebra setup and Section 8.2: eigenvalue-space and
string-target locality differ. This ambiguity is direct prior art,
not our original framing. Section 5 calculations still need reading.

[Karczmarek and Strominger, hep-th/0403169v3](https://arxiv.org/pdf/hep-th/0403169),
introduction, Section 3.2 setup, 3.4 commutator discussion, Section 4 and
opening of Section 5: the draining-sea background has a disappearing
tachyon spacetime while perturbative quantum correlations survive.
The background is nonnormalizable relative to the original sea and
treated with a changed Hamiltonian. Nonperturbative fermion escape is
not a redundant-record construction. Vanishing commutator weight alone
does not establish a quantum-to-classical channel. The asymptotic map
is not by itself a finite-region bulk operator dictionary.

## A more useful lead than extending a linear filter

[Dhar, Mandal and Wadia, hep-th/9503172](https://arxiv.org/html/hep-th/9503172),
Sections 1-5 read. Their perturbative nonlinear map
from phase-space density explicitly avoids singularities of a chosen
Fermi-boundary parametrization. They require target equations AND
canonical commutators; matching classical equations alone is insufficient.
Their construction remains on one side of the barrier. The asymptotic
transport formula, Eq. 4.6, is a concrete physical-observable starting
point, unlike assigning a Fourier filter to the finite ring.

[Mandal and Wadia, hep-th/0312192](https://arxiv.org/html/hep-th/0312192),
Section 3.1 small-fluctuation mapping passage: restates the phase-space
dictionary and links the earlier kernels. Full rolling-brane construction
not audited.

[Karczmarek and Wang, 0810.2365v1](https://arxiv.org/html/0810.2365),
introduction, Sections 2-4, conclusion: relates bulk scalar solutions using
boundary data and perturbatively reconstructs metric/dilaton. The arXiv
history confirms v1 is its only version. Journal comparison remains open.
Beyond third order additional string states are needed. No general
nonperturbative observer dictionary follows from the title or abstract.

## Executable sequence

1. Read explicit kernels and commutator verification in 9503172 Section
   5. Identify orders in amplitude, coupling and asymptotic distance.
   Check whether a folded, barrier-confined packet fits that expansion.
2. Compare with 9507141's fold/dispersions regime. They need not disagree:
   observables, descriptions and limits differ. Do not invent a conflict.
3. If regimes overlap, define smooth target test functions and actual
   operator pullbacks. Check Hermiticity, commutators and regulator
   control before calling them receivers. Include conjugate observables;
   commuting density integrals alone do not define independent algebras.
4. Calculate mapped means AND full quantum covariance across a fold.
   Nonlinear products need ordering and higher connected correlators;
   products of means would discard the effect being tested.
5. Only then construct initially absent records in separated target
   algebras. Successful calibration still is not a new common-origin
   mechanism. Audit papers citing the explicit map before novelty claims.

If there is no controlled overlap, retain that limitation and change
models. Do not put arbitrary moments into a metric, interpret a pure
phase as decoherence, or relabel finite-bandwidth loss as a new horizon
mechanism. A finite IR completion cannot inherit an asymptotic dictionary
without matching it. Earlier generic factorization ambiguity is already
documented in `RECORD_ORBIT_AMBIGUITY_GATE.md`; do not restart it.

The possibility to test is that the physically mapped description stays
accessible when the naive collective one fails. This is a hypothesis,
explicitly motivated by prior work, not a result.

No numerical job pending. Latest focused suite42 tests/2.874s. The full
research objective remains ACTIVE and unmet.
