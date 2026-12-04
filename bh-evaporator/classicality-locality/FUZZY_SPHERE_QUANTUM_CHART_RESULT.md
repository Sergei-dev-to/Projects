# Quantum source admission: the local singlet Hamiltonian

2026-09-07. Exact local coordinate identities and finite-matrix checks.
No global gauge fixing, public-record channel or original common-origin
mechanism has been established. This completes the next kinematic check
needed after FUZZY_SPHERE_ISOLATED_BRANCH_RESULT.md.

## Why the classical projection was insufficient

The full Cartesian singlet Hamiltonian is

    H=-Delta_X/(2*N)+N*V(X)

on gauge-invariant wavefunctions with the original Cartesian inner product.
The preceding classical reduction removed gauge velocity. Quantizing its
remaining coordinates with a flat measure is NOT automatically the same
operator. We now derive the local measure and ordering from Cartesian
coordinates, not by adding an arbitrary radial kinetic completion.

[Pavel, 2112.06248v1](https://arxiv.org/html/2112.06248), Introduction,
Section2 and Section3.1 read, provides direct prior: its general linear
gauge reduction retains the Faddeev-Popov determinant in both the singlet
inner product and the ordered Hamiltonian. Its later flux-tube choice is
different from ours. The kinetic construction applies independently of our
gauge-invariant cubic potential. We do not claim novelty for this reduction.
The older Dirac-versus-reduced-quantization paper found through INSPIRE
was only an abstract lead, not a second completed primary read.

## Local coordinates and measure

Let d_g=N^2-1, D=3*d_g and p=D-d_g. In the trace-orthonormal Cartesian
matrix coordinates, choose orthonormal columns W spanning gauge tangents
at L_i and E spanning their perpendicular complement. The first column
of E is L/||L||, with

    C=||L||^2=N*(N^2-1)/4,
    q_0=sqrt(C)*kappa,
    X=E*q=kappa*L+A.

The slice is linear: W^T*X=0. For gauge tangent matrix G(X), whose columns
are i[T_a,X_i], define

    F=W^T*G(X), B=E^T*G(X), I=G(X)^T*G(X).

F and B are linear in q. In a regular local patch with det(F) nonzero,
the coordinate-change Jacobian and physical kinetic metric are

    mu(q)=abs(det F),
    h=1-B*I^(-1)*B^T,
    h^(-1)=1+B*(F^T*F)^(-1)*B^T.

The identity det([E,G]^T[E,G])=det(F)^2 directly checks the measure.
Equivalently mu=sqrt(det I)*sqrt(det h): removing the constant Haar
group integral does not remove the configuration-dependent orbit volume.

Restriction of the original Cartesian Laplacian to invariant functions is

    Delta_phys=mu^(-1)*partial_a[mu*h^(ab)*partial_b],
    H_phys=-Delta_phys/(2*N)+N*V(E*q).

This is an exact LOCAL expression, not an expansion in A. The metric and
Jacobian are computed directly from finite matrices. A regular determinant
alone does not prove global uniqueness of the gauge representative.
Chart boundaries or Gribov copies must not be interpreted as physical
information horizons.

## Checks against unreduced physics

For arbitrary small nonradial displacements, the implementation verifies:

- The full coordinate-change Jacobian and classical kinetic projection.
- The analytic divergence/drift against numerical differentiation.
- Delta_phys ||X||^2=2*D, not 2*p.
- Delta_phys ||X||^4=4*(D+2)*||X||^2.
- Delta_phys V=4*N*||X||^2 for this three-matrix potential; the cubic is
  harmonic. Restricted gradients/Hessians come from independent matrix
  commutator differentiation.
- The invariant Gaussian ground state of the Cartesian oscillator has
  energy D/(2*N) under (-Delta+||X||^2)/(2*N), as in the unreduced theory.

The last control is an auxiliary oscillator identity, not the fuzzy-sphere
zero-point energy. The actual sphere has gauge-orbit zero directions and
a different potential. These checks prevent confusing fewer physical
coordinates with an unweighted Laplacian in fewer dimensions.

## Why a radial-only measure correction is inadequate

At A=0, B=0 and mu is proportional to kappa^(d_g). The radial piece of
the weighted operator is

    -(1/(2*M_kappa))*[partial_kappa^2+(d_g/kappa)*partial_kappa],
    M_kappa=N*C=N^2*(N^2-1)/4.

Conjugating only that piece to flat radial measure would yield
d_g*(d_g-2)/(8*M_kappa*kappa^2). But the full mu also depends on A;
its second nonradial derivatives cannot be omitted when conjugating the
full Hamiltonian by mu^(1/2). With ell=log(mu), the complete scalar term is

    Q_mu=(1/(4*N))*partial_a[h^(ab)*partial_b ell]
         +(1/(8*N))*(partial_a ell)*h^(ab)*(partial_b ell).

The flat-measure Hamiltonian is then

    H_flat=-(1/(2*N))*partial_a[h^(ab)*partial_b]+Q_mu+N*V.

For N=2 the slice is a real symmetric 3x3 coefficient matrix M, and
mu is proportional to det(tr(M)*1-M). At the sphere M=kappa*1/sqrt(2),
this gives exactly Q_mu=-3/(16*kappa^2), while the radial-only expression
would be +1/(8*kappa^2). The determinant identity and complete scalar are
verified independently, including numerical conjugation of the weighted
operator. This is an operator-ordering correction, NOT a new attractive
force or emergent gravity.

Direct finite-matrix values of kappa^2*Q_mu at A=0 are -0.1875,
-0.2222222222, -0.234375 and -0.24 for N=2,3,4,5. No extrapolated
closed form for all N is promoted here. Nor does Q_mu by itself determine
stability: the metric kinetic operator and physical measure are part of
the same unitarily equivalent description.

## What this admits and what it does not

There is now a native local quantum operator, including its inherited
inner product, against which a radial-source approximation can be checked.
An ad hoc flat radial completion is unnecessary. The slice remains regular
at the sphere's finite-radius thermal and isolated radial endpoints;
neither endpoint is a gauge-coordinate singularity.

This does not yet specify independently accessible observers. Coordinates
in a globally fitted gauge frame are not automatically localized receivers.
A local transformation to flat measure can help define a computational
factorization, but it cannot by itself establish operational locality,
autonomous readout or public redundancy. No partial trace is advertised as
physical until its observable algebra and domain are specified.

## Next bounded calculation

Implement a common-Hamiltonian radial wavepacket plus physical-mode
benchmark, with the approximation measured against the operator above.
Begin at zero temperature to avoid silently adding a purification or a
fixed-T reservoir. Use the known degeneracies to reduce the quadratic bath,
not arbitrary new meter degrees of freedom.

For a physical multiplet of d equal-frequency real modes, its vacuum lies
in an O(d)-invariant pair sector. At reference frequency omega0, use

    K0|n>=(n+d/4)|n>,
    K+|n>=sqrt((n+1)*(n+d/2))|n+1>,
    K-|n>=sqrt(n*(n-1+d/2))|n-1>.

Then the actual quadratic multiplet Hamiltonian is

    H_d(kappa)=2*omega0*K0
      +[lambda(kappa)-omega0^2]/(2*omega0)*(K++K-+2*K0).

This is standard oscillator algebra, not a new mechanism. It is a proposed
computational compression and still needs direct Fock verification and
cutoff checks. The source mass and potential are already fixed by the
matrix action. Compare coordinate representations, energy conservation,
pair cutoff, radial boundaries, omitted cubic/quartic interactions and
measure/metric terms. Do not infer accuracy from norm conservation alone.

Only promote a result if it moves beyond the old declared-completion
benchmark: a physical source, a separately defined geometric regime,
specified receiver observables, and quantified approximation errors.
The eventual target remains a relation to locality/causality, not another
demonstration that coupled oscillators can sense a collective coordinate.

## Reproduction

    python -m unittest test_fuzzy_sphere_quantum_chart test_fuzzy_sphere_physical_modes test_fuzzy_sphere_force_kernel test_fuzzy_sphere_isolated_branch test_matrix_source_response test_matrix_joint_singlet test_matrix_invariant_readout -q

Eight new tests pass independently in1.042s; combined51/10.574s. Full suite
not rerun. No live command sessions. No original common-origin mechanism;
goal active.
