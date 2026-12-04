# GFT candidate: unitary dynamics and local record access first

Date: 2026-09-06. Status: candidate setup audit, not a common mechanism.

## Why this direction, and the proposed test

Our graph transport extension did not produce a new record/geometry
dependency. A different candidate is an interacting quantum-geometric
condensate: could its microscopic interactions both export records of
collective geometry and generate consistent propagation on that geometry?
This would require keeping the condensate quantum, specifying disjoint
relational receiver algebras, and controlling depletion and backreaction.
It cannot be established by replacing the condensate with a prescribed
classical pump and appending detectors.

Before that calculation, test whether the proposed microscopic dynamics
and receiver observables exist in the stated approximation. This gate is
not a substitute for the mechanism: failing it rejects a particular setup.

## Primary-source audit

[Calcinari, Delhom and Oriti, 2605.18977v1](https://arxiv.org/html/2605.18977)
uses an Abelian GFT, a relational clock, weak local-in-group quartic
interactions and a coherently displaced condensate. Its Bogolyubov modes
change the collective volume. Section V explicitly says these are global
volume oscillations, without spatial propagation; spatial reference fields
are a future extension. Read: introduction, II opening, III.1 opening,
selected V/outlook and A.1. The full diagonalisation and validity appendix
remain unaudited. This is useful interacting prior, not already a theory
of public spatial records.

[Gielen and Mickel, 2505.07951](https://arxiv.org/html/2505.07951)
reconstructs a metric with four scalar reference fields. Its chosen free
model/state yields a Lorentzian background for suitable initial conditions,
but perturbations need not have GR dynamics. Read: free action and mode
evolution, signature passages, conclusion and selected appendix discussion.
The read equations have squeezing rate sqrt(m_J^2+|k|^2) at large rod
momentum k. A finite set of geometric J labels does not remove this
unbounded continuum of rod momenta. Do not identify the metric's algebraic
signature with a demonstrated operational light cone.

[Gielen and Polaczek, 2009.00615v4](https://arxiv.org/html/2009.00615)
already identifies the elliptic initial-value problem and warns about the
limited free approximation. Section IV.1 discusses vacuum contributions
and regularisation. Read: introduction, II.2, selected III and all of IV.1.
That section subtracts the squeezed vacuum contribution to volume and
also discusses cutoffs. The instability itself is explicit prior art.

## Independent finite-box Fock-space test

Keep one geometric label J and put the rod coordinates in a fixed box,
so momenta are discrete. This removes infinite spatial volume as a possible
explanation of divergences. Take m^2>0 for simplicity. Each nonzero pair
(k,-k) has the exact Bogolyubov evolution

```
a_k(t)=cosh(omega_k*t) a_k - i*sinh(omega_k*t) a_(-k)^dagger,
omega_k=sqrt(m^2+|k|^2).
```

At every finite momentum cutoff this is unitary. Embed these finite-cutoff
states in the original Fock space by leaving omitted modes in the vacuum.
For nested cutoffs L<K their evolved-vacuum overlap has magnitude

```
|<Psi_L(t)|Psi_K(t)>| = product_(new independent pairs) sech(omega_k*t).
```

For any fixed t!=0, even one newly added sufficiently large momentum
makes this overlap tend to zero. The state sequence is not Cauchy, so it
does not define a unitary evolution of the vacuum in this Fock space.
This is the elementary product-state version of the familiar
Bogolyubov implementability obstruction. Infinite expected particle number
alone would not prove that assertion; the overlap argument does.

This does NOT rule out algebraic descriptions in other representations,
finite-cutoff GFTs, or interacting/modified kinetic theories. It does
rule out silently using the unregulated free evolution as a unitary
record-forming channel on the initial Fock space.

## Local readout is a separate ultraviolet test

In canonically normalized real quadratures, the initial vacuum has
Var(q_k)=1/(2*omega_k), Var(p_k)=omega_k/2 and zero symmetric covariance.
The inverted-oscillator evolution gives

```
Var(q_k(t)) = cosh(2*omega_k*t)/(2*omega_k).
```

Consequently a real spatial smearing f has variance proportional to
sum_k |f_hat(k)|^2*cosh(2*omega_k*t)/omega_k. At nonzero t the exponential
weight demands analytic Fourier decay. A nonzero compactly supported
smooth smearing cannot have that decay: exponential weighted square
summability would make it real analytic, while a real analytic function
vanishing on an open region is identically zero. Polynomial frequency
factors do not alter this implication, since one can use any smaller
positive exponential rate.

Thus the usual compact spatial test functions do not give finite-variance
linear readouts in this evolved free vacuum. This ultraviolet failure is
stronger than simply observing inequivalent infinite-volume Fock spaces.
A coherent displacement changes the mean, not this covariance. Subtracting
a vacuum contribution from a composite mean volume cannot remove physical
readout variance. Gaussian smearings can remain finite, but have noncompact
support and cannot be called strictly disjoint local fragments.

This statement concerns the displayed Gaussian free state and the usual
test-function class, not every GFT observable or every possible state.
The elliptic Cauchy pathology is known; this is its application to the
specific unitary-channel and local-record requirements of our program.
No originality claim is made.

## Decisions before a record simulator

1. Do not combine the homogeneous collective-mode calculation with the
   unregulated E(4)-symmetric rod model and call it a unitary local channel.
2. A nonderivative potential changes the linearized mass/mode-mixing
   operator, not the bare highest-derivative symbol. This alone does not
   cure ultraviolet ellipticity. This observation is not a theorem about
   all composite low-energy observables or nonperturbative corrections.
3. Read the original regularisation proposal and alternative kinetic
   choices before choosing a repair. A physical cutoff is allowed, but
   its effects on record capacity and causal response must stay explicit.
4. The acceptance target remains a common physical coupling and a
   measurable record/geometry dependency, not merely a consistent cutoff
   oscillator model. No new record mechanism has passed this gate yet.

## Follow-through on the proposed repairs

Completed the original volume-regularisation discussion. Subtracting a
scalar expectation from an observable leaves its variance unchanged, and
cannot change the cutoff-state overlaps. The finite-box test intentionally
separates ultraviolet growth from the continuum contact delta function.
It therefore is not answered by treating that contact factor alone.

Read 2505.07951 Appendix A.1. Its alternative c_a=-1 makes high rod
momenta oscillatory and limits the squeezed band at fixed J. That is a
relevant ultraviolet control, but the Lorentzian kinetic structure is then
an input; it is not selected by records. The appendix also retains broader
metric-matching difficulties. Do not portray this alteration as a derived
common mechanism or a complete repair of GFT cosmology.

The next source to assess is
[Jercher, Marchetti and Pithis, 2308.13261v2](https://arxiv.org/html/2308.13261),
which uses two geometric sectors and entangled perturbed condensate states.
Read so far: abstract/introduction and selected 3.2 passages. It is a
different construction, not covered by the preceding free rod-sector
rejection. Before proposing that record consistency could constrain its
state freedom, read its Appendix A assumptions, the coupled equations in
3.3.2, and the matching conditions in 4.1/4.2. Determine which couplings
are dynamical and which are correlations supplied in the state. Do not
equate an entangled state ansatz with a unitary record-formation process.

Three focused tests pass in .005s: independent symplectic evolution of
covariance, pair-vacuum overlap, and cutoff dependence of compact versus
noncompact smearing. The analytic compact-smooth statement is not inferred
from a finite numerical sequence. Full-suite verification follows.

Completed 2308.13261 Appendix A and the opening of 3.3.2 through the
timelike equation setup. KC2 supplies relational locality; DS4 neglects
interactions; DC3 explicitly fixes one correlation function by GR matching.
This is not hidden in the paper. Its correlation ansatz must therefore
not be mistaken for a demonstrated dynamical record-formation mechanism.
Remaining next reading: finish 3.3.2 and inspect 4.1/4.2 before testing a
unitary completion of the correlation dynamics. A purely factorized
free Hamiltonian cannot create inter-sector entanglement from an initially
factorized state; inserting correlated initial data is a different task.

Final full-suite verification: 465 tests pass in 36.284s. No live execution
sessions remain. This audit has not achieved the common-emergence goal.

## Correlation closure follow-through

Completed the outstanding two-sector reading and Appendix B. The next
gate is documented in `GFT_PAIR_CLOSURE_AUDIT.md`. A finite-mode check
finds a missing mixed contraction in the general pair-state expectation
formula. That contraction is the leading connected pair covariance,
including for nonzero coherent backgrounds. The free mean equations
cannot be used as a substitute for physical correlation dynamics.

The same audit supplies a product-coherent control reproducing all
number-conserving one-body means to first order. This does not duplicate
the full state or establish a dynamically admissible alternative GFT
cosmology. It does show why one-body GR matching alone is insufficient
evidence for an entanglement-specific mechanism.

Do not build a record simulator on the arbitrary matching function.
Resolve the physical two-point dynamics and relational observables first.
The audit is useful exclusion work, not the original mechanism sought.

## Single-clock completion decision

Read Sections 3 and 4.2 of
[Calcinari and Gielen, 2407.03432v3](https://arxiv.org/html/2407.03432v3).
The parametrized constraint p_clock+H preserves the supplied Hamiltonian
physics. Conditional evolution recovers it; it does not generate a missing
record/geometry coupling. Independent free-mode clocks do not establish
interaction-driven synchronization.

Revisited 2605.18977 III.1, including its actual quadratic mode couplings,
the chain-diagonalization assumptions, and the stated regime for dropping
the linear source term. The interactions are real, but their calculated
geometric observable remains homogeneous volume. Spatially localized
propagation is explicitly outside that construction. Its complete
diagonalization and validity appendices have not been independently audited.

Close the proposed combination of these papers as a demonstrated common
mechanism. This is not a rejection of interacting GFT generally. Do not
attach independent meters and spatial rods to this combination and count
the introduced ingredients as jointly explained. The covariance diagnostic
remains useful on its own, but further source-formula corrections are not
the next research objective.
