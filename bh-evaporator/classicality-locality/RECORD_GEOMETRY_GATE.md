# Records and holographic encoding: dependency gate

Date: 2026-09-06

Verdict: the first attempted diagnostic does not qualify as a test of
co-emergence. A standard fixed code accommodates record formation, but
record-dependent boundary entropy does not imply changing geometry. No new
mechanism, propagation law, or original theorem is claimed.

## 1. What we were trying to test

Candidate: one unitary dynamics might produce public classical records and
the quantum organization supporting the corresponding geometric world, with
a physical dependency between these processes rather than mere coexistence.

The proposed entry point was a tension between redundant classical records
and holographic multipartite entropies. A literature check shows that the
elementary contrast is already explicit in Hayden, Headrick, and Maloney:
their equations 8-9 give a classical copied-bit state with I3 = +1 and a
classical parity state with I3 = -1. Neither the sign contrast nor its
interpretation as redundant versus joint information is new.

Before building a larger model, test whether varying record formation in
the simplest established holographic code gives a meaningful geometric
diagnostic. The test below shows why it does not. This is a rejection of
this route to evidence, not a rejection of the original aspiration.

## 2. Established code, explicit unitary records

Use the three-qutrit secret-sharing code of Cleve, Gottesman, and Lo,
reviewed as a minimal holographic model in section 2 of Harlow:

```text
V |i> = |i_L> = (1/sqrt(3)) sum_{j=0}^2 |j, j+i, j+2i>,
```

with arithmetic modulo 3. Call the three physical factors A, B, C. The
implementation constructs a 27 by 27 unitary encoder, not just prescribed
codewords, and explicit two-factor unitary decoders.

Each individual factor has density matrix I/3 for every logical input.
Any two factors recover the entire encoded logical state. This establishes
a nontrivial access structure independently of the record calculation.
However, this access structure was chosen through V; it is not emergent.
The model has only one effective bulk site and no propagation dynamics.

Start the logical qutrit in |+> = (|0>+|1>+|2>)/sqrt(3). A recording
interaction conditionally rotates each initially blank four-level ancilla:

```text
|i> |blank> -> |i> |r_i>,
|r_i> = cos(theta) |blank> + sin(theta) |i>,
<r_j|r_i> = cos(theta)^2 = c  for i != j.
```

Here the blank state and three label states are orthogonal. Each conditional
rotation is unitary. After N such interactions and the code encoding,

```text
|Psi> = (1/sqrt(3)) sum_i |i_L> |r_i>^tensor(N).
rho_L = [q ones(3,3) + (1-q) I]/3,  q = c^N.
```

This can also be interpreted as monitoring the encoded logical observable;
that monitoring need not be boundary-local. Locality is not derived.
The larger state stays pure. No fundamental collapse is introduced.

A concrete single-fragment readout measures the label/blank basis. A label
outcome identifies i, and a blank outcome is guessed uniformly; its success
probability is 1 - 2c/3. We also calculate the Holevo information, but do not
equate the Holevo bound to achievable information for imperfect records.
At theta = pi/2 each fragment is an independently perfect record.

## 3. The apparent geometry signal is bulk entropy

For every logical state rho, the known code entropy identities are

```text
S(A) = S(B) = S(C) = log2(3),
S(AB) = S(AC) = S(BC) = log2(3) + S(rho),
S(ABC) = S(rho).
```

Therefore

```text
I3(A:B:C) = -2 S(rho).
```

Recording increases S(rho_L) from 0 to log2(3), so I3 goes from 0 to
-2 log2(3) = -3.169925 bits. It would be wrong to call this an increase in
geometric organization on the basis of the entropy sign. After subtracting
the explicitly recoverable bulk entropy, the code's area term remains
log2(3) = 1.584963 bits. The same pair decoders work at every recording
strength, and all single factors remain unable to recover the logical state.

| Quantity | No recording | Perfect recording, N = 3 |
| --- | --- | --- |
| Single-fragment explicit readout success | 1/3 | 1 |
| Single-fragment Holevo information | 0 | log2(3) |
| Encoded logical entropy | 0 | log2(3) |
| Boundary I3 | 0 | -2 log2(3) |
| Code area term | log2(3) | log2(3) |
| Minimum boundary factors for code-state recovery | 2 | 2 |

Recovery here means recovery of the logical state after monitoring, not
recovery of its initial coherence without the environment. At perfect
recording, conditioning on any record gives a pure codeword with I3 = 0;
its code area and access structure are again unchanged. Conditioning is not
a new physical collapse postulate.

These are code analogues of the area-plus-bulk-entropy formula. Pure leading
RT monogamy should not be applied indiscriminately to exact entropies that
include bulk entropy. Also, negative I3 alone is not an entanglement witness
or a sufficient condition for a geometric dual: the classical parity
distribution in the cited paper already supplies a counterexample.

