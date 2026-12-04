# Continuum obstruction, protected sector, and positive-square control

Date: 2026-09-09. Follow-up to the size-uniform finite-cutoff bound.
The user requested several further steps. Four were completed below.
These are internally checked calculations, not priority-cleared results.
The original common-emergence goal remains ACTIVE/UNMET.

## 1. Energy is not a substitute for the cutoff

In the native continuum Hartree model the conserved energy is

    e = Tr[(U I-R Q)P] + lambda sum_i Q_ii^2 + g sum_i <q_i^4>.

For one parity-even pure chirped Gaussian,

    Q=s,  P=1/(4s)+c^2 s,  C=cs,  <q^4>=3s^2,
    e=(U-Rs)P+(lambda+3g)s^2.

At s=U/R, changing c sends P to infinity at exactly fixed energy. For
s>U/R, the same variation sends energy to minus infinity. Positive g does
not cure this negative kinetic direction. For U=R=lambda=1 and any fixed
target E, one can also choose

    P=[(1+3g)s^2-E]/(s-1),  s>1,

and choose the real chirp satisfying the purity relation QP-C^2=1/4.
At large s, Q,P and the fourth position moment all diverge at fixed E.
This is not a symmetry-breaking or non-Gaussian pathology.

There is a many-site version arbitrarily close to vacuum in ENERGY DENSITY.
For u_i=1/sqrt(L), set

    Q = (I-uu^T)/2 + uu^T,
    P = (I-uu^T)/2 + p uu^T,
    C = sqrt(p-1/4) uu^T,   p>=1/4.

These are pure Gaussian covariances. With A_g=1+3g,

    e=(L-1)/4 + A_g [L/4+1/2+1/(4L)],
    e-e_vac = 1/4+3g/2+A_g/(4L),

independently of p. Taking p=L^2 makes every P_ii grow like L, while the
excess energy density tends to zero. The collective kinetic eigenvalue
is zero. These are state-space counterexamples, NOT evidence that the
previous weak local-circuit initial states dynamically reach them.

The analogous microscopic negative-energy direction also exists at fixed
finite N: the exact flavor-excluded product expectation has coefficient
(U-Rs)P, with extra onsite variance terms independent of the chirp. No
claim that a Hamiltonian unbounded below cannot have a self-adjoint
realization follows from this energy argument.

## 2. A protected sector and a genuine singularity

Define C_ij=<{q_i,p_j}>/2 and A=U I-R Q. For a regular CANONICAL continuum
solution, regardless of the even onsite position potential,

    dot Q = 2(CA+AC^T),
    dot A = -2R(CA+AC^T),
    A(t)=F(t)A(0)F(t)^T,  dot F=-2R C F,  F(0)=I.

Thus a positive kinetic matrix cannot change signature along a regular
trajectory with locally integrable C. This does not prevent a singularity
in which C diverges and the kinetic matrix degenerates. The displayed
identity uses [q,p]=i; it is NOT exact at a finite oscillator cutoff.

The singularity is explicit in a one-site g=0 Gaussian solution. Set
U=R=lambda=1 and start from vacuum with chirp theta>sqrt(2). Then

    E=1/2+theta^2/4>1,  Q(0)=1/2,  QP-C^2=1/4,
    P=(E-Q^2)/(1-Q),
    dot Q=4 sqrt[(1-Q) G(Q)],
    G(Q)=Q(E-Q^2)-(1-Q)/4.

The positive-chirp branch reaches Q=1 in finite time,

    t_*=(1/2) integral_0^(1/sqrt(2)) du / sqrt[G(1-u^2)].

For theta=2, E=1.5, elementary extrema of G give

    .44157745 < t_* < .5,
    numerical quadrature: t_*=.467063367623853.

Near this time,

    1-Q ~ 4(E-1)(t_*-t)^2,
    P ~ 1/[4(t_*-t)^2],  C ~ 1/[2(t_*-t)].

The normalized Gaussian develops an unbounded quadratic phase and has no
regular strong-wavefunction continuation through that limit. A finite
cutoff can hide the divergence; its finite-dimensional flow remains global.
At theta=sqrt(2), E=1, approach to Q=1 is only asymptotic, with finite P.
This is a strong-source, single-site Hartree counterexample, not a spatial
locality violation, finite-N collapse, or weak-source instability claim.

There are also positive results. For one site with g>=0, Q(0)<U/R, and

    e < (lambda+g)(U/R)^2,

energy conservation and <q^4>>=Q^2 imply, while the solution is regular,

    Q <= sqrt[e/(lambda+g)],
    A >= U-R sqrt[e/(lambda+g)] > 0,
    P <= e/[U-R sqrt(e/(lambda+g))].

For g=.2 and theta=.3 the initial energy is .6725, and A>=.2513902.
The energy alone does not identify the positive-kinetic connected component;
the initial Q condition is essential.

