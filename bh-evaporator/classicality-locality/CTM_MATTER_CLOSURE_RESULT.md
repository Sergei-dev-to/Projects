# A restricted CTM matter coupling fails the proposed experiment

Status: exact algebraic admission test, not a general CTM no-go or a claim
of original priority. This is a concrete calculation on the prerequisites
of the proposed common-record/geometry model, not a replacement objective.

## Model and conventions

Use the real symmetric tensor convention of
[2109.09896 Appendix A](https://arxiv.org/html/2109.09896):

    {Q_abc,P_def}=sum over all six permutation deltas,
    H^g_a=(P_abc P_bde Q_cde - Lambda Q_abb)/2,
    J^g_ab=(P_acd Q_bcd-P_bcd Q_acd)/4.

For a lapse vector u, define A(u)_bc=P_abc u_a, and W(u,v)=u v^T-v u^T.
The required gravity structure matrix is

    C(u,v)=[A(u),A(v)]+2 Lambda W(u,v).

Add one real canonical matter vector {x_i,k_j}=delta_ij, with rotation
generator J^m(V)=k^T V x. Test the restricted O(N)-covariant ansatz

    H^m_a=P_aij S_ij,
    S_ij=a k_i k_j+b x_i x_j+c(x_i k_j+k_i x_j)/2,
    H^tot=H^g+H^m, J^tot=J^g+J^m.

The letters a,b,c in S are scalar coupling constants. No additional Q-matter
terms, matter self-interactions, fields or modified constraints are allowed
in THIS test. It is not claimed to exhaust consistent couplings.

## Exact residual

Direct Poisson brackets yield

    {H^tot(u),H^tot(v)} - J^tot(C(u,v))
      = (c^2-4ab-1) J^m([A(u),A(v)]) - 2 Lambda J^m(W(u,v)).

The mixed gravity-matter antisymmetrized terms cancel. The quadratic matter
bracket supplies the coefficient c^2-4ab, and supplies no cosmological term.
The code checks the whole polynomial identity for N=2 and a pair at N=3,
including gravity-only closure and rotation covariance.

At Lambda=0, matching the unchanged algebra requires c^2-4ab=1 for generic
tensor and matter data. For nonzero Lambda this ansatz cannot match it for
all data. This is more than a failure of one chosen off-shell presentation:
there is a point ON the total constraint surface where the bracket is nonzero.

For N=2 choose, in independent-component order 000,001,011,111,

    P=(1,2,4,7), Q=(19/61,-27/61,29/183,0),
    x=(1,0), k=(0,1), Lambda=1, a=1/2, b=-1/2, c=0.

Both H constraints and the J constraint vanish exactly, but
{H^tot_0,H^tot_1}=2. No regular rewriting as a combination of these same
constraints can remove that failure. Introducing further constraints or
altering the coupling defines another model and must be analyzed separately.

## Matter response qualification

Freeze a real symmetric A(u), diagonalize it orthogonally, and consider a
mode with eigenvalue kappa. Its quadratic Hamiltonian is

    h=kappa*(a k^2+b x^2+c x k).

Its linear flow matrix, in (x,k) order, is kappa times

    B=[[c,2a],[-2b,-c]],  B^2=(c^2-4ab) I.

The closure condition gives real eigenvalues +/-kappa, not oscillations;
the quadratic form determinant is ab-c^2/4=-1/4. Thus this coupling does
not supply stable oscillator probes by simply freezing a tensor background.
This is NOT a theorem excluding physical stability after constraint reduction,
nor a claim that squeezing cannot form records. An indefinite generator may
still define unitary quantum dynamics. A relational reduction remains needed.

## Prior and consequences for the program

[1305.6389v2](https://arxiv.org/html/1305.6389), Sections 2-3 and parts of 4/6,
quantizes a scaling-constrained, zero-cosmological version. Its tensor letters
and polarization differ from the later Q,P convention. Its fuzzy-function
inner product is not a constructed physical inner product for observers.

[1302.5464](https://arxiv.org/html/1302.5464), Sections 2-7, gives the
local-Hamiltonian assumptions and ordering discussion. Neither reading
provides the physical clock/memory construction required here.

[1506.04872](https://arxiv.org/html/1506.04872), introduction, Section 2,
parts of 3.3/4 and discussion, already identifies the cosmological term as
nonlocal in its assumed continuum limit. Its wedge kernel connects arbitrary
coordinates. This literature issue is not our discovery. A spatially geometric
wavefunction phase is therefore not sufficient evidence of local causal
matter dynamics in that phase.

Do not install independent oscillator meters into the later model using this
ansatz. We also read Section 11 of
[1410.2683](https://arxiv.org/html/1410.2683). Its higher-N construction fixes
extra tensor components, changes a wavefunction by a fractional power, and
gives Lambda=-4A^2. Positive Lambda requires imaginary A in this construction.
The paper explicitly leaves its converse unsettled. This is a solution-
generating relation, not a demonstrated unitary reduction to dynamical matter.
It does not justify the desired physical interpretation of the extra indices.

There is one further concrete geometric question before shelving this model.
The introduction of [2104.11845](https://arxiv.org/html/2104.11845), now read,
explicitly identifies the disagreement between assigning spatial geometry to
Q and assigning it to P in earlier work. Its saddle-point analysis supplies
a possible way to relate them in selected states. NEXT: read Sections 2-5
and use its actual saddle equations to evaluate the deformation structure
C(u,v). Determine whether spatial locality reconstructed from Q also gives
local deformation structure for the associated P, with the cosmological
term retained. Do not identify a wavefunction phase with a classical trajectory
without checking its semiclassical domain and canonical normalization.

This would still be a prerequisite, not public-record emergence. A positive
answer would justify looking for physical subalgebras/matter in that regime;
a negative answer would stop this proposed realization. No common mechanism
or novelty has been established by the present obstruction.

## Reproduction

    python -m unittest test_ctm_matter_closure
    python ctm_matter_closure.py

SymPy exact polynomials, with multiplicities 6,2,1 for all-equal, two-equal,
and distinct tensor indices. Seven tests cover the identities, an explicit
on-shell failure, and the frozen-mode discriminant. No tensor sampling,
physical propagation simulation or public-record experiment is claimed.
50 combined focused tests passed in 2.882s. Full historical suite not rerun.
