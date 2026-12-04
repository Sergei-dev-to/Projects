# Fixed-species spectral receivers: analytic gate

2026-09-06. Candidate extension with analytic and numerical checks below.
Priority remains unresolved. This does not construct spatial access or a
common origin of spacetime and records.

## Physical factorization

Keep three receiver species, all of mass m_receiver, independent of N.
For each species i and receiver j, place the two logical rapidity windows
around y_i^+ + B_j and y_i^- + B_j. Require that the unions of these windows
are disjoint for different j, for the SAME species. Different species are
already orthogonal. No spatially separated rapidity hulls of whole triples
are required: the three species distinguish their component windows.

For one species the orthogonal one-particle subspaces H_ij give the usual
bosonic Fock identity Gamma(direct_sum_j H_ij)=tensor_product_j Gamma(H_ij).
The sector with exactly one particle of each species in each receiver's
subspace is therefore canonically isomorphic to the labelled tensor
product used in our scattering calculation. The full symmetric scattering
phase multiplies momentum wavefunctions, preserving these mode occupations.
Its restriction to that sector is the same full-pair phase. This argument
uses genuinely disjoint continuous supports, not quadrature labels.

Three additional source species of half the receiver mass suffice; the
total species count is fixed at six. This is a possible algebraic removal
of growing flavor labels, not a demonstration of local measurements of
the spectral modes. The mode algebras themselves are supplied by packet
preparation and support selection, not dynamically derived geometry.

## Candidate cost of separation

Set B_j=d*(j-(N-1)/2), source central boost zero, with all receiver masses
at the identical-band first resonance. As long as every relative boost
stays within the ordering interval of SCATTERING_RESONANT_RECORDS.md, the
ideal central-configuration neighbor factor is

    c_jk = exp(i*A*sinh(B_j-B_k))
           cos(pi*cosh(B_j-B_k)-B*|sinh(B_j-B_k)|).

Here B without a subscript is the positive cusp coefficient 68.15914948,
not a boost. A calibrated intrinsic quadrature removes the product's
phase but not its modulus. The source contrast tends to one as the total
boost span shrinks. Expanding the log modulus gives

    log D_j = -B^2/2 * sum_{k != j}(B_j-B_k)^2
              + O(sum_k |B_j-B_k|^3) + O(B_j^2),
    sum_k(B_j-B_k)^2 = N*B_j^2 + d^2*N*(N^2-1)/12.

Thus for the edge receiver, in the joint limit d->0 with N*d^(2/3) finite,

    log D_edge -> -B^2*d^2*N^3/6.

The cubic remainder vanishes: sum |B_j-B_k|^3 is O(d^3*N^4), which tends
to zero in this limit. Also N*d -> 0, so the assumed ordering interval
eventually holds and the source contrast approaches one. The center has
one quarter of the leading edge exponent.

For a fixed declared per-receiver distance target D_*, equally spaced
ideal bands therefore suggest a capacity proportional to d^(-2/3), with
coefficient [-6*log(D_*)/B^2]^(1/3). This is not a universal upper bound over
all placements, masses, shapes, readers, or states. It is a limiting law
for the proposed multiplexed family, and its finite-width continuation
must be checked before reporting achieved normalizable capacities.

## Continuous support certificate to verify

The COM angular parametrization has p_i/m=a*cos(phi+2*pi*i/3), with
sum_i sqrt(1+a^2*cos^2(...))=r. For r in [r_min,r_max], r_min>3,
conservative uniform bounds are

    a_min = sqrt(2*((r_min/3)^2-1)),
    a_max = sqrt(2*((r_max-2)^2-1)),
    |partial a/partial r| <= sqrt(1+a_max^2)/(1.5*a_min),
    |partial a/partial phi| <= a_max*sqrt(1+a_max^2).

The first amplitude bound follows by concavity of sqrt; the second uses
max_i cos^2 >= 1/2 and the other two energies >=1. Implicit differentiation
and sum_i cos^2=3/2 give the derivative bounds. Since |d asinh(p)/dp|<=1,
a sufficient half-width for each single-species rapidity window is

    rho = w_boost + sqrt(1+a_max^2)/(1.5*a_min)*w_r
          + a_max*(sqrt(1+a_max^2)+1)*w_phi.

Within each logical branch, d>2*rho certifies disjoint receiver windows.
Across opposite branches one also needs

    (N-1)*d + 2*rho < min_i |y_i^+ - y_i^-|.

For widths w_boost=w and w_r=w_phi=w^2, d=3*w eventually satisfies both
conditions in the proposed N~w^(-2/3) regime. But finite packet effects
may alter the leading coefficient, because neighboring spacings and boost
width have a finite ratio. That issue must not be ignored. The follow-through
below controls it instead of assuming the ideal-band formula still applies.

## Acceptance checks

1. Verify the derivative bounds and interval separation against exact
   continuous inequalities, with sampled configurations only as controls.
2. Compare c_jk and the small-spacing expansion against full sinh phases.
3. Integrate the actual unequal-center packet responses; do not replace
   powers/products of conditional responses with their averaged values.
4. Check whether finite width changes the edge exponent coefficient in
   the chosen double scaling. Refute the conjectured scaling if necessary.
5. Audit spectral multiplexing/correlated dephasing prior art using the
   result actually obtained. Standard Fock factorization is not novelty.

## Follow-through: finite width does not change the leading exponent

For d=3*w and N*w^(2/3) fixed, write D_jk=B_j-B_k. Packet fluctuations change
each relative boost by O(w), uniformly, and other shape coordinates by
O(w^2). Before the first zero of the cosine, the log modulus of the exact
averaged pair response differs from -B^2*D_jk^2/2 by terms bounded by

    O(|D_jk|*w + w^2 + |D_jk|^3).