There is a stronger L-independent SECOND-MOMENT result at g=0. The canonical
uncertainty relation implies D=P-Q^(-1)/4 >=0, as a real quadratic form.
Inside I-Q>0, exactly

    e-L/2 = Tr[(I-Q)D]
            +Tr[(Q-I/2)^2 Q^(-1)] +sum_i(Q_ii-1/2)^2.

If total excess delta=e-L/2<1/4 and the initial kinetic matrix is positive,
define

    s_+/-=[1+delta +/- sqrt(delta^2+2delta)]/2,  a=1-s_+>0.

Then, throughout a regular trajectory,

    s_- I <= Q <= s_+ I,
    ||P|| <= 1/(4s_-) + delta/a.

Proof: each nonnegative spectral summand (s-1/2)^2/s is at most delta,
and Tr D<=delta/a. This is uniform in L but requires O(1) TOTAL excess
energy. It is not an extensive excited phase. For the original real
Gaussian filter on a weak chain, delta=(L-1)epsilon^2+O(L epsilon^4);
fixed nonzero bond strength eventually leaves this sufficient sector.
The vacuum-based identity does not directly carry over to g>0.

## 3. Even protected energy does not close the moment hierarchy

For one site with g>0, write A=U-RQ, B=2lambda Q-RP and
M31=<{q^3,p}>/2. Exact canonical moment equations include

    dot Q=4AC,
    dot C=2AP-2BQ-4g<q^4>,
    dot P=-4BC-8g M31,
    d<q^4>/dt=8A M31.

Bounded energy, a kinetic gap, and bounded Q,P,<q^4> do NOT bound M31.
A pure even counterexample makes the obstruction explicit. Let
|alpha_z> be a coherent state centered at (q,p)=(z,z^2), put w=d/z^4,
and normalize

    psi_z = sqrt(1-w)|0> +sqrt(w/2)(|alpha_z>+|-alpha_z>).

The pure-state cross terms are exponentially small in z^4. Up to those
terms, the moments are

    Q=1/2+d/z^2,  P=1/2+d,  C=d/z,
    <q^4>=3/4+d+3d/z^2,
    M31=d z+3d/(2z).

For g=.2,d=.01, conserved initial energies stay below .67 and hence below
the one-site barrier 1.2, with a uniform positive kinetic gap, but M31 and
|dot P(0)| are unbounded as z grows. The helper evaluates the EXACT pure
coherent superposition, retaining all overlaps, not a mixture or an added
purifying subsystem. Each member is a smooth, finite-moment state.

This disproves the proposed uniform moment closure from energy and these
low moments. It does not disprove all state-dependent propagation bounds,
or produce finite-time singularity for any fixed member of this family.
A continuum proof needs additional propagated tail/regularity control.

