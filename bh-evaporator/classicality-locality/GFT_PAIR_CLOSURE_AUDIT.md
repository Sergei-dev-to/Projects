# Pair correlations cannot be closed by their means

Status: verified finite-mode algebra diagnostic. Not a common-emergence
mechanism, not a corrected GFT cosmology, and not originality clearance.

## Source gate

[Jercher, Marchetti and Pithis, 2308.13261v2](https://arxiv.org/html/2308.13261)
uses mean equations and GR matching for its correlation ansatz. Appendix B
claims that higher Schwinger-Dyson equations add no constraints in the free,
linearized setting. Its mixed-pair contribution in HTML Eq. (150), PDF
Eq. (B.3), lacks a mixed second derivative. Both formats were checked.

[Gielen, 2412.07847v3, Section III.1](https://arxiv.org/html/2412.07847)
already distinguishes free one- and two-point equations and warns about
operator ordering and the physical Hilbert space. Those foundational
concerns are prior art. The following is an independent finite-mode check,
not a replacement for that physical-Hilbert-space construction.

## Exact algebra to first order

Let a and b be independent bosonic annihilators. Take normalized coherent
states with arbitrary finite amplitudes alpha and beta, and define

```
|psi(e)> = N(e) (1 + e*a^dagger*b^dagger) |alpha,beta>.
```

For a normal-ordered polynomial O, write its symbol as
O(alpha*,alpha,beta*,beta). Treat the four arguments as independent when
differentiating. Normalization cancels the term proportional to O itself.
The first-order expectation is

```
<O>_e = O
  + e [beta* d_alpha O + alpha* d_beta O + d_alpha d_beta O]
  + e* [beta d_alpha* O + alpha d_beta* O + d_alpha* d_beta* O]
  + O(|e|^2).
```

For a non-Hermitian O the second bracket is NOT simply the complex
conjugate of the first. For Hermitian O the usual conjugation shorthand
is legitimate. The identity follows by commuting both creation
operators through O on the ket side, and both annihilation operators
through O on the bra side. It requires no dynamical assumptions.

In particular,

```
<a> = alpha + e * conj(beta) + O(|e|^2)
<b> = beta  + e * conj(alpha) + O(|e|^2)
<ab> = alpha*beta + e*(|alpha|^2 + |beta|^2 + 1) + O(|e|^2)
<ab> - <a><b> = e + O(|e|^2).
```

The connected contribution survives for nonzero coherent backgrounds;
it is not an artefact of taking the condensate to zero. Large backgrounds
can make it relatively small in an unconnected observable, but it is
the leading term in this connected observable. Discarding it is therefore
an additional mean-field approximation, not a consequence of being
first order in the pair perturbation.

The simplest exact check sets alpha=beta=0:

```
|psi(e)> = (|00> + e|11>)/sqrt(1+|e|^2),
<a> = <b> = 0,
<ab> = e/(1+|e|^2).
```

Thus the Hermitian observable ab+a^dagger*b^dagger has expectation
2*Re(e)/(1+|e|^2). A formula retaining only condensate-weighted first
derivatives would miss it entirely.

## What follows, and what does not

The displayed general expectation formula in Appendix B is incomplete
for the pair state it is intended to describe. Consequently it cannot
justify treating mixed connected correlations as dynamically arbitrary.
This does NOT show that the paper's one-body volume formula is wrong:
for a one-body number observable the missing mixed second derivative
vanishes. Recomputing one-body means would not resolve this issue.

For a free theory with a consistently specified two-point prescription,
an insertion from the opposite sector tests a connected covariance, not
just the field mean. Schematically, once the mean terms are removed,
such equations constrain K_+ C_+- and C_+- K_-^T. Their exact physical
meaning depends on the chosen GFT quantization and relational smearing.
Do not impose a strong operator constraint or a time-ordered path-integral
identity on an arbitrary kinematical state without making that choice.

A separate conventional unitary control is unambiguous. Under

```
H = omega_a*a^dagger*a + omega_b*b^dagger*b,
C_ab(t) = exp[-i*(omega_a+omega_b)*t]*C_ab(0).
```

The vacuum-pair state has identically zero field means for all t, yet its
pair correlation obeys this nontrivial equation. A path assigning an
arbitrary time-dependent pair coefficient would pass the zero-mean test
and generally fail the actual dynamics. This is not an identification of
H with the two-sector GFT constraint.

## Secondary issue, kept separate

There is also a solution-space caution in the inference following the
source's timelike perturbation equation. Even granting a spatially uniform
source, the mathematical equation

```
(d_t^2 + 2*mu*d_t - beta + gamma*Laplacian) X = F(t)
```

does not force X to be spatially uniform. On a torus one may add
u_k(t)*exp(i*k.x), k!=0, with

```
u_k'' + 2*mu*u_k' - (beta + gamma*|k|^2)*u_k = 0.
```

Initial/boundary restrictions can remove these modes, but the displayed
PDE alone cannot. We have not reconstructed the full unsmeared source
convolution or all physical admissibility conditions, so this is a
conditional caution, not a claimed corrected cosmological prediction.

## One-body control with no inter-sector entanglement

There is a second, independent check of what the retained observables can
establish. For finitely many modes c_i, let m be the coherent amplitude
vector and Z a complex symmetric matrix. With real small e, use

```
|psi(e)> = N(e) [1 + (e/2) sum_ij Z_ij c_i^dagger c_j^dagger] |m>.
d = Z conj(m),
<c_i> = m_i + e*d_i + O(e^2).
```

For every number-conserving one-body operator Q_A = c^dagger A c,

```
<Q_A> = m^dagger A m
        + e*(d^dagger A m + m^dagger A d) + O(e^2).
```

This equals its expectation in the product coherent state |m+e*d> to
the retained order. The assertion holds for all matrices A, not just
volume weights. It follows either from the preceding derivative rule
or by separating c into its mean and centered annihilator: the centered
normal covariance <delta c_i^dagger delta c_j> starts at order e^2.
The anomalous covariance, in contrast, is

```
<c_i c_j> - <c_i><c_j> = e*Z_ij + O(e^2),
```

and vanishes in the coherent product control. Nonzero cross-sector
entries of Z therefore can change quantum correlations without giving
an independently identifiable first-order contribution to any one-body
mean beyond the shift d.

Scope matters. This is a finite-mode kinematical comparison, at fixed
finite m before e tends to zero. It does not say that the product control
obeys every peaking restriction imposed on the original ansatz, nor that
a family of such controls is an orbit of a common physical Hamiltonian.
It also does not equate variances, measurement distributions, or general
relational observables with nonlinear number dependence. Nevertheless,
one-body mean matching alone cannot certify that entanglement is the
physical cause of the reconstructed geometry. A dynamical or higher-
correlation test is indispensable.

## Program consequence

Do not append record receivers to this underdetermined ansatz and try to
select its GR-matching function by an information criterion. First fix a
physical unitary or constrained dynamics and retain the connected
correlations that the information criterion is supposed to measure.
Otherwise a missing equation can be mistaken for room for a new mechanism.

The original aim remains unmet. This calculation blocks a specific
unsupported shortcut; it does not establish common emergence or rule out
an interacting, physically completed GFT model.

Verification: `python -m unittest test_gft_pair_closure -v` passes five
tests in 0.140s. They check arbitrary normal-ordered monomials, connected
subtraction at nonzero backgrounds, exact normalized vacuum-pair
expectations, independent free unitary pair evolution, and the full
two-mode one-body matrix against its product-state control. Both real
and imaginary pair-perturbation directions are checked.

## Follow-through: nonlinear relational volume

[Marchetti and Wilson-Ewing, 2412.14622v2](https://arxiv.org/html/2412.14622v2)
construct a clock POVM and relational observables via a Jordan product.
Read Sections 3.2/3.3, 4.1, and selected 4.3. Their synchronized projection
is explicitly not an invertible change of perspective. No dynamical
synchronization or record generation should be inferred from it.

Here is an independent two-mode reduction of their occupation-weighted
clock effect. Assign mode a to a clock bin A and mode b to its complement.
On occupation states define E_A=n/(n+m), with E_A=0 on the vacuum. Take
V=v_a*n+v_b*m. V and E_A commute, so there is no Jordan-ordering issue:

```
F = V E_A = (v_a*n + v_b*m)*n/(n+m),  F(0,0)=0.
```

This is an unnormalized event-weighted volume, not a conditional mean
divided by an event probability and not a spatially local volume. For
equal volume weights it is exactly v_a*n for every state, not merely
for coherent states; the previous one-body control therefore survives.
Different volume weights make F genuinely nonlinear in occupations.

For positive real alpha=sqrt(L*p), beta=sqrt(L*(1-p)), compare the pair
state with the coherent control |alpha+e*beta, beta+e*alpha>. Define D_L
as the derivative at e=0 of their difference in <F>. Poisson coherent-state
weights and the creation-operator recurrence give, for any diagonal F,

```
D_L = 2*alpha*beta * E[Delta_n Delta_m F(n,m)],
n ~ Poisson(L*p), m ~ Poisson(L*(1-p)), independently.
```

The two forward differences remove both coherent mean-shift contributions.
Writing s=n+m and Delta_v=v_a-v_b, direct arithmetic yields

```
Delta_n Delta_m F = -Delta_v*(2*n*m+s)/[s*(s+1)*(s+2)],  s>0,
Delta_n Delta_m F(0,0) = -Delta_v/2.
```

Let q=1-p. Conditioning on s gives E[n*m|s]=s*(s-1)*p*q, hence

```
D_L = -2*L*sqrt(p*q)*Delta_v *
  [exp(-L)/2 + sum_(s>=1) Poisson_L(s)*(2*(s-1)*p*q+1)/((s+1)*(s+2))].
```

An independently useful integral form of the bracket is

```
1/2 * [exp(-L) + integral_0^1 (1-t)^2 *
                         (2*L^2*p*q*t+L)*exp(L*(t-1)) dt].
```

Changing variables to u=L*(1-t) proves

```
lim_(L->infinity) D_L = -4*Delta_v*[p*(1-p)]^(3/2).
```

Indeed, with I_k(L)=integral_0^L u^k exp(-u) du, the exact expression is

```
D_L = -Delta_v*sqrt(p*q) *
        [L*exp(-L) + 2*p*q*I_2(L) + (I_2(L)-2*p*q*I_3(L))/L].
```

I_2 tends to 2 and I_3 to 6. Thus the linear sensitivity stays finite
in absolute volume units, while the baseline event-weighted volume grows
as L for fixed p and positive volume weights. Its relative sensitivity
vanishes as 1/L. This is an ordered limit: differentiate at e=0 first,
then increase L. The linearized state is not uniformly valid for fixed e
at arbitrary L; no fixed-e thermodynamic assertion follows here.

This calculation breaks the product-coherent control for a specific
nonlinear relational observable. It does NOT make that observable an
entanglement witness: F is diagonal in occupations, so deleting all
occupation-basis coherences preserves its statistics exactly. A classical
correlated occupation distribution can reproduce the result. Nor does
the calculation provide a causal cone, physical GFT evolution, or public
record dynamics.

Priority check: the source explicitly anticipates differences beyond
coherent states. Focused searches did not locate this pair/control
coefficient, but do not establish its originality. Poisson difference
identities and the asymptotic method are standard. Classification:
candidate technical application, not an original common mechanism.

Two additional tests compare the integral to independent truncated Fock
space derivatives, a Poisson sum, and the large-L limit. All seven focused
tests pass in .034s. The preceding full suite (before these two additions)
passed 470 tests in 35.715s; final verification follows.

Final verification: 472 tests pass in 35.617s. No live execution sessions
remain. The original common-emergence goal remains active and unmet.
