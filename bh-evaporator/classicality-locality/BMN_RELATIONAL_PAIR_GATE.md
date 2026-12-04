# Two native probes: relational signal and mutual interaction

Subsequent validity audit: `BMN_ORBITAL_CALIBRATION_GATE.md` shows that
the first omitted orbital term shifts both means by72.37. In that enlarged
restricted model the threshold used below has error at least.4970; a
recalibrated rule retains error at most.00817678. Thus the calculation
below is reproducible for its stated truncation but is NOT robust to that
known correction without recalibration. Full-matrix validity remains open.

## Result, and what it does not establish

Two point probes at radius ratio2 admit a joint readout invariant under
the common free clock and planar rotation. In the specified normal form,
including source-center recoil, all three orbital edges and the already
calculated radial source channels, a conditional discrimination-error
bound .00816094 is obtained at S=1e8. Included-source vacuum-escape bounds
are .00758692 and .00496501.

This is not a full-matrix record theorem. The prepared orbital plane and
relative alignment, separated block interpretation, slow readout time,
matching of individually accessible probe algebras, omitted source modes,
and higher effective-action orders remain supplied or unproved. In
particular this is NOT invariance under arbitrary SO(6) rotations, and a
joint two-probe measurement is NOT redundant public access.

The result replaces the proposed independent-receiver assumption with a
joint unitary comparison. It does not establish an original mechanism for
common emergence of classicality and geometry. The reference needed to
read a phase can be internal to a prepared comparator; that fact alone
does not dynamically produce the comparator or its spatial organization.

## Same matrix Hamiltonian, three physical center modes

The alternatives remain source partitions (S) and (S/2,S/2), with two
rank-one probes in BOTH branches. Total matrix rank is S+2. For each
polarization use physical annihilators (c_s,c_1,c_2), where c_s is the
normalized aggregate source-center oscillator. Initially c_s is vacuum,
and the real probe coherent amplitudes are proportional to (r,rho*r),
with identical ellipticity e=epsilon/r. The source internal reference is
vacuum in the included normal-mode sectors.

Define normalized relative-mode rows, eta=S/(S+1):

    v1=(-1/sqrt(S+1), sqrt(eta), 0),
    v2=(-1/sqrt(S+1), 0, sqrt(eta)),
    v12=(0,-1/sqrt(2),1/sqrt(2)).

Each is orthogonal to the free total-center vector (sqrt(S),1,1).
Importantly v1.v2=1/(S+1), so the two source-probe Hamiltonians do not
commute and their relative modes are not separate receiver subsystems.
The probe-probe reduced mass is exactly1/2, not1.

For edge e let K_e=R_e+^dag R_e+, L_e=R_e-^dag R_e-, R_e=v_e.c. The
conditional orbital Hamiltonian is

    H_orb=sum_e chi_e(K_e) L_e^2,
    chi_e(K)=-36[c7_e/(6K)^(7/2)+c9_e/(6K)^(9/2)],

with inverse K clipped below .95 times its initial mean. Source-probe
coefficients use the same finite-mass factors eta^(3/2),eta^(5/2) as in
the recoil calculation. The mutual point-probe coefficients before these
mass factors are c7=35/384,c9=-385/18432. One-loop quadratic off-diagonal
blocks give a sum over pairs; this does not claim pairwise completeness
at higher loops.

