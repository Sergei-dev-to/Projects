# D1: public direction records do not require a nearby pointer basis

Date: 2026-09-06. Status: verified criterion control using known ingredients.
Originality of the comparison is unestablished; no spacetime emergence claim.

## Result and scope

A spin-j source can export increasingly many independently accessible,
finite-resolution direction records through unitary interactions, while its
three normalized direction operators remain at least 1/3 away from every
exactly commuting triple on the same source Hilbert space. Thus that norm
criterion is too restrictive as a necessary condition for this operational
form of approximate classicality.

This does NOT refute exact no-broadcasting or causal-Darwinism theorems. The
record statement is uniform over spin-coherent direction inputs, not an
all-input diamond-norm approximation to a classical channel. The uniform
operator-disturbance statement below is separate. The classical object is
a finite-resolution direction, not the entire quantum state.

The orientation sphere is a phase space. Spin representation, collision
schedule, clean probe pairs, and laboratory readout axes are supplied. No
physical spatial locality, gravitational horizon, or universal size threshold
is obtained. The singlet partner purifies a probe; it is not a directional
reference frame. Without an external frame, absolute direction is not an
invariant observable, and this experiment must be reformulated relationally.

## Exact unitary and records

Let X_a=J_a/j. A fresh pair of spin-1/2 systems starts in its singlet |0>.
Only the first member interacts with the source:

    U = exp[-i t sum_a X_a sigma_a].

The four pair vectors |0>, |a>=(sigma_a tensor I)|0> are orthonormal. Since
X.sigma has eigenvalues 1 and -(j+1)/j, the induced isometry is exactly

    V = a I tensor |0> + b sum_a X_a tensor |a>,
    u = exp(-i t),  v = exp(i t (j+1)/j),
    a = ((j+1)u+jv)/(2j+1),  b = j(u-v)/(2j+1).

Trace preservation gives |a|^2+|b|^2(1+1/j)=1. For any unit direction n,
the coherent state |n> obeys (n.X)|n>=|n>. Define

    q = |a|^2+|b|^2 = 1-|b|^2/j,
    |v_n> = (a|0>+b sum_a n_a|a>)/sqrt(q).

After L fresh pairs have interacted, the exact joint pure state |Psi_n>
has the following overlap with an undisturbed source and product records:

    |<n| <v_n|^(tensor L) Psi_n>|^2 = q^L.

Proof: contracting one pair against <v_n| yields the source operator
(|a|^2 I+|b|^2 n.X)/sqrt(q). Its action on |n> is sqrt(q)|n>.
Iteration proves the identity without a Markov or classical approximation.
The pure-state trace distance from that reference product is therefore

    delta_L = sqrt(1-q^L) <= |b| sqrt(L/j).

Every reduced fragment is within delta_L of its own ideal product by trace
distance contraction. Fragments are actual disconnected pair systems, not
subdivisions of a single collective observable. Later collisions cannot
change an earlier disconnected fragment's marginal.

For two equally likely directions separated by theta, a fragment of k pairs
has an attainable binary discrimination error bounded by

    s = (|a|^2+|b|^2 cos(theta))/q,
    p_error <= (1-sqrt(1-|s|^(2k)))/2 + delta_L,

with the bound capped at 1/2. No conditional independence of the exact
fragments is assumed; the comparison to a product is controlled by delta_L.

Example: j=10000, t=pi/4, L=40, k=4, theta=pi/2 gives TEN disjoint
fragments, each with error <=0.0456764. This is an analytic sufficient
bound, not a simulation of a 20001-dimensional source plus forty pairs.

## Fixed measurements, not only binary hypotheses

Each pair also admits three fixed calibrated observables M_i with outcomes
-1,0,+1. Their only nonzero matrix entries are

    (M_i)_(0,i) = a b*/|ab|,  (M_i)_(i,0) = conjugate,
    <v_n|M_i|v_n> = c n_i,  c = 2|ab|/q.

Assign m different pairs to each coordinate, so each fragment has 3m pairs.
Hoeffding's inequality and a union bound give, uniformly in n,

    P(max_i |n_est,i-n_i| > epsilon)
      <= 6 exp[-m c^2 epsilon^2/2] + delta_L,
    L = 3m R,

