# Positive-square coarse-graining gate

2026-09-10. Bounded finite-N calculation. No novelty claim, common-origin
mechanism, or large-N stability theorem is established.

## Decision

There is a genuine, reproducible second-order virtual correction to the
two-site low-energy spectrum of the SAME full-square microscopic Hamiltonian.
It is not just the already-bare same-flavor contraction. However, this clean
calculation is N=1 and L=2. It does not show that coarse-graining generates an
order-one violation of the large-N Hartree block-autonomy result.

An N=2 attempt also supplies a useful negative control: an energy cutoff that
does not factor between sites produces an apparent connected effective
diagonal even for a purely onsite perturbation. Such an entry cannot by itself
be called a generated physical density interaction. That extrapolation is
explicitly rejected here.

## Same microscopic Hamiltonian

The calculation uses

    H_N = U sum_ia p_ia^2 + g sum_ia q_ia^4
          + (lambda/N) sum_i (sum_a q_ia^2)^2
          + (gamma/N) sum_ij (sum_a D_ij,a)^2,
    D_ij,a = q_ia q_ja - s p_ia p_ja.

The squares include a=b. The i,j sum includes both orientations of an
unordered pair and the i=j terms. This is the model behind
`SquareHartreeModel`, not its flavor-excluded predecessor. U, lambda, s are
positive; gamma is small and positive. The N=1 main calculation has g=0;
the N=2 countercontrol has g=.25. They are not a fixed-parameter N-scaling fit.

Each oscillator uses the repository's truncated q and p matrices. Products
such as q^4 and D^2 are formed BEFORE symmetry restriction; there is no
projection of q or p to the even sector followed by squaring that zero
operator. Tests reconstruct the full microscopic square independently for
N=1,2, then compare its restriction with the implementation.

## Symmetry restriction and actual energy gap

The total onsite parity Pi_i flips every q_ia and p_ia at site i.
D_ij,a is odd at each endpoint, but its square and cross-flavor products are
even. Hence [H_N,Pi_i]=0 exactly. We first work in the invariant sector with
Pi_1=Pi_2=+1. This is a stated symmetry sector, NOT a claim that odd states
are high energy.

At N=1, gamma=0, U=lambda=s=1, g=0, the onsite Hamiltonian is p^2+q^4.
Let |0>, |1>, |2>, ... now denote its ordered EVEN eigenstates, not harmonic
number states. The lowest two have ordinary oscillator parity +1. At
cutoff 40 their energies are

    epsilon_0 = 1.060362090606
    epsilon_1 = 7.455697945246
    epsilon_2 = 16.261824500864.

P is the four-dimensional tensor product of the lowest two even levels at
each site. Every Q=1-P state in this symmetry sector is higher in energy:

    gap = epsilon_2 + epsilon_0 - 2 epsilon_1
        = 2.410790700977 > 0.

Thus the two alternatives at each site are not distinct conserved parity
charges. Even operators can connect them. All virtual states within the
sector above this band are retained in the denominator sums.

## Bare versus generated terms

Write H=H0+gamma V. For P states a,b and eliminated states r, the canonical
second-order Schrieffer-Wolff Hamiltonian is

    H_eff = P H0 P + gamma P V P + gamma^2 W + O(gamma^3),
    W_ab = (1/2) sum_r V_ar V_rb
           [1/(E_a-E_r) + 1/(E_b-E_r)].