## 4. Same full reduced channel, different public records

Use three qutrits for the environment in both versions, holding its dimension
and declared fragment partition fixed. Consider two recording isometries:

```text
Public:  |i> -> |i_L>_ABC |i i i>_E1E2E3.
Private: |i> -> |i_L>_ABC V_E|i>_E1E2E3.
```

V_E is another instance of the same three-qutrit encoder. Both maps are
isometries extendable to unitary evolution with blank ancillas. They are
explicitly different, designed recording interactions; no claim is made
that an autonomous Hamiltonian naturally chooses between them.

For both maps the conditional environmental states are orthogonal, so the
boundary channel for EVERY logical input is identical:

```text
rho -> V diag(rho) V^dagger.
```

This is checked on all nine matrix units and independently on a maximally
entangled reference input. It is stronger than equality for one specially
chosen boundary state.

Yet the environmental access structures differ:

| Environmental access | Public version | Private version |
| --- | --- | --- |
| Any one fragment | Perfect label, log2(3) bits | No label information |
| Any two fragments | Perfect label | Perfect label |
| Disjoint perfect record fragments | Three singleton records | No two disjoint authorized groups |

For the private version, each conditional single-fragment state is exactly
I/3. Thus optimizing the measurement basis cannot reveal the label. The
distinction is not an artifact of choosing an inconvenient readout. All
statements are relative to the declared physical fragment partition.

The two dilations are related by an environment-only unitary on their used
subspaces. This is precisely why they cannot be distinguished from the
boundary channel alone. They can be specified as distinct formation circuits,
but they could also be implemented as encoding records afterward. Consequently
this comparison is NOT evidence that changing a physical record-production
mechanism leaves a dynamical spacetime unchanged. It proves that the boundary
channel, fixed code, and entropy criteria do not determine public redundancy.
No claim about complete multitime processes with environmental feedback is made.

## 5. Review against the aspiration

Established by this calculation:

1. Record production and a holographic-code entropy signature can change
   together without any change in the code's geometric access structure.
2. The same complete reduced boundary channel can accompany public or
   privately encoded environmental information.
3. The proposed entropy/sign comparison therefore cannot establish the
   required dynamic dependency.

Not established: that record formation and spacetime geometry are physically
independent in a theory where geometry can respond. The code is fixed by
construction, so using it to claim this would build the negative answer in.
It also does not show that the public pointer label selects a geometric
alternative: i is a matter-like logical label in this example, not a geometry.

The original hypothesis would require the record-producing dynamics to
participate in selecting or changing the encoding/area/causal structure,
with a separate diagnostic of those changes. Inserting an i-dependent code
by hand and then recording i would merely build in the positive answer.

Accordingly, this attempt stops at a failed diagnostic gate. Do not extend
the fixed-code scan, call the result a weaker version of co-emergence, or
claim that the common-origin hypothesis has been tested and refuted. A
dynamical model with an independently justified connection is still missing.

## 6. Literature and novelty

- [Hayden, Headrick, Maloney, Holographic Mutual Information is Monogamous](https://arxiv.org/html/1107.2940v2),
  equations 8-9 and section 6.2: the redundant classical example, a classical
  negative-I3 example, and the limits of applying leading geometric entropy
  relations. Full relevant HTML sections checked.
- [Harlow, The Ryu-Takayanagi Formula from Quantum Error Correction](https://arxiv.org/html/1607.03901v2),
  section 2: the exact code, pair recovery, entropy identities, and their
  area/bulk interpretation. Section 5 and appendix A already separate center
  randomness from within-block quantum entropy. Full relevant HTML checked.
- [Cleve, Gottesman, Lo, How to share a quantum secret](https://arxiv.org/abs/quant-ph/9901025):
  origin of the secret-sharing construction; abstract and its reproduction in
  Harlow checked here.

The controls above combine elementary consequences of these established
constructions. No original result is established by the combination. This
also limits the earlier suggestion that the entropy tension itself offered
an unexplored connection.

## 7. Reproduce and checks

```powershell
python bh-evaporator/classicality-locality/record_geometry_gate.py --output bh-evaporator/classicality-locality/record_geometry_results.json
python -m unittest discover -s bh-evaporator/classicality-locality -p "test_*.py" -v
```

[Implementation](record_geometry_gate.py), [tests](test_record_geometry_gate.py),
[raw output](record_geometry_results.json). Twenty recording parameter sets
were evaluated. Eleven new tests check explicit unitary encoders and writers,
all-pair recovery on a complete operator basis, single-region privacy,
global-pure-state reductions, equality of reference-extended channels, exact
entropy identities, and public/private fragment access. All 62 tests pass.
