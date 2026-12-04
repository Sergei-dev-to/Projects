# Unitary lift versus emergent dimensions

Status: unrestricted obstruction and restricted positive-norm repair verified.
The repair does not preserve the original coordinate algebra. Retired as
the main common-emergence candidate. Priority of the specific audit is
unestablished; no new physical mechanism has been demonstrated.

## Source and scope

[Viennot and Aubourg, arXiv:1802.08541v2](https://arxiv.org/pdf/1802.08541v2)
connect a driven spin's coherence loss with an extra-dimensional
Schrodinger-Koopman representation. Sections 3.2 and 4.3 were read closely;
PDF page 12 was rendered and visually checked against the HTML. Equation
36 and matrices 38-39 have the signs used below. This audit concerns their
unrestricted doubled positive-Hilbert representation, not the original
Hermitian driven-spin equation 5 or its numerical decoherence curves.

The paper uses a classical matrix trajectory with sampled initial
fluctuations; that is not by itself a fully quantized unitary substrate.
No public fragment-record derivation was found in the sections examined.

## Independently evaluated constant-coefficient block

Freeze the two angular velocities to (omega,-omega). Select an eigenstate
of a constant physical spin Hamiltonian with eigenvalue m. On an angular
Fourier mode exp(i p theta_1+i q theta_4), the doubled operator becomes

    H(p,q) = omega p Z + omega q J + m X,
    Z = [[1,0],[0,-1]], X = [[0,1],[1,0]], J = [[0,1],[-1,0]].

Here X and Z are Hermitian, J is anti-Hermitian, and all three mutually
anticommute. Therefore

    H-H^dagger = 2 omega q J,
    H^2 = [m^2+omega^2(p^2-q^2)] I.

This is not a self-adjoint generator on the unrestricted positive-norm
Fourier-spinor space. Taking m=omega=1 avoids setting the physical
separation to zero while retaining nonzero fluctuation frequency. For the
allowed integers p=0,q=2,

    H = [[0,3],[-1,0]],     eigenvalues = +/- i sqrt(3).

Starting with normalized spinor (1,0), exact evolution yields

    ||exp(-iHt)(1,0)||^2
        = cosh^2(sqrt(3)t) + sinh^2(sqrt(3)t)/3.

At t=1 this is 10.9930155397, not one. No finite-dimensional positive
inner-product matrix eta can make this block self-adjoint: an eigenvector
with eigenvalue lambda would require
(lambda-lambda*) v^dagger eta v=0, impossible for Im(lambda) != 0 and eta>0.
Changing to an indefinite norm would not supply the requested quantum
probabilities. A different physical subspace could evade this block, but
must be specified, shown invariant, and equipped with a positive physical
inner product before interpreting all angular directions as spacetime.

The ordinary constant-flow lift is instead

    H_K = omega(p-q) + m

in the same physical-spin eigenstate. It has real spectrum and preserves
norm. Thus the failure is not inherent to Koopman evolution or to tracing
over a classical driving parameter. Inserting an extra factor of i into J
would change the generator and its characteristic polynomial; it is not
an established equivalent description of the original dynamics.

## Explicit positive repair and its cost

Put a=omega*p, b=m, c=omega*q, A=a^2+b^2. For A>c^2, define

    eta = I + (c/A)(a X - b Z).

Direct multiplication gives H^dagger eta=eta H. The eigenvalues of eta
are 1 +/- |c|/sqrt(A), so eta is positive in precisely the strict sector
being considered. Its positive square root S transforms the block into
the Hermitian matrix S H S^-1. Exact evolution preserves v^dagger eta v.
This is a genuine finite-block unitary repair, not just removal of growing
solutions. It is not shown equivalent to the original driven system.

The conditioning is unavoidable, not an arbitrary bad metric choice.
Normalize any positive Hermitian conserved metric to trace two and write
it as I+u X+v Y+w Z, with Y the Hermitian Pauli matrix. The conservation
equation requires v=0 and a*u-b*w=c (for A>c^2). Hence
sqrt(u^2+w^2) >= |c|/sqrt(A). The displayed eta attains the minimum, giving

    cond(eta) >= (sqrt(A)+|c|)/(sqrt(A)-|c|).

For m=omega=1 and p=q, the minimum is
(sqrt(p^2+1)+|p|)^2, asymptotic to 4p^2. Thus even inside the real-spectrum
sector there is no globally bounded, boundedly invertible conserved metric
equivalent to the stated Fourier L2 norm. This follows on restriction to
each invariant Fourier block; allowing cross-block metric elements cannot
evade uniformly bounded restrictions. A differently completed weighted
Hilbert space is possible, but changes what counts as a bounded observable.

Neither this positive-metric construction nor its familiar near-defective
conditioning is claimed as new mathematics. The relevant consequence is
that repairing time evolution does not automatically repair the proposed
physical geometry and its independently readable regions.

## Related stability check, with its gauge caveat

For a real commuting separation vector Y, the frozen fluctuation Hessian is

    I_Y = |Y|^2 I - Y Y^T,
    spec(I_Y) = {0, |Y|^2, |Y|^2}.

The first-order generator on (q,p) is S=[[0,I],[-I_Y,0]]. It has a zero
Jordan chain: S(Y,0)=0 and S(0,Y)=(Y,0). Imaginary-axis eigenvalues alone
therefore do not establish linear stability in these unreduced coordinates.
However, the secular longitudinal momentum violates the linearized Gauss
constraint Y.p=0. It is NOT a physical instability counterexample after
gauge reduction. Removing that direction leaves resonant transverse
frequencies; an ordinary nonresonant KAM persistence argument still needs
additional hypotheses. This check does not exclude special invariant tori.

## General diagnostic behind the example

Consider any legitimate first-order lift on a positive Hilbert bundle:

    H_K = -i F^a(q) partial_a I + H_0(q),

with a preserved measure and appropriate self-adjoint domain. Its angular
principal symbol is (F.k) I. A pointwise unitary change of internal basis
adds lower-order connections but leaves that scalar principal symbol
unchanged. A smooth coordinate change transforms F as a vector, not into
independent Clifford matrices. Squaring the principal symbol gives the
rank-one quadratic form (F.k)^2, not a nondegenerate spatial metric in
several angular directions.

This elementary local-symbol observation is not a theorem against all
emergent geometry. Nonlocal transformations, additional differential
dynamics, physical constraints, or a controlled coarse-graining require
separate analysis. It does show why rewriting classical control variables
as Hilbert coordinates does not automatically make them independently
accessible physical directions. Their observable algebra and causal
response must be carried through the transformation.

## Novelty and next action

Targeted searches located the source, its companion 1802.08186, and later
Koopman geometrization work; they did not establish whether this specific
objection has appeared previously. No claim of first discovery is justified.
The scalar-symbol fact and Hermiticity test are standard mathematics.

A possible spectral restriction illustrates the next issue. Keeping only
m^2+omega^2(p^2-q^2)>0 removes the complex-eigenvalue blocks, but that space
is not invariant under multiplication by exp(i theta_4). At m=omega=1,
the allowed mode (p,q)=(1,1) is shifted to (1,2), where the squared
eigenvalue is -2. Both real and imaginary parts of the angular phase are
ordinary bounded coordinate observables; preserving their full algebra
would preserve the shift too. A projected shift changes that algebra.
This is a check of this proposed restriction, not a no-go for every
possible constrained theory or a proof of a gravitational horizon.

[Craig and Weinstein, arXiv:0812.0210](https://arxiv.org/html/0812.0210),
Section 2 including Theorems 2.3-2.4 and their proof, was read. It separates
forward-stable, backward-stable and two-sided center subspaces, with a
conserved positive energy norm on the latter. These are explicit nonlocal
Fourier restrictions, not derivations of quantum records or independent
local observers. They support treating constrained evolution as a genuine
possibility, not treating unconstrained instability as a universal no-go.
Likewise [Mauro, quant-ph/0301172](https://arxiv.org/abs/quant-ph/0301172)
contains prior positivity/unitarity issues for extended Koopman spaces
including differential forms; do not conflate that setting with this
spinor block without reading the argument. The full HTML failed to reopen;
that detailed argument remains unaudited, not evidence for our conclusion.

The companion [Viennot/Aubourg 1802.08186](https://arxiv.org/html/1802.08186),
Section 2.2, explicitly constructs the ordinary lift of a conservative
classical flow and a Hermitian quantum Hamiltonian as unitary. This further
separates the doubled geometric construction from the valid underlying
Koopman formalism.

The bounded repair audit is now complete: it produces positive evolution
but no faithful original coordinate algebra or common record mechanism.
Do not extend this into a constrained-operator simulation campaign. A future
resumption needs an explicit physical intertwiner and receiver algebra,
not just another choice of norm or projected angle operator. Later work on
quasicoherent probe geometry is a distinct proposal and must be audited
on its own terms; it is not invalidated by this result.

## Verification

`python -m unittest test_koopman_lift_gate -v`: seven tests pass. They check
the symbol square and adjoint, nonzero linked mass/frequency counterexample,
independent matrix-exponential norm growth, ordinary unitary controls, and
the zero-mode Jordan chain with its explicit Gauss-law qualification, the
positive restricted metric and Hermitian similarity, conditioning, and the
failure of the stable Fourier support to preserve an angular shift.
`python koopman_lift_gate.py` prints the examples. No original paper's
time-dependent matrix simulation has been replicated or invalidated here.
