# Public records versus coherent observer-reference access

Date: 2026-09-07. Checked information-theoretic control, not a new mechanism.
Follows `PUBLIC_RECORD_CUT_ROBUSTNESS.md`.

FOLLOW-UP COMPLETED: `SYMMETRY_PURIFICATION_ACCESS.md` reads the symmetry
application and distinguishes its purification sensitivity from accessible
symmetry breaking. The sector-recovery route does not derive propagation.
Next candidate: `HIGHER_FORM_RECORD_GATE.md`; old next steps below are
retained as the historical rationale.

## Primary reading and limits

[Susskind,1412.8483](https://arxiv.org/html/1412.8483), Section3 and
AppendixA: unitary measurement converts EPR correlations into GHZ records;
the proposed bridge interpretation has a nonclassical GHZ core. Erasure
with communicated outcomes can restore EPR correlations. This is direct
prior art for the broad measurement/geometry connection, not a calculated
metric or response for that core.

[Yoshida,1910.11346v1](https://arxiv.org/html/1910.11346), Sections2-5,
and the [published 2021 version](https://scoap3-prod-backend.s3.cern.ch/media/files/59936/10.1103/PhysRevD.103.046004.pdf),
SectionsVII-VIII and AppendixB: the observer participates in scrambling,
and interior partners are reconstructed through decoupling. With coherent
reference access the squared trace-norm bound scales as O(d_D^2/d_A^2);
for a fixed pure input it scales as O(d_D^2/d_A), plus scrambling errors.
These are sufficient bounds, not sharp thresholds or universal mass scales.
The published criticism concerns particular firewall resolutions; we do
not treat it as a settled rejection of ER=EPR. SectionVIII explicitly
discusses limitations outside its scrambling-time and dimension assumptions.
No redundant-memory production or emergent metric is calculated by this
decoupling theorem. The version distinction matters: the arXiv v1 does
not contain the published critical-remarks section.

## Our explicit reference-copying check

Use dimensions a,b,c,d with ab=cd and an arbitrary fixed unitary U:AB->CD.
Let B initially be maximally entangled with Bbar and A with reference R.
Choose an orthonormal label basis x on R. Define normalized branch states

    |psi_x>_(C,D,Bbar) = (1/sqrt(b))*sum_j U|x,j>_(A,B)|j>_Bbar,
    tau_x = Tr_C |psi_x><psi_x|,
    tau = (1/a)*sum_x tau_x,
    omega = I_(D,Bbar)/(d*b).

With coherent access to CR, the inaccessible complement is Bbar.
The full trace-norm decoupling diagnostic is

    epsilon_Q = ||tau-omega||_1.

Now copy the R label into a ready register E using a unitary extension of
|x>_R|0>_E -> |x>_R|x>_E. Permit recovery on CR but leave E inaccessible.
The complementary state is block diagonal:

    rho_(E,D,Bbar) = (1/a)*sum_x |x><x|_E tensor tau_x.

Its required decoupling diagnostic is exactly

    epsilon_cl = (1/a)*sum_x ||tau_x-omega||_1 >= epsilon_Q.

Here rho_D=I/d and rho_(E,Bbar)=I/(ab) exactly. No averaging approximation,
Haar assumption, irreversible collapse or postselection is used. CR's
reduced state has a classical R label, so a recovery map can use x to
choose its branch operation, but cannot exploit interlabel coherence.
Extra perfect inaccessible copies add no new label information; they do
not multiply this diagnostic. Copies can be read by separate observers.

These diagnostics vanish precisely when the respective pure global state
permits perfect extraction of a maximally entangled partner for D from the
accessible region (with sufficiently large output ancilla). Finite errors
are decoupling errors, NOT numerically equal to optimized recovery errors.
Our code does not implement a recovery optimization.

There is an exact second-moment decomposition. With r=db, set

    B_Q = r*||tau-omega||_2^2,
    B_cl = r*mean_x ||tau_x-omega||_2^2,
    V = r*mean_x ||tau_x-tau||_2^2.

Then B_cl=B_Q+V, epsilon_Q^2<=B_Q and epsilon_cl^2<=B_cl.
This is the elementary variance identity plus norm bounds. It identifies
the term a coherent-reference calculation can miss after public copying.
It is not claimed as a new decoupling theorem.

## Controls and what they establish

1. SWAP, with a=b=c=d=2: epsilon_Q=0, epsilon_cl=1, V=1.
   D retains an EPR partner in coherent R, but copying the label leaves
   only separable classical D:R correlations. C cannot repair this.
2. A four-dimensional A mapped to the four Bell states on C,D, with b=1:
   both errors vanish. A known classical Bell label allows a conditional
   local correction on C. Classical side information can suffice.
3. Generic complex unitaries: direct reductions of the full pure copied
   state agree with the block formula, and the variance and norm bounds
   hold. These are algebraic tests, not evidence for Haar universality.

Neither example is a black hole or a scrambling counterexample to Yoshida.
They prevent either blanket conclusion about classical references.

Most importantly, copying or processing the spectator reference R commutes
with U_AB. After R and its records are discarded, every AB/CD observable
and response to interventions confined to AB/CD is unchanged. The altered
recovery criterion cannot by itself establish a change in physical causal
propagation. This is standard no-signalling, not a new gravity obstruction.

## Novelty audit and next bounded question

The distinction between conditional and unconditioned decoupling, and the
variance identity, are standard. A basis-dependent side-information
extension of a random-unitary model is insufficient for our original goal.
[Wakakuwa and Nakata, partial decoupling](https://link.springer.com/article/10.1007/s00220-021-04136-5)
already treat structured randomization with classical/quantum sectors and
explicit black-hole applications with symmetry. Introduction and setup
read; the detailed theorem and symmetry application are not yet audited.
Do not propose protected classical sectors plus random quantum blocks as
a novel mechanism without that audit.

Next: inspect the cited symmetry application,
[Black holes as clouded mirrors,2007.00895](https://arxiv.org/abs/2007.00895),
and its operational observable. Its identity is verified in the bibliography;
its actual model has not yet been read in this checkpoint.
Does a dynamically maintained public memory change a physically calculated
response, or only recovery of an existing logical subsystem? Require the
same interacting degrees of freedom to produce the record and response.
If only recovery is provided, retain it as a prior-art constraint and close
this route; do not commission another Haar or passive-copy parameter sweep.
An actual low-dimensional geometric response remains required for a
positive common-origin result. Our initial aspiration remains unmet.

Verification: six reference tests pass; combined with public-record,
full-Rabi and Hall modules, 47 tests pass in 3.383s. Full suite not rerun.