Every denominator here is explicitly nonzero and negative. The standard
direct-rotation construction, not a new perturbation principle, is described
by [Bravyi, DiVincenzo and Loss](https://arxiv.org/abs/1105.0675).

For a four-state matrix define the connected diagonal functional

    J(A) = A_11,11 - A_10,10 - A_01,01 + A_00,00.

It removes constants and separate onsite contributions. Its basis is fixed
by the unperturbed onsite energy states and the canonical direct rotation.
J by itself is NOT invariant under arbitrary entangling changes of the
effective basis; an independent spectral check is given below.

At cutoff 40:

    J(PVP) =  37.9141263706             already present at first order
    J(W)   = -545.8083418214           virtual Q-sector correction.

Splitting V into its onsite square and cross-site square gives

    onsite-only part of J(W)       ~ 0 (1.3e-13)
    cross-square squared part       -193.6550558965
    onsite/cross interference       -352.1532859250.

Consequently it would be wrong to count the positive first-order number as
a newly generated interaction. The virtual correction is the distinct
gamma^2 term. It is also wrong to claim that this proves the effective
operator lies outside every reparametrization of the original Hamiltonian
family; no such closure theorem was tested.

For reference, the exact bare contraction for independent identical
parity-even flavor states at each endpoint of an unordered pair is

    <H_pair> = 2 gamma [Q_i Q_j + s^2 P_i P_j - 2s C_i C_j
                       + (s/2) k_i k_j],
    Q=<q^2>, P=<p^2>, C=<{q,p}>/2, k=<[q,p]/i>.

Cross-flavor a!=b expectations vanish in this PRODUCT preparation. The
N same-flavor terms cancel the explicit 1/N, giving O(1) total pair energy,
or O(1/N) per flavor. With O(L^2) pairs this is O(L/N) per site relative to
the leading extensive-flavor normalization. This identity is not a proof
of dynamics for correlated flavor states. In the canonical algebra k=1;
the code retains the finite-cutoff k correction rather than assuming it.

## Exact spectrum and dressing checks

Let U_low contain the exact lowest four eigenvectors at nonzero gamma,
C=P^dagger U_low, and

    B = U_low C^dagger (C C^dagger)^(-1/2).

Then B is the canonical isometry into the exact low band, P^dagger B is
positive, H_eff,exact=B^dagger H B, and the physical receiver observable is
O_eff=B^dagger (I tensor q^2) B. The corresponding physical initial state is
B|psi>. We compare this complete effective prescription with full evolution.

At cutoff 24 the perturbation norm is 4836.881630917. For gamma=.0002,
.0001,.00005 the conservative finite-matrix Weyl lower bounds on the band
gap are .47500017, 1.44237650, 1.92606466, respectively. These are positive;
the exact gaps are also checked. No cutoff-uniform operator-norm claim is
made for the unbounded continuum perturbation.

| gamma | error of H0+gamma PVP | error after gamma^2 W |
| ---: | ---: | ---: |
| .0002 | 3.70759e-5 | 1.50895e-7 |
| .0001 | 9.28778e-6 | 1.89129e-8 |
| .00005 | 2.32431e-6 | 2.36730e-9 |

Errors are spectral operator norms in the canonical effective basis. The
observed ratios are consistent with second- and third-order errors. The
exact isometry error is below 4e-15 and its intertwining residual below
1.4e-12.

As a basis-independent interaction diagnostic, use the ordered low-band
energies and define K=E3+E0-E2-E1. A Hamiltonian that is a sum of two
independent two-level Hamiltonians has K=0. At gamma=.0001, cutoff 24:

    K(exact) = 0.00378639839178
    K(PHP)   = 0.00379184929749
    K(SW2)   = 0.00378638442590.

The high-sector correction changes actual band energy differences, not
merely a scalar or a displayed diagonal convention. It renormalizes an
interaction already present at first order; it does not discover an
otherwise absent finite-N interaction.

For time .7 and logical initial amplitudes (1,1,i,-i)/2, using the dressed
observable and state reproduces the full q_B^2 expectation within 2e-13.
At gamma=.0001, forgetting observable dressing instead produces an error
of 4.64e-4. This explicitly exhibits why matching H_eff alone is insufficient.

All these states and observables remain parity-even. However, B generally
entangles sites: arbitrary logical preparation in its image is not thereby
a strictly onsite physical preparation. No separately controlled local
Ramsey intervention, large-N receiver signal, or violation of the existing
even-source Hartree autonomy theorem is claimed.

## N=2 projection countercontrol

For N=2, U=lambda=s=1, g=.25, use the exact interacting onsite H0. Its first
two total-even levels do NOT make an isolated tensor-product band. Therefore
we include every product energy at or below twice the first excited onsite
energy, and eliminate only higher energies. At cutoff 12 this true spectral
band has dimension 8, not 4; at coarser cutoffs it even changes dimension.

The code reports only four target entries of that enlarged effective matrix.
They are NOT a closed qubit Hamiltonian, conditional eigenenergies, or a
physical remote-response calculation. The onsite-only contribution to their
J(W) is about 2.185 at cutoff 12, even though the microscopic onsite-only
Hamiltonian is manifestly autonomous. The projection boundary determines
which virtual onsite transitions are retained at different spectator
energies. This creates a misleading connected entry without any physical
cross-site interaction.

Distinct-flavor virtual terms are nonzero in this same projected matrix,
but neither those entries nor this incompletely converged cutoff scan can
establish an induced large-N density channel. The onsite countercontrol
prevents that inference. This is a stopped extension, not a second success.

## Scaling and next gate

Each microscopic cross-flavor vertex has a 1/N prefactor, but there are
N(N-1) flavor pairs. Second-order contributions require the actual matrix
elements, interference, gaps, retained low modes and normalization; one
cannot infer their total scaling from the vertex prefactor alone. This
bounded calculation does not settle whether the virtual correction is
suppressed or survives in the extensive-flavor Hartree regime.

Even the clean N=1 product-band gap does not persist with L: for a full
product of two-level sites it would be

    gap_L = epsilon_2-epsilon_0 - L(epsilon_1-epsilon_0),

which is already negative at L=3. The two-site SW result therefore cannot
be promoted to an L-uniform low-band theorem. A controlled local elimination
or energy-window effective theory with matched local operations is needed.

The next useful task is an N-uniform, observable-matched elimination in a
specified low-excitation sector. It must pass the onsite-only control before
being interpreted as failure of block autonomy. Increasing the present
non-product-band scan is not that task.

## Verification

Files: `square_coarse_graining_gate.py`, `test_square_coarse_graining_gate.py`,
and `square_coarse_graining_gate_results.json`. No shared model was edited.

    python -m unittest test_square_coarse_graining_gate test_relative_locality_square_model
    python square_coarse_graining_gate.py --output square_coarse_graining_gate_results.json

Nine new tests plus ten existing square-model tests: 19 passed in .806s.
The N=1 coefficients at cutoffs 32 and 40 differ by less than .001 at first
order and .01 at second order. These are floating-point residual and
convergence diagnostics, not interval certificates or a continuum proof.