These coefficients and the underlying orbital interaction are known:
[Shin and Yoshida, hep-th/0409045](https://arxiv.org/html/hep-th/0409045).
The present calculation applies them jointly, not as independent meters.

## A solvable comparison, with a norm error bound

For initial relative means A_e,B_e use the affine tangent

    H_lin,e=chi(A)(2B L-B^2)+chi'(A)B^2(K-A).

Up to scalar phases the sum is a passive three-mode quadratic network
for each polarization:

    M_plus=sum_e chi'_e(A_e) B_e^2 v_e v_e^T,
    M_minus=sum_e 2chi_e(A_e) B_e v_e v_e^T.

The comparison therefore evolves exactly by exp(-it M_plus/minus).
Physical source and probe outputs are coherent states, but their
amplitudes respond to every edge. They are not clamped references.

For each edge the nonlinear remainder decomposes as

    R=chi(A)(L-B)^2 + chi'(A)(K-A)(L^2-B^2) + r(K)L^2.

Above the carrier floor, |r(K)|<=(M2/2)(K-A)^2. To retain the original
clipped continuation below the floor f, add

    |chi'(f)| (f-K)_+.

The code bounds its coherent-state norm by
|chi'(f)| f sqrt(Pr(Pois(a)<f)) sqrt(E[L^4]), using a uniform lower bound
on the actual evolving mean a. Thus the derivative kink is not ignored.

The other terms use second/fourth Poisson moments about the initial mean.
These are valid for each edge separately along the globally coherent
comparison, despite the nonorthogonality of different edges. Triangle
inequality then combines the edge residuals; it does not assume that the
nonlinear edges commute.

Uniform action shifts over the WHOLE interval are bounded analytically.
For real initial amplitudes alpha and real symmetric T=M*t, define

    u=||v T|| ||alpha||, w=||v T^2|| ||alpha||/2.

Sine/cosine bounds give

    ||v exp(-i M tau)alpha|^2-|v alpha|^2| <= 2|v alpha|w+w^2+u^2

for all0<=tau<=t. This avoids substituting sampled trajectories for a
uniform bound. An independent numerical test checks noncommuting networks.

The already calculated radial single/pair source vertices are included
by their norms on this comparison. Contributions from the two probes
are summed conservatively within each channel. Single and pair outputs
are orthogonal in source excitation number, so their resulting bounds
combine in quadrature. The coincident-source pair multiplicity is retained.
Vacuum stationarity of the included source self-Hamiltonian suffices;
its nonlinear evolution is not replaced by a harmonic approximation.

Duhamel's formula gives branch trace distance at most the interval times
these residual norms, capped at1. This is a bound for the SPECIFIED normal
form and continuation. It does not control the omitted matrix interactions.

## Observable and noise

Use

    Q=c1+^dag c1- c2-^dag c2+,
    X=(Q-Q^dag)/(i sqrt(V0)),

where V0 is its initial unnormalized variance. Q is invariant under the
common free clock and common planar rotation; independent rotations of
the two probes change it. The latter relative orientation was prepared.
Common symmetry averaging preserves the invariant measurement statistics;
it does not erase the prepared relational correlations.

For a coherent comparison write q=<Q> and mode occupations in order
(1+,1-,2-,2+) as (a,b,c,d). Exact moments are

    <X>=2 Im(q)/sqrt(V0),
    Var(X)=[a*c*(b+d+1)+b*d*(a+c+1)]/V0.

This expression avoids subtracting huge eighth-order moments. A direct
four-mode Fock calculation verifies it. The imaginary quadrature is fixed;
optimizing an almost imaginary axis from enormous real means was found to
amplify floating-point midpoint noise unnecessarily.

One common midpoint threshold and Cantelli's inequality give the
comparison error. Adding the mean branch trace-distance bound gives a
valid error upper bound for the restricted nonlinear channel, without
assuming that its actual output remains Gaussian or coherent.

## Numbers and a real tradeoff

Parameters: S=1e8, r=10S/6, rho=2, epsilon/r=.1. For a comparison half-gap
target16 the interval is7.42347436e30 mu^-1. The result is

    conditional error                  .00816094324
    branch trace distances             .00566323, .00287656
    included-source vacuum escape      .00758692, .00496501.

The previously specified target12 interval gives error .01009789 and
does NOT certify <1%. Target20 improves the readout bound to .00783484
but raises the first source escape bound above .01. The longer interval
is a physical tradeoff, not an assertion of monotonic improvement.
Increasing S was not required for the target16 comparison, and cannot
replace bounds on omitted channels or higher effective-action orders.

The leading mutual interaction is weak at rho=2, but not identically zero.
Its initial relative-phase drift divided by the source-branch contrast is

    R=(8/33) d^2/S * (1+1/rho)/[(rho-1)^4(1-rho^-7)]
      * (2e^2+3.5e^4)/(2e^2+4.5e^4),  d=6r/S.

At the above parameters R=3.64707e-7; the subleading mutual coefficient
is also retained in the numerical network. As rho approaches1,

    R ~ (16/231) d^2/[S*(rho-1)^5]
        * (2e^2+3.5e^4)/(2e^2+4.5e^4).

The contrast itself vanishes linearly as the orbits coincide, whereas
mutual differential drift grows. This is an initial-drift result, NOT a
universal packing law, a distinguishability bound, or a horizon scale.
The full uniform state bounds, not this ratio, support the numerical
conditional error quoted above.

## Novelty audit and next consequential test

External versus relational phase resources are established interferometry:
[Jarzyna and Demkowicz-Dobrzanski, 1108.3844](https://arxiv.org/html/1108.3844).
Common-mode rejection and differential sensing are also explicit prior art,
for example [Corgier et al., Quantum7,965](https://quantum-journal.org/papers/q-2023-03-30-965/).
Neither the observable's invariance nor differential sensing is new here.
The BMN joint consistency calculation and density-dependent mutual drift
are derived here, but literature priority is unestablished.

Before adding more probes, test the omitted orbital ellipticity order:
compute epsilon^6 terms through r^-9, including lower inverse powers,
with frequency shifts and all seagulls. Do not guess this coefficient
from a static potential. With fixed epsilon/r, a relative higher-order
phase correction can produce an order-one coherent displacement over
the long readout interval, even as S grows. The current norm bound does
not cover it. Source-size corrections to this order may also affect the
branch contrast, not only a calibratable common shift.

After that, disjoint composite readouts still require actual matrix
subalgebras and cross-fragment dynamics. The current joint observable,
prepared geometry and source alternatives cannot by themselves answer
whether classicality and spacetime share an underlying transition.

Code: `bmn_relational_pair_gate.py`; eight focused tests in
`test_bmn_relational_pair_gate.py`.

Follow-up status: `BMN_ORBITAL_CALIBRATION_GATE.md` completed the proposed
epsilon^6 determinant check and demonstrated failure of this note's old
threshold in the enlarged model. `BMN_RESUMMED_SOURCE_GATE.md` now gives
a conditional bound for an explicitly continued leading-shape operator
(error <=.00827941). It also derives the finite-source scalar kernel:
including its full-size tangent changes the affine branch separation by
10.7% at the same time. That latter comparison has NO nonlinear error
bound yet. Neither follow-up establishes a matched full-matrix record
or redundant public access.
