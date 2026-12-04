# Expanded receivers and an exact harmonic-chain control

Status: verified access audit and negative relevance test for the strongest
record benchmark. No original common-emergence mechanism established.

## Enlarging the receiver

For a rank-two spectral block P, define the three traceless matrices
B_i=P X_i P-Tr(P X_i)P/2. Their six Gram invariants are Tr(B_i B_j),
with a factor1/2 for diagonal entries. Where the three internal vectors
are independent, they describe local intrinsic block shape up to rotation
and a discrete orientation choice. They exclude block centers and links.

`fuzzy_sphere_block_receivers.py` implements their full gradients,
including the Frechet derivative of P(X3). Finite differences at generic
perturbed matrices and full gauge rotations check these derivatives.
The six gradients have rank6 at the sphere. Their minimal cotangent
duals define six canonical modes per cap in the leading physical algebra.
The two separated N6 caps commute to floating precision, and contain
the earlier single-spacing canonical pairs.

Adding the three block traces expands each cap to nine canonical modes.
The phase bound stays small and label accuracy improves. However, the
cross-cap canonical bracket is now .5, not zero. The traceless global
matrix constraint produces this obstruction, already encountered in the
earlier receiver-admission work. The code does not report the expanded
caps as independent factors. Their combined generated algebra is treated
as access by one larger observer.

We also include the linearized block momentum contractions Tr(B_i Pi_j)
and Tr(P Pi_j). Their canonical completion contains15 modes per cap.
Some conjugate coordinates in this completion are not claimed to be
regional observables: it is a conservative SUPERSET for upper-bounding
phase access, not a new local factorization. The bound does not increase
beyond the nine-mode result in this symmetric leading setup.

## Results at N6, L32, tau1

| receiver access | cap label q error | cap phase advantage upper bound |
| --- | --- | --- |
| one spacing mode | .02562881 | 1.03219e-6 |
| six intrinsic shape modes | .02562881 | 1.03219e-6 |
| nine shape/center modes | .01378555 | 2.41967e-6 |
| fifteen-mode conservative completion | .01378555 | 2.41967e-6 |

The two nine-mode algebras do not commute. Their combined18-mode access
gives q error.00113493 and phase advantage bound5.47942e-5. This is not
independent-observer redundancy for the full expanded algebras. The
original smaller commuting record readouts are still available.

Initial label means remain identical. Phase was already largely hidden
at initial time. These remain exact statements about the common harmonic
limit, not the finite-h nonlinear regional algebra.

## Why the extra modes add little information

The longitudinal source is A=(0,0,D), with D diagonal in L3. It is
physical because [L3,D]=0. At the unit sphere and fixed Myers coupling1,
the species1 and2 terms in the Hessian action cancel: for species1,
[D,[L3,L1]]+[L3,[D,L1]]+2i[L2,D]=0. The remaining species3 action is

    K D=sum_i [L_i,[L_i,D]].

Thus diagonal species3 is an invariant physical harmonic sector. In
ordered diagonal coordinates q_0,...,q_{N-1}, its Hamiltonian is

    H_diag = (1/2) sum_i p_i^2
             +(1/2) sum_{i=0}^{N-2} (i+1)(N-1-i)(q_{i+1}-q_i)^2,
    sum_i q_i=sum_i p_i=0.

This is a weighted harmonic chain with its center-of-mass mode removed.
Its nonzero stiffness eigenvalues are l(l+1), l=1,...,N-1. These are
standard Hahn difference-operator eigenvalues: set alpha=beta=0 and use
N-1 lattice endpoint in [DLMF18.22.10-11](https://dlmf.nist.gov/18.22.ii).
Neither the spectrum nor the chain is a new physical mechanism.

The native vacuum factors between this invariant sector and its
orthogonal spectator sector. The source displacement lies entirely in
the former. For the audited cap observables, only local diagonal gaps
and block centers access that sector. The other directions add
identical spectator information for the two branches.

## Independent chain reproduction

`fuzzy_sphere_diagonal_chain.py` constructs the chain directly from its
nearest-neighbor spring weights, without the physical matrix Hessian.
It embeds the traceless diagonal coordinates into the full matrix
normal-mode basis and checks the invariant-sector identity.

At N6, the intertwining residual is6.06e-14 and the trace-projector
error1.81e-15. Independently calculated chain and nine-mode matrix
receiver label errors, cross-operator norms and phase bounds agree at
times0,.6,1,1.75 to at least twelve decimal places. The chain also
reproduces the .5 cross-receiver bracket once its center of mass is
removed. Spectra are checked for N2 through10.

The reduction explains equality beyond those sample times within the
stated harmonic sector. It does NOT identify the full nonlinear matrix
dynamics with a chain. Nor is the chain a no-locality system: it has
ordinary graph locality. It is a lower-dimensional nongravitational
control, not a non-geometric phase of the same matrix Hamiltonian.

## What this does to the program

The direct record calculation survives expanded access, but its success
does not distinguish the matrix geometry from ordinary harmonic-chain
broadcasting. More redundancy or prettier time plots in this sector
would not establish a new common mechanism. The positive benchmark
is retained as a null control, not promoted to evidence for the original
aspiration.

The next goal-facing test must involve geometry-sensitive propagation
outside this diagonal sector, together with records of the variable
changing that propagation. The earlier mixed strain/transverse-response
calculation already shows where the coupling first enters; do not
rediscover its nonzero coefficient as the new result. Combine its
operational sensitivity with the direct record channel and track both
source distinguishability L and geometric deformation epsilon.

At fixed N, epsilon=O(sqrt(h L)). Fixed L can give persistent leading
record accuracy while the two classical geometries merge as h tends to
zero. Holding a nonzero deformation instead makes L grow as1/h. Those
are different resource limits, not evidence for a universal transition.
Test whether native dynamics impose a substantive relation, rather than
choosing source states to manufacture one. A field-like common causal
response and geometry formation/selection remain unproved.

Verification: seven new access/chain tests pass in1.641s. Broader focused
test status is recorded in RESEARCH_PROGRAM.md.
