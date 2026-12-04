# Operator barriers: a common variable is not yet a public record

Date: 2026-09-07. Primary-source gate completed; no new wall simulation.

Read [Kovacs et al., 2408.01545v3](https://arxiv.org/html/2408.01545v3),
Sections 4.1-4.4 and the accessible text of 5.2, including limitations.
One-site Clifford walls share a Pauli subspace, while some interfering
wider walls have no shared internal subspace of this kind. The paper
already derives operator barriers, local charges and entanglement limits.
Its stability result allows unperturbed wall sites; generic rotations
there destroy the barrier. The one-dimensional lattice is supplied.

Our inference: a common commuting observable identifies what could be
recorded, not whether the actual initial states and dynamics produce
readable copies. With a conserved wall label z, a controlled product
unitary U=sum_z |z><z| tensor U_L,z tensor U_R,z has no cross-wall
signalling, but side states proportional to identity have no label
contrast at all. Pure ready states can behave differently. This elementary
control is not a new theorem and warrants no separate simulation.

Two adjacent proposals also have direct precedents:
[Mirkin and Wisniacki, 2109.01922](https://arxiv.org/abs/2109.01922)
studies localization and Darwinistic redundancy;
[Patil et al., 2305.06371](https://arxiv.org/abs/2305.06371)
uses Hamiltonian Zeno dynamics to protect fragmentation. Their abstracts
and available primary search excerpts were read; full derivations were
not audited here. Do not label either broad connection as new.

The algebraic causal-classicality proposal also overlaps the previously
reviewed Ormrod work; see `SPIN_RECORD_RIGIDITY.md`. An exact shared-center
argument would revisit that territory, not bypass it.

## Decision

No calculation of known Clifford walls is commissioned. The actual next
test is native record production by a single microscopic transport term,
including its readiness and non-recording transport controls. Results and
the subsequent direct prior-art correction are in
`BREAKDOWN_NATIVE_RECORD_GATE.md`. This is still a test of a necessary
physical connection, not a substitute goal of exhibiting any barrier.