This distinction has substantial bosonic-propagation precedent. For example,
[Kuwahara and Lemm, 2405.04672](https://arxiv.org/html/2405.04672), Theorem 1.1
and section 1.3, use specific repulsion and symmetry assumptions to constrain
propagation; finite total energy is not a universal replacement for bounded
interaction norms. Their spatial interaction graph is input, and their
theorem is not being applied directly to our covariance-dependent model.

## 4. A positive-energy control inside the autonomous-block class

To test whether the instability is inseparable from relative locality,
define a DIFFERENT microscopic Hamiltonian. Let

    Qhat_ij=sum_a q_i^a q_j^a,  Phat_ij=sum_a p_i^a p_j^a,
    H_+=U sum_ia p_ia^2 +(lambda/N)sum_i Qhat_ii^2 +g sum_ia q_ia^4
        +(gamma/N)sum_ij (Qhat_ij-s Phat_ij)^2,

with U,lambda,gamma,s>0 and g>=0. The pair sum is ordered. Each displayed
square is of a Hermitian operator; at finite cutoff H_+ is positive. Its
densely defined positive continuum quadratic form has a Friedrichs
realization. This does not establish nonlinear continuum Hartree
well-posedness or essential self-adjointness on a preferred initial domain.

Its Hartree energy and generator are

    e_+=U TrP+lambda sum_i Q_ii^2+g sum_i<q_i^4>
         +gamma ||Q-sP||_F^2,
    h_+=U sum_i p_i^2+2lambda sum_i Q_ii q_i^2+g sum_i q_i^4
         +2gamma sum_ij (Q-sP)_ij(q_i q_j-s p_i p_j).

Choosing 2gamma s=R retains the native cross terms and adds positive
collective terms. No fixed neighbor graph is put in the Hamiltonian.
Block-diagonal Q,P still produce autonomous component generators, so the
parity/cut response-order proof survives. This is not the same finite-N
Hamiltonian as the original flavor-excluded interaction.

Conservation now bounds TrP<=e_+/U and sum_i Q_ii^2<=e_+/lambda at fixed L.
For the g=0 one-site Gaussian problem, energy bounds Q,P,C, so the
polynomial covariance ODE is global. With the same theta=2 initial state
that collapses in the native model, the default gamma=.5,s=U=lambda=1
control has E_+=4.75 and is evolved to t=2. Its sampled maximum P is
2.5620183, below the exact energy bound P<=4.75.

The effective kinetic coefficient becomes negative during that trajectory
while moments remain bounded. Positive total energy and positive effective
kinetic signature are different conditions in this modified model.
Non-Gaussian tests use a fixed cutoff; no general continuum g>0 theorem
is inferred from this Gaussian control.

The pure tail family of section 3 also defeats ENERGY-ONLY moment closure
in this positive model: its default square energy tends to .91205, while
M31 and the momentum derivative remain unbounded. Positivity removes the
native cancellation pathology; it does not replace a propagated tail
condition. These two obstructions are distinct.

A stronger optional completion uses both (Qhat-Phat)^2 and
(Qhat+Phat)^2 with coefficients gamma_+/-=(eta +/- R/2)/2, eta>R/2.
Its collective Hartree term is

    eta(||Q||_F^2+||P||_F^2)-R Tr(QP)
      >= (eta-R/2)(||Q||_F^2+||P||_F^2).

This stricter variant is an analytic observation, not an additional
implemented or tested model in this step.

### Finite-N and selection controls

For the implemented single-square model, exactly on psi^tensor N,

    <H_+>/N=e_+ +(lambda/N)sum_i Var(q_i^2)
                   +(gamma/N)sum_ij Var(q_i q_j-s p_i p_j).

The vacuum correction is lambda L/(2N)+gamma(1+s)^2 L(L+1)/(4N).
Thus its per-site correction is O(L/N): fixed-L convergence cannot be
silently promoted to arbitrary simultaneous growth of L and N. This
energy identity is not a bound on dynamical mean-field error.

Positive energy does not select geometry. At g=0,U=lambda=s=1, for any
canonical state,

    e_+ >= sum_i [P_ii+Q_ii^2]
         >= sum_i [1/(4Q_ii)+Q_ii^2] >= 3L/4.

The uncorrelated oscillator vacuum attains equality and makes every
collective square vanish. Equality forces minimum-uncertainty vacuum
marginals, hence a product state. The simplest stable control therefore
has a product minimum, not a preferred extended spatial structure.
This does not rule out excited or metastable spatial regimes.

Nor do the exact symmetries enforce block autonomy. At quartic order with
two distinct sites and two distinct flavors, site/flavor sign symmetry
allows both correlation channels c_ij^T K c_ij and density channels
s_i^T D s_j. Here c_ij collects odd-on-each-site q,p pairs, and s_i collects
the even local q^2, {q,p}/2, p^2 moments. The former vanish across a
parity-even product cut; generic nonzero D makes the blocks' generators
depend on each other. Even O(N) allows (q_i dot q_i)(q_j dot q_j).
This classification excludes neither onsite terms nor exceptional scalar
or fixed-charge reductions. No calculation of generated effective
couplings under coarse graining has been performed.

The conclusion is architectural, not a claim of technical unnaturalness:
autonomy can coexist with a positive Hamiltonian, but it remains an extra
restriction beyond the listed symmetries. The density counterperturbation
still defeats universality over all symmetry-respecting Hamiltonians.

## Decision and next gate

The original energy-only cutoff-removal shortcut fails for explicit
reasons. A low-total-excitation protected sector exists, but it is not a
large system at fixed excitation density. The positive-square alternative
provides a less pathological testbed without selecting locality or proving
a common classicality/spacetime mechanism.

Do not claim the old numerical regime is now certified. Do not apply the
native uniform-bound constants to the square model: the helper now rejects
modified subclasses to prevent that accidental reuse. Its constants and
continuum domains require a separate derivation.

The next admissible calculation is a propagated local tail bound for a
specified initially clustered state family in the positive model, or an
obstruction within that SAME family. A bounded-support or fixed-flavor
source alone is not a tail assumption. An alternative physics gate is a
derived reason to suppress density channels or select correlated excited
states; neither is supplied here. More Gaussian cone plots are not progress
on these missing mechanisms.

The model family and the initial-state dependence have direct prior in
[Lee, 1811.07241](https://arxiv.org/html/1811.07241). The energy and symmetry
calculations above are standard tools applied to that question. A bounded
search did not establish priority for these particular extensions.

## Reproduce

    python relative_locality_continuum_gate.py --output relative_locality_continuum_gate_results.json
    python relative_locality_square_model.py --output relative_locality_square_model_results.json
    python -m unittest test_relative_locality_continuum_gate test_relative_locality_square_model test_relative_locality_uniform_bound

All saved numerical evaluations use floating point, not interval-certified
rounding. Algebraic arguments and source-family assumptions are stated
separately from their numerical checks.

Verification: 8 continuum-gate tests, 10 square-model tests and 1 added
native-certificate guard test. Combined with the previous nearby suites,
73 tests pass in 14.617 s. The broad repository suite was not rerun.
No execution session remains active. Independent internal derivations
checked the kinetic congruence, collapse asymptotics, low-excess identity,
square completion, symmetry classification and finite-N correction.