One way to see this is to remove the common factor -1 and the central drift
from each branch phase. The remaining phase is O(|D_jk|+w); expanding its
characteristic function gives minus half its variance as the real log.
Changing its argument by O(w) changes that variance by O(|D_jk|*w+w^2).
The central full-sinh expansion contributes O(|D_jk|^3). Constants are
uniform on the shrinking compact support; the coincidence cusp is Lipschitz
and does not invalidate the estimate.

Summing these errors over neighbors gives

    O(N^2*d*w + N*w^2 + N^4*d^3) -> 0.

The source contrast also tends to one, uniformly over receiver position.
Therefore the leading edge exponent and the w^(-2/3) capacity scaling hold
for this normalizable family as well. This is an asymptotic dependency for
the stated construction, not a universal capacity bound.

Calibration need not depend on each packet's exact charge: after correcting
the central phase for each receiver, its residual phase spread is O(N*w),
which vanishes in this scaling. One constant intrinsic quadrature angle
per receiver consequently attains the same limiting distance.

Full cross-phase integrations (edge receiver only) give:

| w | N | Matched paired | Constant calibration | Ideal centers | Leading limit |
| --- | --- | --- | --- | --- | --- |
| .001 | 3 | .89075449 | .89058038 | .89375481 | .82849074 |
| .0001 | 11 | .92098667 | .92095481 | .92112740 | .91142060 |
| .00001 | 53 | .90366258 | .90365476 | .90366949 | .90145514 |
| .000001 | 247 | .90079606 | .90079434 | .90079638 | .90031557 |

The last run has angular and COM-r widths 1e-12, not zero. Its three-to-five
charge-node refinement changes the matched distance by 2.7e-14. The proven
single-window half-width bound is 1.0000062885e-6, leaving a same-branch
spectral gap at least 9.99987423e-7. All opposite-branch and ordering gates
also pass. The small-N discrepancy from the limiting formula is retained.
No exact finite-N minimum over all receivers has been numerically certified
by this edge-only table; the edge is worst in the leading uniform limit.

Three new focused tests check support-bound sample controls (not a substitute
for the analytic certificate), all logical phases for small unequal-center
collections, and normalizable packet refinement. The module now has 13
focused tests. The Fock identification is standard: disjoint
one-particle subspaces have commuting bosonic creation algebras, and their
occupation basis identifies the tensor factors. No extra statistics or
particle labels are inserted.

## Next adjustment: exact resonance need not be optimal

The equal-spacing family has not yet been optimized. In the leading
small-span approximation, a common mass detuning can replace the residual
phase -B*|x-y| by B*(c-|x-y|). For uniform centers in an interval of length L,

    E_y (|x-y|-c)^2
      = x^2*(1-2*c/L) + L^2/12 - c*L/2 + c^2.

The choice c=L/2 makes this leading variance independent of receiver
position, reducing the worst edge value from L^2/3 to L^2/12. This suggests
a factor-four improvement in the exponent, or 4^(1/3) in the capacity
coefficient. It is only an analytic optimization lead here: check the
finite array, actual mass change, unchanged source preparation, full phase
and positive reader before reporting an improved achieved capacity.

For the finite equally spaced array the corresponding algebraic identity
is stronger: at c=N*d/2,

    sum_{k != j} (|B_j-B_k|-c)^2 = d^2*N*(N-1)*(N-2)/12,

independent of j. This c also minimizes the worst receiver's squared
residual if its prefactor B is held fixed, since it is the edge receiver's
mean distance to the other centers. Implementing c by a mass change also
changes the prefactor, so do NOT assert this as the exact finite-mass
optimum. A trial implementation is

    mass_scale^2 = pi/(pi-B*c),

with the source mass left unchanged. It realizes the desired residual
offset in the linearized rapidity phase. The denominator must be positive;
full sinh corrections and the changed source contrast remain to be tested.

The general phase-overlap and Fock mechanisms are known. Focused searches
have not established priority for this particular gravitational capacity
calculation; absent keyword matches are not evidence of novelty. A source
audit of spectral multiplexing and correlated dephasing remains required.

## Verified mass-detuning adjustment

`scattering_mode_detuning.py` implements the trial with the source fixed.
For N=247 and d=3e-6, the trial receiver mass multiplier is
1.0040435278052233. Full ideal phases give minimum paired distance
.9739663838733382, compared with .9007963822461535 at multiplier one.
A bounded scalar search obtains .973968303321397 at 1.0040336015475435;
this is not a global-optimum certificate and confirms that the equalizing
trial is not the exact finite-mass optimum. The source mass remains
2.6107307306652956. Source coupling and mutual coupling change differently
and both changes are included.

Normalizable packets at w=1e-6 and other widths 1e-12 give:

| Receiver j | Constant calibration | Matched paired |
| --- | --- | --- |
| 0 | .9739655682010497 | .9739674556748298 |
| 61 | .9739839457776622 | .9739858332868641 |
| 123 | .9739642428483015 | .9739661303193183 |

Edge charge quadrature refinement from three to five nodes changes both
distances by about 8.8e-14. These three positions do not certify the minimum
over all 247 finite-packet receivers. Five additional tests check the finite
array identity, complete small coherent states, unequal masses and packet
integration, the distinction between trial and numerical optimum, and
invalid inputs. The full suite passes 365 tests in 35.312s.

This completes the bounded adjustment. Further optimization is paused:
these are stronger spectral records in an assumed scattering spacetime,
not a common origin of classicality and geometry. The application remains
without priority clearance or a demonstrated spatial reader.