capped at one. The exact experiment differs from the ideal product in any
measurement's outcome probabilities by at most delta_L. This establishes
a single readout prescription, rather than choosing a different optimal
binary test for every pair of directions. The accuracy is coordinate error,
not angular error. At j=10^8, t=pi/4, m=200, R=10, epsilon=.3, the bound
is below .0063 per fragment. These deliberately conservative numbers are
not experimentally optimized resources.

For fixed nonzero angular/coordinate resolution, take m proportional to
log(j) and L=j^alpha, 0<alpha<1. Then R grows without bound while record
error tends to zero. This is a model-dependent scaling limit, not a universal
state-count threshold. Purely noninteracting probes export no records.

## Survival and the topological obstruction

On the entire source-plus-probes Hilbert space, the commutator identity gives

    ||[sum_a X_a sigma_a, X_i]|| <= 2/j,
    ||U_total^dagger X_i U_total-X_i|| <= 2 L |t|/j.

For the ten-fragment example this bound is .00628319. The reduced source
channel is a mixture of identity and the known Landau-Streater channel;
its first moments have the exact eigenvalue 1-|b|^2/j^2 per collision.
That slower average decay does not replace the full-unitary norm bound.

Yet ||[X_i,X_k]||=1/j does not imply nearby commuting source coordinates.
Let B(X)=sum_a sigma_a tensor X_a. Its eigenvalues are +1 with multiplicity
2j+2 and -(j+1)/j with multiplicity 2j. Hence half its signature is one.
For commuting Hermitian Y_a, joint diagonalization makes B(Y) a direct sum
of traceless 2-by-2 blocks, each with opposite eigenvalues; if invertible,
its signature is zero. If max_a ||X_a-Y_a||<1/3, then
||B(X)-B(Y)||<1, which cannot close B(X)'s unit spectral gap. Signatures
would agree, a contradiction. Thus the distance is at least 1/3 for all j.

The exact robust source algebra for the collision Hamiltonian is also
trivial: commuting with every J_a in an irreducible representation means
being a scalar. Approximate records must not be diagnosed by the dimension
of this exact algebra alone.

## Priority and interpretation

- [Hastings and Loring, 0910.5490](https://arxiv.org/pdf/0910.5490), example
  1.2 and section 3, already give the spin-matrix topological obstruction.
- [Hastings, 0808.2474](https://arxiv.org/pdf/0808.2474), section VIII,
  explicitly distinguishes simultaneous spin POVM readout from a nearby
  projective measurement. That conceptual distinction is not ours.
- [Filippov and Kuzhamuratova, 1803.02572](https://arxiv.org/html/1803.02572)
  study the Landau-Streater channel, its spectrum, and complementary channel.
  The reduced dynamics used here are a known channel family.
- [Bartlett et al., quant-ph/0602069](https://arxiv.org/abs/quant-ph/0602069)
  study repeated use and degradation of large-spin directional references.
  Record-versus-backaction questions for such spins are not new either.
- [Ogata, 1111.5933](https://arxiv.org/abs/1111.5933) proves commuting
  approximation for macroscopic averages on full tensor-product spin spaces.
  Restriction to a fixed irreducible spin sector is a different problem;
  the obstruction here does not contradict that theorem.
- [Ormrod et al., 2605.07090](https://arxiv.org/html/2605.07090v1), section 9,
  proposes approximate classicality near a commuting algebra as future work.
  The comparison here warns against imposing same-source operator-norm
  proximity as a universal requirement. Their exact theorem is unaffected,
  and their approximate definition is not yet fixed.

What was added in this workspace is an explicit finite-resource comparison:
unitary exported records, accumulated disturbance, and the known obstruction
are checked in one model. It is a useful criterion audit; it is not yet an
original mechanism or a demonstrated new theorem relative to all prior work.
Do not continue by merely drawing a sphere from its SU(2) labels and calling
that emergent space.

## Verification

`spin_record_rigidity.py` contains the exact small-system isometry and
large-spin analytic certificates. Seven tests in `test_spin_record_rigidity.py`
include an independent matrix exponential of the spin-qubit Hamiltonian,
the spectral obstruction, joint product overlap, disconnected fragment
marginals, readout calibration, source disturbance, and a zero-coupling control.

    python -m unittest test_spin_record_rigidity -v
