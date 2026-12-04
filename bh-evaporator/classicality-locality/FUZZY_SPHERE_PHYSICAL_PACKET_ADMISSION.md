# Physical packet families and the limits of asymptotic admission

Status: fixed-N state-family construction and asymptotic argument; no
numerical native evolution-error certificate or original emergence result.
Predecessor: `EVEN_EFFECT_RESIDUAL_ADMISSION.md`.

## A genuine singlet, not an uncut coordinate Gaussian

Let V be the real space of three traceless Hermitian N by N matrices, and
let Y0 be the irreducible fuzzy sphere at unit radius parameter. Its SU(N)
stabilizer is the center: a unitary commuting with all three irreducible
generators is scalar. The effective compact group PSU(N) therefore acts
freely at Y0. There is a sufficiently small transverse slice S around Y0
whose group saturation is a smooth product PSU(N) x S.

This uses the standard slice theorem, not a new matrix-model result.
See Ana Cannas da Silva, [Introduction to Symplectic and Hamiltonian Geometry,
Theorem 5.5 and Corollaries 5.6-5.8](https://www.math.ist.utl.pt/~acannas/Books/impa.pdf),
printed pages84-85. The theorem supplies a sufficiently small neighborhood;
it does not supply a numerical radius for our matrix orbit.

Use the fixed transverse coordinates q and native measure mu(q) already
implemented in `fuzzy_sphere_quantum_chart.py`. Choose a C-infinity cutoff
chi, equal to one on a smaller ball and supported strictly inside S. Let

    phi_h(q)=C_h exp[-(q-q0)^T Omega (q-q0)/(2h)],
    f_h(q)=chi(q) phi_h(q)/||chi phi_h||,
    Psi_h(g.(Y0+E(q-q0)))=mu(q)^(-1/2) f_h(q).

Extend Psi_h by zero outside the saturated support. Haar normalization
can absorb the constant group volume. This is a smooth compactly
supported gauge-invariant wavefunction, with physical norm one. It is
annihilated by the Gauss generators, not merely projected transverse at
linear order. A self-adjoint realization of the native invariant
Hamiltonian evolves it unitarily within the singlet sector. The state
construction adds no local boundary condition to that Hamiltonian.

The smooth complete gauge-equivariant source flow from the preceding
work maps it to another smooth compactly supported singlet. For source
parameters epsilon=O(sqrt(h)), its support remains in a slightly larger
admitted slice for sufficiently small h. This is an existence statement,
not an evaluated parameter threshold.

## Controlled cutoff tails, conditional on a radius

The flat-coordinate vacuum covariance is Sigma=h Omega^(-1)/2. If
Sigma<=v I in d=2(N^2-1) coordinates and the Gaussian center is at
distance m from the cutoff center, define r=max(0,r_inner-m). Then

    p_out <= Q(d/2, r^2/(2v)),
    ||chi phi/||chi phi||-phi||
      <= sqrt(2-2 sqrt(1-p_out)).

Here Q is the regularized upper incomplete gamma function. The first
inequality follows by coupling the covariance ellipsoid to a standard
normal vector. For 0<=chi<=1, overlap >=||chi phi||>=sqrt(1-p_out),
which gives the second inequality. No independence of physical regional
observers is assumed in this Gaussian-coordinate bound.

Polynomial tails needed for derivatives and corrected states satisfy

    E[||Z||^(2k) 1_{||Z||>=r}]
      <= (2v)^k Gamma(d/2+k)/Gamma(d/2)
         *Q(d/2+k,r^2/(2v)).

`fuzzy_sphere_packet_cutoff.py` implements these bounds and a radial
C-infinity cutoff with analytic first/second Cartesian derivatives.
Independent quadrature tests check the moments and normalized-cutoff
inequality; finite differences check the cutoff derivatives.

For illustration ONLY, take N=6, an unstrained vacuum centered in the
slice, and assume inner radius .1 in Y=X/kappa coordinates:

| kappa | h=1/(N kappa^3) | tail bound | normalized cutoff norm bound |
| --- | --- | --- | --- |
| 4 | .00260417 | 1 (uninformative) | 1.41421 |
| 8 | .000325521 | .0835169 | .292126 |
| 16 | .0000406901 | 1.0645e-103 | 3.2627e-52 |

Radius .1 has NOT been proved to lie in an injective slice. These are
conditional diagnostic numbers, not certificates for those states or
the prepared/evolved packets. Source displacement and squeezing must be
included before applying them to a branch. A nonsingular local FP matrix
alone does not exclude a distant duplicate gauge representative.

At fixed N and any genuinely admitted fixed inner radius, cutoff tails
are exponentially small as h tends to zero. Derivatives of the cutoff
are supported in the same tail region. Compact support bounds chart
coefficients; polynomial Gaussian moments then control cutoff commutator
terms. Constants depend on N, the actual radius and the time interval.

## The source affine approximation has the required order

The induced source diffeomorphism F_epsilon on the slice is smooth and
F_0=id. Thus D^2 F_epsilon=O(epsilon) on a compact regular set. Put
lambda=sqrt(h), epsilon=a lambda, and q=q0+lambda xi. Taylor expansion
about q0 gives

    [F_epsilon(q0+lambda xi)-F_epsilon(q0)]/lambda
      =DF_epsilon(q0) xi + O(lambda^2 ||xi||^2).

The relative variation of its Jacobian over this packet is also
O(lambda^2 ||xi||). In flat measure, the exact induced source unitary is
the Jacobian-weighted coordinate pullback; the orbit measure cancels in
the half-density transformation. Therefore its affine Gaussian
approximation differs in norm by O(h), plus cutoff tails, under uniform
local derivative bounds. Translation and the O(sqrt(h)) canonical
squeezing must be retained. The previous tangent preparation does retain
them. Merely translating a vacuum would not justify this statement.

The implemented unreduced source-map test verifies this position power
counting; it does not numerically evaluate the quotient derivative
constants or the full wavefunction norm error. The argument above
identifies the missing estimates instead of assuming them zero.

## What can and cannot be concluded about dynamics

On a fixed compact regular chart and bounded rescaled time interval,
weakly strained centers stay O(sqrt(h)) from Y0. Quadratic tangent
propagation has uniformly bounded Gaussian moments at fixed N. The local
expansion verified in the preceding work has leading odd cubic residual
O(sqrt(h)); kinetic metric and measure terms begin at O(h).

Consequently the intended construction is a cutoff Gaussian plus its
first odd cubic corrector. Taylor remainders on the compact chart and
Gaussian polynomial moments can supply finite constants in the Duhamel
estimate in `EVEN_EFFECT_RESIDUAL_ADMISSION.md`. Initial affine-source
error is already O(h), and cutoff errors are exponentially small. This
supports an O(h) even-effect error hierarchy at fixed N and fixed time.

This paragraph is an asymptotic proof strategy with the domain and
power counting specified. The corrector and its finite-time residual
constant have NOT been implemented or bounded numerically. Do not quote
an O(h) formula as a finite-h certificate or as a uniform large-N result.

For a smooth configuration-space receiver effect, expand the normalized
readout as L+lambda B+..., with L odd and B even under centered fluctuation
parity. An even function such as exp(-x^2/(2a^2)) has an odd first
correction; its expectation in the centered Gaussian vanishes. The odd
state corrector likewise has no first-order contribution to the leading
even effect. This is the accessible parity cancellation, not a
superselection rule excluding other measurements.

If its constants are admitted, an O(sqrt(h)) nonzero signal can dominate
an O(h) approximation error for sufficiently small h, even though the
signal tends to zero. That would establish a weak communication channel,
not robust public records, hidden source phase or emergent gravity.

## Next decision

State-family existence no longer requires guessing a global gauge-fixed
Gaussian. The ALL-physical leading odd corrector has now been implemented
in `FUZZY_SPHERE_ODD_CORRECTOR_RESULT.md`; most of its norm at N6/tau1
is a common radial zero-point force. The next computation is a consistently
recentered, contrast-specific residual budget, not another covariance
or cutoff scan. Keep slice-radius certification separate from
asymptotic existence. A finite-h claim requires both a valid radius and
an error interval narrower than the receiver contrast.

The original common-emergence test remains joint scaling of public
records and geometric organization, with source-phase access and a
non-geometric control. This construction does not supply that mechanism
and has no independent novelty claim.
