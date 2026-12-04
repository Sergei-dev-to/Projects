# Radial-pair excitation and the rank-dependence proof

2026-09-07. Two concrete gaps in the conditional BMN receiver calculation
are addressed here: a missing radial-pair channel and extrapolation of the
previous mixed vertex to large source rank. No public-record or common
classicality/geometry transition is established by these calculations.

## Isolating the pair channel

Keep the same rank-n spherical source and rank-one probe, R=mu=M11=1.
Set a=1/3 and omega=1/6. Use a formal positive-frequency source amplitude z:

    q(t)=a+z exp(2i omega t)+(z^2/a)exp(4i omega t)+O(z^3).

The real source has the conjugate terms as well. The holomorphic
coefficient isolates pair creation/annihilation from number-conserving
source-frequency shifts. It is not a physical non-Hermitian background.

The z^2/a term is required by qddot+q(q-a)(2q-a)=0 through order z^2.
For a real cosine of amplitude b_amp, the positive-frequency amplitude
is z=b_amp/2. The corresponding real second-order solution also has a
constant displacement, but that belongs to the zz* channel, not z^2.

There are three contributions to the z^2 epsilon^2 determinant:

1. Two linear source insertions, including radial velocities.
2. The direct quadratic source insertion in each squared mass operator.
3. The source's nonlinear-motion correction, inserted into the linear
   source vertex at frequency 4omega rather than 2omega.

The code also retains linear and quadratic ellipticity insertions and
frequency shifts of propagators. Cyclically fixing one of two identical
linear source insertions leaves a factor 1/2. Fixing a single quadratic
insertion leaves factor 1. These factors are independently checked against
the resummed scalar ghost determinant, not chosen to fit the answer.

## Results

For C=n(n^2-1)/4, the weighted log determinant has

    W_pair = +(35 C/288) z^2 epsilon^2/r^7 + conjugate.

The z^2 epsilon^2 coefficients at r^-1, r^-3 and r^-5 vanish. The
rank-dependence argument below extends these results to every irreducible
source rank, within this fixed one-loop/inverse-distance expansion.

At n=2, excluding the nonlinear source-motion correction gives 35/256;
including it gives 35/192. Thus omitting it loses one quarter of the
on-shell coefficient. The summed frequency corrections cancel at this
order, but not separately in the determinant sectors. This agreement with
an instantaneous answer is a result, not a reason to omit frequencies.

The scalar ghost control resums the constant mass
M^2=r^2+C2/9, C2=(n^2-1)/4. The holomorphic source mass perturbations are
2C2 z/3 at harmonic 2 and 3C2 z^2 at harmonic 4. Its coefficient is

    -2n r^2 {3C2 I3(4,-2,-2)
      -(2C2/3)^2 [2I4(2,2,-2,-2)+I4(2,-2,2,-2)]/2}.

Expanding these scalar loop integrals reproduces the ghost sector exactly
at r^-3, r^-5 and r^-7, independently of the matrix-word enumeration.

## Exact finite-rank data determine the all-rank polynomial

This is not a fit justified by a trend. The degree is bounded before
evaluating the ranks. For a word with l insertions and radius degree d,
the needed propagator frequency order is m=P+1-2l+d>=0. Let s be the number
of insertions carrying source generators. They have radius degree zero
and generator degree at most two. Every remaining insertion satisfies
ellipticity_degree <= 2-radius_degree. Hence, at ellipticity order e,

    2s+e <= 2l-d <= P+1.

SO(3) invariance makes the normalized source trace a polynomial in the
quadratic Casimir C2 of degree at most s. All coefficients and external
frequencies are rank-independent; the unnormalized trace supplies n.
Therefore W/n has Casimir degree at most floor((P+1-e)/2).

Both the pair coefficient (P=7,e=2) and the previous single-source cubic
coefficient (P=8,e=3) have degree at most three. Four distinct Casimirs
suffice. In a Gaussian-rational SU(2) basis, the exact coefficients are:

| n | C2 | W[z^2 epsilon^2/r^7] | W[z epsilon^3/r^8] |
| --- | --- | --- | --- |
| 1 | 0 | 0 | 0 |
| 2 | 3/4 | 35/192 | -35/192 |
| 3 | 2 | 35/48 | -35/48 |
| 4 | 15/4 | 175/96 | -175/96 |

After division by n, exact polynomial interpolation gives
+35C2/288 and -35C2/288, respectively. Thus the previous -35C/288
single-source coefficient is no longer a small-rank extrapolation.

The rational basis has J+ entries n-1-i and J- entries i+1 and is similar
to the usual Hermitian basis. Vertex denominators are known Gaussian
rationals. Scaled integer matrix products are admitted only when explicit
absolute row-sum bounds keep every product and trace below 2^53. Loop
weights and final sums use rational arithmetic. Tests separately compare
the rational and Hermitian representations and the previous enumerator.
The polynomial argument plus exact data is the proof; floating interpolation
alone would not have established it.

Scope: fixed one-loop coefficient, point probe, radial source, stated
inverse-distance orders. This is not an all-order Ward identity or a proof
of uniform accuracy of the full effective action at the readout time.

## Independent quantum check of the source correction

