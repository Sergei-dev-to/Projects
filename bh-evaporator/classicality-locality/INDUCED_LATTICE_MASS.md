# F1: induced shear stiffness is not yet a massless geometric field

## Result and scope

For the fixed-coordinate scalar lattice specified below, the UNsubtracted
matter determinant has a strictly positive zero-momentum shear response.
This persists at infinite lattice volume and at every positive scalar mass.
The positive derivative coefficient exists, but by itself does not describe
the infrared propagator. Multiplying identical matter species suppresses
fluctuations without removing this restoring term.

This is a verified model-specific obstruction and a candidate useful
correction/application. Priority is not established. It is not a no-go
theorem for induced gravity, nor a successful records/geometry mechanism.

## Why examine this model?

[Xu, arXiv:2607.26672v1](https://arxiv.org/html/2607.26672), sections
27.1-27.5, connects a constructed record lattice with scalar-induced TT
response. Dimension, graph language, clock/program and record-volume unit
remain inputs. Equations (138)-(143) specify a lattice determinant and its
subtracted derivative coefficient; theorem 27.1 and equation (146) then
use a massless quadratic response. We check that step for the displayed
operator, not the whole manuscript. Sections 28.3-28.5 were subsequently
read: the linear gauge law is an input, and signed-spectrum cancellation
concerns a declared curvature-response regulator class. These do not by
themselves evaluate the full Hessian of the earlier scalar operator.
The signed-spectrum realization still requires an independent audit.
A declared subtraction is valid as a response diagnostic;
the issue is using it as the Hessian of the unsubtracted dynamical action.

## Independent calculation

Use dimensionless lattice momenta theta_mu and mass m>0. Write

    l_mu = 4 sin^2(theta_mu/2),
    S = l_1+l_2, A = l_2-l_1, D = m^2+sum_mu l_mu.

The local shear variable q changes the two transverse weights reciprocally.
For a profile q_n=q*cos(p*n_4), the scalar operator is

    D(q) = exp(-2*q_n) l_1 + exp(2*q_n) l_2 + l_3 + l_4 + m^2,
    Gamma(q) = (N_s/2) Tr log D(q).

The metric determinant and site count are unchanged. Define K(p) as the
second derivative per species and site, in the nonzero-cosine normalization.
Differentiating a matrix log determinant gives

    K(p) = < S/D - (A^2/(2D)) [1/D(theta+p e_4)+1/D(theta-p e_4)] >,

where brackets are normalized Brillouin-zone integration. A finite periodic
sum gives the corresponding exact finite-lattice formula for its allowed
nonzero modes (excluding the separately normalized Nyquist case).

At p->0,

    B = K(0) = < S/D - A^2/D^2 >
      = < [S*(m^2+l_3+l_4)+4*l_1*l_2]/D^2 > > 0.

This is pointwise positivity, not numerical evidence or a small-mass fit.
For the actual UNIFORM profile q_n=q the curvature is 2B because its
mean-square profile is twice that of a generic nonzero cosine. Confusing
these normalizations changes a factor of two, not the nonzero result.

There is a stronger identity. Set f(theta)=1/D(theta). Translation
invariance of the integral gives

    K(p)-B = (1/2) < A^2 [f(theta)-f(theta+p e_4)]^2 > >= 0.

Thus the entire tested momentum direction retains a restoring term at
least B; it is not just a failure at the exactly uniform mode. The same
identity holds exactly for a finite momentum sum with an allowed shift.
For arbitrary shifts a finite quadrature only approximates the integral.

Expansion and integration by parts yield the genuinely positive stiffness

    K(p) = B + c*p^2 + O(p^4),
    c = 2 < A^2 sin^2(theta_4)/D^4 > > 0.

Replacing p^2 by 4 sin^2(p/2) changes only the higher-order remainder.
For positive sums of independent scalar species, B and c both add. No
positive species multiplicity can cancel B.

## Measurable consequence

In the corresponding quadratic Euclidean q theory, up to a common Fourier
normalization convention,

    <|q_p|^2> = 1/[N_s K(p)].

The dimensionless test for a stiffness-normalized massless covariance is

    N_s*c*p_hat^2 <|q_p|^2>
      = c*p_hat^2/K(p) <= c*p_hat^2/B -> 0,

not one. Species count cancels from this test. This is a statement about
the supplied quadratic kernel, not a derivation of a complete Lorentzian
spin-two spectrum. In particular, sqrt(B/c)/a is only the formal scale
from a derivative expansion, not a trustworthy pole mass outside its band.

Periodic midpoint quadrature with 64 nodes per direction gives:

| m | B | c | covariance ratio at p=.05 |
|---|---|---|---|
| .001 | .41315575 | .00297352 | 1.79887e-5 |
| 1 | .37415017 | .001196736 | 7.99463e-6 |
| 8 | .05409304 | 1.500002e-7 | 6.93107e-9 |

At m=1 the 32/64 grids agree to the displayed digits. For m=.001 the
coefficient c is not fully converged: 16/32/64 grids give .00290039,
.00295879,.00297352. The positivity proof and the order-one B do not rely
on extrapolating that light-mass coefficient. At large m,

    B = 4/m^2 + O(m^-4),  c = 4/m^8 + O(m^-10).

## Why fixed volume does not remove B

A pure volume term is constant along this unimodular family and therefore
has zero q curvature. B is nonzero along the SAME family, so it cannot be
removed by a volume-only normalization or counterterm. A fixed-coordinate
cutoff distinguishes shear strains even at fixed cell volume.

A useful continuum control is a regulator domain co-deformed with a
constant unimodular metric. For

    D_q(k)=m^2+exp(-2q) k_1^2+exp(2q) k_2^2+k_3^2+k_4^2,

change variables K_1=exp(-q)k_1, K_2=exp(q)k_2. The Jacobian is one.
If the cutoff is defined by K^2<=Lambda^2, the constant-q determinant
density is invariant. Holding the coordinate momentum domain fixed does
not implement that change. This explains the distinction; it is not a
claim that every lattice regulator necessarily generates a mass.

## Continuing the test: quadratic subtraction is insufficient

For a uniform shear define the per-species/site potential difference

    V(q) = (1/2) < log[D(q)/D(0)] >.

The quadratic-only repair is V_tuned(q)=V(q)-B*q^2. For every momentum,

    D(q) <= exp(2*|q|) D(0),

so V_tuned(q)<=|q|-B*q^2 -> -infinity. A quadratic-only subtraction is
therefore globally unstable when uniform q is unbounded. Restricting the
integration basin, excluding uniform modes, adding higher terms, or
subtracting the full local potential changes this question and must be
stated explicitly. The inequality alone does not decide every such repair.

There is also a local check. Direct fourth differentiation gives

    V''''(0) = < 8S/D - 32A^2/D^2 - 24S^2/D^2
                  +96S*A^2/D^3 - 48A^4/D^4 >.

At m=1 this is -1.36165027, so the quadratic-only tuned uniform q=0
point is not even a local minimum. At m=8 it is +.32927350: local quartic
stability is mass-dependent even though the global inequality still holds.
These statements concern allowed uniform shear, not a proof of instability
for a constrained nonzero-mode ensemble. That ensemble needs its own test.

## Verification and next obligation

induced_lattice_mass.py evaluates the integral identities. Independently,
it Fourier-transforms only three directions and takes finite matrix log
determinants in the remaining direction; finite differences reproduce both
the nonzero-mode and uniform Hessians. Seven tests also check whole-band
positivity, heavy-mass scaling, species independence, the subtracted
stiffness, and fourth derivatives. The first fourth-derivative check at
step .02 missed its tolerance because of O(step^2) truncation; halving the
step and Richardson extrapolation verify the expected convergence.

    python -m unittest test_induced_lattice_mass -v
    python induced_lattice_mass.py

This identifies an actual missing dependency in a close records/gravity
construction: induced rigidity and classical fluctuation suppression do
not ensure a symmetry-protected long-range geometric response. The general
regulator/symmetry issue is known. The model-specific correction and its
nonlinear consequences require a further priority audit before any novelty
claim. No searches so far establish priority.

Next: inspect the later completion assumptions, then determine whether a
physical co-deforming record/regulator mechanism protects the zero mode or
merely installs a subtraction. Do not expand to nonlinear gravity before
that question is answered. The broader common-origin objective stays open.
