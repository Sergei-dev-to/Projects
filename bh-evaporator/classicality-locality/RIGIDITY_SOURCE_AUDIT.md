# Rigidity, protected subsystems, and gravitational sourcing

Date: 2026-09-07. Status: literature audit and analytical selection criteria.
No new common-emergence mechanism or original priority established.

## Protected subsystems: what the proposal establishes

Read Kribs/Markopoulou [gr-qc/0510052](https://arxiv.org/html/gr-qc/0510052),
Sections 3-5 and Appendix. The starting structure is a directed information
network with Hilbert spaces and channels. Theorem 1 characterizes a
subsystem evolving by an element of a supplied unitary group representation.
The paper explicitly says the symmetry is encoded, not yet emergent, and
leaves interactions and approximate protection for future work. Its example
is a collective-rotation protected multiplicity subsystem. This is quantum
information preservation, not redundant public classical information.

Read Gresnigt/Marciano/Zappala
[2106.01332](https://arxiv.org/html/2106.01332), the interaction discussion
at the end of VI and Sections VII-VIII. Additional handle attachments permit
topological braid interactions beyond the protected evolution. The authors
explicitly leave process amplitudes and a complete dynamical theory open.
The relation to the gravitational Hamiltonian constraint is proposed, not
derived there. This does not supply a unitary record-generation model.

Decision: do not implement another chosen protected code. Our existing
`CENTRAL_RECORD_RECOVERY_GATE.md` already distinguishes a recoverable
center from a redundantly recoverable classical record. Protection,
publicity, and effective interactions must be checked separately.

## A direct predecessor of the common-rigidity aspiration

Dreyer [0710.4350v2](https://arxiv.org/html/0710.4350), Sections 4-5,
explicitly connects rigidity-based classicality with the gravitational
effect of bound objects. A gradient energy for an order parameter and
specified object boundary values lead to a proposed inverse-square force.
Equality of inertial and gravitational masses remains conjectural.
This is unusually close to our aspiration, and is prior art for the
connection, not evidence that we independently discovered it.

Read Dreyer [1203.2641](https://arxiv.org/html/1203.2641), Sections III-V.
The gravitational constant is inferred using an assumed electromagnetic
shell momentum analogy. In the paper's notation C=2*m_grav/(3*a), G=C^-2.
The discussion explicitly acknowledges possible species and energy
dependence. This is not a microscopically verified universal constant.

Read [quant-ph/0611076](https://arxiv.org/html/quant-ph/0611076), Sections
3-4. Classicality is defined through positive free-energy curvature and
interpreted as rigidity. An environment drives an ordering transition and
supplies its apparent randomness. There is no quantitative derivation of
redundant records in this account.

Read the linked [quant-ph/0603202](https://arxiv.org/html/quant-ph/0603202),
Sections III-IV. Randomizing devices and differing environment microstates
are used to challenge the usual linearity argument. A measurement-outcome
map and an environment ensemble are introduced. Phase and exchange
symmetries give equiprobability for equal amplitudes; unequal amplitudes
are referred to earlier work. Do not treat this as a closed dynamical
calculation of measurement records or gravity.

## Independent check: environmental variation does not remove linearity

For every fixed initial apparatus/environment microstate e, define

```
A_e = U(|0> |e>),      B_e = U(|1> |e>)
W_e = U(|+> |e>) = (A_e+B_e)/sqrt(2).
```

It is unnecessary to physically repeat the identical e. These are three
inputs to the same linear operator. If P_0 and P_1 are orthogonal pointer
sectors and calibration gives squared leakage at most delta for BOTH
inputs at this e, then for delta<1/2 the reverse triangle inequality gives

```
||P_0 W_e||^2 >= (sqrt(1-delta)-sqrt(delta))^2/2
||P_1 W_e||^2 >= (sqrt(1-delta)-sqrt(delta))^2/2.
```

Suppose e is sampled from an input-independent ensemble and each calibration
has mean leakage at most epsilon. Markov's inequality and the union bound
give a set of measure at least 1-2*epsilon/delta where both inequalities
hold. For example epsilon=1e-4 and delta=.01 give measure at least .98 and
weight at least .4005 in each of the two sectors.

This is standard measurement-linearity reasoning, not a new theorem. It
does NOT reject a unitary account of branch-relative public records, and
does not motivate adding collapse to our program. It rejects the specific
inference that changing environmental microstates by itself eliminates
the linearity issue. A successful shared mechanism may leave the global
state coherent while producing locally accessible records, as required
throughout our program.

Related prior literature located: Bassi/Ghirardi
[quant-ph/0009020](https://arxiv.org/abs/quant-ph/0009020). Its full proof has
not been audited here; our elementary bound above does not rely on it.

## The physically relevant distinction

Positive local restoring curvature and spatial gradient stiffness are not
the same coefficient. In a local quadratic description,

```
F = integral [K*(grad theta)^2/2 + mu2*theta^2/2 - J*theta] d^3x
(-K*Laplacian + mu2) theta = J
ell = sqrt(K/mu2),       when K>0 and mu2>0.
```

For a point source, the Green function is exp(-r/ell)/(4*pi*K*r). A stable
restoring potential therefore gives screened response, not automatically
Newtonian range. Conversely, setting mu2=0 leaves a gapless mode but does
not establish a nonzero monopole source proportional to inertial mass.

This is NOT a no-go theorem against order-based gravity. A broken continuous
symmetry can have massive amplitude fluctuations and gapless directional
fluctuations simultaneously. Gradient rigidity can stabilize spatial order
without a mass for uniform rotations. The question is WHICH mode carries
the proposed geometry and HOW actual bound objects source it. Specifying
the object boundary value by hand does not answer that source question.

None of this elementary response theory is claimed as novel. Its use here
is to choose a test of the actual classicality/gravity link rather than
another simulation of records in an assumed geometry.

## A concrete possible evasion, to audit next

Located Girelli/Liberati/Sindoni
[0807.4910](https://arxiv.org/abs/0807.4910), abstract only: single-condensate
analogue gravity is short-range. Located
[1407.7896](https://arxiv.org/abs/1407.7896), abstract only: a relativistic
condensate gives an effective Nordstrom equation in a suitable limit.

Read Sindoni [1011.4411](https://arxiv.org/html/1011.4411), introduction,
parts of II, and VII.2-VII.3. Its symmetric multicomponent system has a
gapless common phase mode, proposed as a long-range gravitational potential.
The source equation uses the imaginary part of fluctuation expectation
values; equality of couplings within a massive multiplet is claimed.
The source and response claims, rather than just the zero eigenvalue of
the static fluctuation matrix, are the next gate.

Two specific checks govern the next calculation:

1. Reconstruct the physical bosonic Bogoliubov matrix from the Hermitian
   Hamiltonian. A common constant condensate phase must not change its
   spectrum. A first sign check is verified below; reconstruct the full
   physical coupling before assessing the Newtonian interpretation.
2. Evaluate the imaginary source for localized, stationary massive
   quasiparticles with no imposed current or external phase reference.
   A Poisson operator with a vanishing mass source is not Newtonian gravity.

For a single real homogeneous block, the basic consistency control is

```
K(theta) = [[a, b*exp(2i theta)], [-b*exp(-2i theta), -a]]
K(theta)^2 = (a^2-b^2) I.
```

This has an indefinite Nambu metric and must not be tested by demanding
ordinary matrix Hermiticity. Physical Hamiltonian Hermiticity instead
requires K^dagger*Z = Z*K. Spatial phase gradients can have observable flow
effects even when a constant common phase is unobservable.

Executed the symbolic control using SymPy. Both identities above pass.
The alternate linearization with lower-left entry -b-2i*b*theta, rather
than -b+2i*b*theta, has

```
K_bad^dagger*Z - Z*K_bad = [[0,-4i*b*theta],[-4i*b*theta,0]].
```

Downloaded the v1 PDF, extracted equations 140-142, and rendered/viewed
page 20: the lower-left entry in equation 142 really is -beta-i*q*Phi.
The printed block therefore fails this physical consistency check for
real nonzero q*Phi. This can be a conjugation typo; it is NOT by itself a
refutation of the underlying Hermitian many-body Hamiltonian or a priority
claim. The next task is the corrected observable response and source, not
another demonstration of the typo.

No new simulator is justified until those checks and the physical source
state are specified. Supplied laboratory space remains a limitation; a
successful analogue test would still not derive locality or GR. It would
test an actual proposed mechanism connecting ordered quantum matter with
long-range gravitational response, which the original aspiration needs.