The isolated radial Hamiltonian expanded about the sphere has

    H2=omega_b n_b, y=(b+b^dagger)/sqrt(2C omega_b),
    H3=C omega_b y^3, omega_b=1/3.

First-order perturbation of BOTH external oscillator states gives

    <2_dressed|y|0_dressed> = sqrt(2)/(2 C omega_b^2).

This agrees with the holomorphic classical correction
(1/a)[b^dagger/sqrt(2C omega_b)]^2. The test computes the intermediate-state
sums directly. This validates the cubic radial-leg normalization; it does
not replace the full supersymmetric source-state dressing or the inclusive
sum over other source excitations.

The source action and its perturbative spectrum are established ingredients
from [Dasgupta, Sheikh-Jabbari and Van Raamsdonk](https://arxiv.org/html/hep-th/0205185).
The orbital benchmark remains
[Shin and Yoshida](https://arxiv.org/html/hep-th/0409045). No priority claim
is made for the mixed amplitudes or the normal-form interpretation.

## Effect on the conditional receiver bound

With Delta H=-Delta L=W and the previous action conventions, the pair
term in the chosen semiclassical quantum normal form is

    H_pair=b^dagger^2 F2+F2^dagger b^2,
    F2=h(K) a_+^2 a_-^2,
    h(K)=+105/[16(6K)^(9/2)].

Here Delta L=-W and the cycle Hamiltonian correction is -Delta L=W.
The pair term therefore has the positive sign of W; the previous single
radial term has the opposite sign. The norm bound is sign-independent,
but the implemented normal-form coefficient retains the physical relative
sign. A test matches it directly to the exact determinant coefficient.

For coherent probe occupations A,B, the Duhamel pair contribution obeys

    d_pair <= sqrt(2) t |h(k0)| A B,

using the exact Poisson factorial moments E[K(K-1)]=A^2 and
E[L(L-1)]=B^2. On the reference source vacuum, the one- and two-excitation
output vectors are orthogonal. The joint source-feedback bound is therefore
sqrt(d_single^2+d_pair^2), rather than their sum. Source anharmonicity need
not be small for this inequality.

For the previous L_distance=10,epsilon/r=.1,D=12 examples, d_pair is
1.26938e-7 at S=1e5 and 1.26938e-13 at S=1e8. It falls as S^-2, faster
than the calculated single-source channel's S^-1/2. The conditional
S=1e8 receiver error bound remains .00966457. This pair channel does not
close the window. These numbers first count one normalized uniform radial
mode per branch; the coincident-sphere extension follows directly below.

For K identical coincident irreps, write the radial fluctuation as
Ji^(n) tensor Phi, with Tr(T_A T_B)=delta_AB in the K-by-K multiplicity
space. Background vertices are proportional to its identity. A one-loop
word with two radial insertions therefore has multiplicity trace
Tr(Phi^2), not an independently chosen coupling of each mode. After
canonical normalization, the pair operator is proportional to

    sum_(A=0)^(K^2-1) b_A^dagger^2.

This is a gauge singlet, although a single traceless-mode excitation would
not be a physical isolated-source state. Its vacuum norm is sqrt(2)*K.
Thus the inclusive RADIAL pair bound is K times the uniform-mode bound.
For branches (S) and (S/2,S/2), multiply by 1 and 2 respectively. The pair
bounds at S=1e8 are 1.26938e-13 and 2.53876e-13; the displayed combined
receiver bound is unchanged to the quoted precision.

An explicit four-mode U(2) Fock-space test verifies norm squared 8 and
annihilation of the pair state by all three traceless Gauss generators.
The one-loop single-trace factorization is the reason this extension is
possible without repeating the determinant with an arbitrary new coupling.
It does not count non-radial bosonic or fermionic pairs, and does not remove
the quantum dressing/higher-order qualifications of the normal form.

## Next question and relation to the program

Two prior assumptions have become calculated results. That strengthens
the source/receiver self-consistency test; it does not turn a nondestructive
readout of a prepared semiclassical source into emergent spacetime.

Next: restore the source center-of-mass recoil and express the receiver
in the physical probe coordinates. The free center mode of the matrix
action allows an exact relative/center decomposition, which should be
used rather than a clamped source. Then audit other allowed source pairs,
including non-radial bosonic and fermionic channels. The coincident-sphere
multiplicity is settled only for the radial sector above.

Still missing: full dressed projected readout, complete source excitation
norm, higher-loop and higher-ellipticity error control, source-partition
transitions, and multi-probe dynamics. No public fragments or common
classicality/causal transition have been demonstrated. A novelty search
returned no decisive comparison; this is not evidence of priority.

Code: `bmn_source_pair_vertex.py`. Tests:
`python -m unittest test_bmn_source_pair_vertex -v` (eleven focused tests).

Follow-up: `BMN_RECOIL_RECEIVER_GATE.md` restores the aggregate source
center and maps the relative-mode readout to the actual probe. Recoil
raises the included-source disturbance estimate materially, although the
S=1e8 conditional receiver bound survives. A gauge-invariant transverse
probe quadrature is specified. Projector/slow-operator matching and the
quadrature phase reference remain unproved dynamical assumptions.
