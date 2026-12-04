# Return to the common-mechanism question

Date: 2026-09-10. Bounded archive, primary-literature, and analytical check.
No positive common-emergence mechanism or novelty claim established.

## 1. Correct the logical target

The aspiration is that one physical unitary process produces public classical
records and geometric/causal organization. It does NOT require that record
redundancy alone imply locality, that either property be impossible without
the other, or that their operational thresholds coincide exactly.

Counterexamples to those stronger implications remain useful controls. They
do not decide the common-cause hypothesis. Improving a locality-persistence
bound also does not supply the missing common cause.

The next positive target should be a physical regime or phase in which the
same interactions organize propagation and produce records. It is legitimate
to specify a Hamiltonian and a physically motivated class of deformations.
It is not legitimate to supply a desired adjacency or conditional access map
and attribute its consequences to spontaneous emergence.

## 2. Archive exclusions actually checked

The independent archive audit found no already-specified positive bridge
awaiting only implementation. In particular:

- BRIDGE1_ZENO.md and PUBLIC_LOCALITY_STABILITY.md already connect recording
  to kinetics and show remote conditional-energy feedback despite records.
- RECORD_STABILIZATION_MECHANISM_GATE.md tests geometric preference, not just
  coherence suppression. Its uniform monitoring has no shortcut preference.
- RECORD_ORBIT_AMBIGUITY_GATE.md preserves passive record histories while
  changing intervention structure; copying controller settings did not cure it.
- VIRTUAL_GRAPH_SHORTCUT.md already tests the tempting matter-overlap repair.
  Suppressed real graph changes need not eliminate virtual matter transport.
- Harmonic matter backreaction can favor disconnected cliques over a matched
  cube. Neither this sign control nor unitality excludes every metastable phase.

Do not restart these as newly proposed mechanisms.

## 3. Updating independent records does not close the gap

A separate theoretical audit strengthened the usual passive-memory control.
Take N data bits in quantum superposition. Reversible bounded-depth CNOT
layers update their values; CNOTs then copy each value into r fresh registers.
Retain all output registers. The joint map is unitary:

    sum_x c_x |x>|0>
      -> sum_x c_x |F_t(x)> product_(s<=t,i) |F_s(x)_i>^(tensor r).

Each F_s is invertible. There are N independent variables, exact current
records, stable past records, and O(r) interactions/fresh registers per
variable per cycle. The supplied update graph may be an expander, not a
lattice. A suitable bounded-degree schedule spreads a source change to
order N variables in order log N cycles while retaining all input bits.

This is elementary circuit physics, not a new theorem or autonomous
finite-reservoir model. It shows that active record refresh and per-variable
resource bounds do not select an approximately Euclidean spatial network.
An expander still has graph-distance causality. Exponential neighborhood
growth alone is not a no-go for all finite-dimensional curved geometries.
Do not make a subextensive-interface law a universal gravity requirement.

## 4. A direct check in the existing native Hartree model

No new simulator or microscopic model was introduced. Let L>=4, use the
existing onsite oscillator cutoff d>=3, and set

    |+> = (|0>+|1>)/sqrt(2),  |-> = (|0>-|1>)/sqrt(2),
    |cat> = (|+>^(tensor L)+|->^(tensor L))/sqrt(2).

Each carrier has an orthogonal sign record of the same branch. Globally the
state is pure and parity-even. Its offdiagonal covariances are Q_ij=1/2 and
P_ij=0. Consequently the native Hartree generator has a nonzero pair coupling
between every carrier pair, without adding a recording bath.

Rotate n_A source sites by exp(-i theta Pi_a/2), where Pi is onsite parity.
For an untouched receiver b the exact initial derivative is

    d<Pi_b>/dt at t=0 = R n_A sin(theta) cos(theta).

Here R is the Hartree coupling, not a redundancy count. Each source-receiver
pair has Q_ab=cos(theta)/2, <p_a q_b>=sin(theta)/2. The commutator of its
-R cos(theta) p_a p_b term with Pi_b gives the positive contribution above.
All onsite even terms, including the density potential, commute with Pi_b.

Independent evaluation using HartreeModel(4,3,coupling=.7,
non_gaussian=.7,density=.4), theta=.3, gave:

| Rotated sites | Initial receiver slope |
| --- | --- |
| 1 | .19762486568826187 |
| 2 | .39524973137652397 |
| 3 | .5928745970647853 |

These agree with the formula within 2e-15 in ordinary floating arithmetic.
For R=rho/(L-1), a fixed source fraction gives an order-one slope, whereas
one source gives order 1/L. The collective intervention has growing cost.

Critical limitations: this is a derivative, not a uniform finite-time
signalling theorem. Records are perfect initially, not certified persistent
uniformly in L. Pi is complementary to the sign record, not that record's
population. No joint finite-flavor/site limit is established. The nonlinear
evolution of a mixture is not an average of independently evolved branches.

Most importantly, L carriers encode ONE fact. Dense carrier couplings do not
prove nonlocality between distinct emergent objects. Product cats encoding
independent facts instead give autonomous Hartree blocks, but no propagating
geometry or selection of those blocks. Raw carrier covariance is therefore
not an adequate substitute for a geometry/response diagnostic. This example
overlaps the archive's covariance-activation logic; it is not a new mechanism.

## 5. Relevant literature boundary

[Operational quantum mereology](https://arxiv.org/html/2212.14340v5), sections
3-5, selects observable algebras by low scrambling within an admitted family
of operational resources. It does not derive redundant record publication.

[Mereological quantum phase transitions](https://arxiv.org/html/2510.06389)
studies sensitivity of the minimizing algebra to Hamiltonian parameters.
Thus rigidity of subsystem organization is already a research framework.
Its algebra-space metric is not physical spacetime, and minimization over a
supplied algebra family is not itself a dynamical record-producing mechanism.

[Soulas, Franzmann and Di Biagio](https://arxiv.org/html/2512.07468), section
3.3, gives a Hamiltonian-plus-state uniqueness construction. An existence
property involving entropies of all polynomially generated vectors does not
give a finite-access physical selector. None of these three readings admits
a new positive candidate on its own.

## 6. Decision: what would count as the next positive step?

Require a candidate microscopic interaction before starting a new simulator.
Its first calculation must identify why a geometric propagation regime is
favored or protected against specified nongeometric competitors. Degree,
connectivity, energy, and interaction budgets must be compared fairly; a
single chosen lattice or a frozen state is insufficient.

Then use the SAME microscopic interactions and dynamical state to calculate
fragment-accessible records of the organizing variables. No independent
copying apparatus added solely to make the second diagnostic pass. Geometry
may develop before its records become accessible; equal onset times are not
an admission requirement. Both still need an explicit common physical cause.

Finally vary symmetry-allowed Hamiltonian terms and the initial preparation.
The hoped-for rigidity is persistence of the common regime over a justified
class, not independence from all Hamiltonian choices. Include actual response,
virtual channels, nongeometric competitors, and record-free controls.

No candidate passed this admission test in the present round. The transport
certificate and published-calculation corrections remain parked as side work.
This checkpoint improves the question and its controls; it is not a positive
physics breakthrough. No new code, full test suite, or follow-on scan was run.
