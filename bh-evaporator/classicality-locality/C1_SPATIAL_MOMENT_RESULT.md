# Native records and accessible extra moments after folding

Date: 2026-09-07. Executed diagnostic; no original common-origin claim.

## What this changes

The preceding global current readout already contained the branch label
initially. Here the entire exterior reduced state is initially independent
of that label. Closed evolution later exports readable records to two
disjoint regions. Separately, a native local momentum-squared observable
resolves information beyond the two-edge fluid closure after folding.

This answers a limited access question. It does NOT demonstrate emergent
locality, gravity, durable memories, or a gravitational horizon. In
particular, eigenvalue-space observables are not automatically local
string-target observables under the nonlocal leg-pole map.

## Exact finite quantum experiment

`c1_spatial_export.py` uses M sites on a ring of length L=2*pi, with
dx=L/M. Occupy plane waves k=-K,...,K, K=floor(p_F/hbar), p_F=1.
The two branches are the Slater determinants of orbitals

    V_s(j,k) = exp(i*k*x_j + i*s*A*b(x_j)/hbar)/sqrt(M), s=+/-1,
    b(x) = exp(1-1/(1-(x/w)^2)) for |x|<w, otherwise zero,
    A=.5, w=.7.

The pulse is a local number-generated unitary. Initial exterior orbitals,
and hence their full restricted Gaussian states, are identical. This is
not merely equality of an observable mean. Initial density is identical
everywhere; the pulse changes currents. A controlling reference qubit
would encode its chosen basis through this preparation; there is no
spontaneous selection of that basis in the calculation.

Evolution is the exact finite nearest-neighbor hopping Hamiltonian with
dispersion hbar^2*(1-cos(k*dx))/dx^2. FFT evolution is tested against an
independently assembled dense Hamiltonian. Both Fermi edges are present.
The optional spectral p^2/2 evolution is a continuum comparison only:
the finite spectral-cutoff Hamiltonian is not nearest-neighbor local.

The continuum classical characteristics are x=q+t*p(q), modulo L, with
p(q)=+/-p_F+s*A*b'(q). First folds occur at .04652072 (s=-) and
.23563836 (s=+). These continuum fold times are not exact finite-lattice
caustic times. At t=.5,x=1.2 the minus branch has four edges:

    -1, 1, 1.09336977, 1.77520655.

The plus branch at that position still has two edges. Both branches have
folded somewhere, not in every receiver or at every point.

## New spatial count records

At t=.5 take intervals |x-1.2|<.3 and |x+1.2|<.3. Their number observables
commute. Count probabilities are obtained from the eigenvalues lambda_a
of V_F^dagger V_F via product_a(1-lambda_a+lambda_a*z). This algorithm is
independently checked against explicit Fock-space determinant probabilities.

For M=4096,hbar=.0125,N=161, both observers can use the SAME rule:

    count <=16: plus branch; count >=17: minus branch.

Conditional errors (minus,plus) are .00014327532046 and .00518584552894.
Equal-prior error per observer is .00266456042470. Initially it is .5.
For a simultaneous readout the union bound gives any-error probability
at most .00532913 averaged over branches, or .01037170 in the worse
branch. No independence or product-of-error assumption is made.

Controls at hbar=.025,N=81, same receiver:

| M | Lattice equal-prior error | Spectral error |
| --- | --- | --- |
| 1024 | .04319190 | .04754537 |
| 2048 | .04680144 | .04808600 |
| 4096 | .04753034 | .04784751 |

At hbar=.0125,M=4096 the spectral error is .00265015, close to the
lattice result. This is a convergence check, not a certified continuum
error bound; interval endpoints sample slightly different site sets.
Exploratory later-time records deteriorate. No persistence claim.

## Extra moment access

Let m_r(x)=integral dp p^r n(x,p), with occupation n=0 or 1. A single
occupied momentum interval necessarily satisfies

    m_2 = m_1^2/m_0 + m_0^3/12.

For any 0<=n<=1 with the same m_0,m_1, the right side is the MINIMUM
m_2. To see this, set u=m_1/m_0, a=m_0/2, and I=1_{|p-u|<a}.
The integral of ((p-u)^2-a^2)*(n-I) is nonnegative pointwise, since both
factors have the same sign inside and outside the interval. Its integral
is precisely the stress excess at fixed m_0,m_1. This is a classical
phase-space inequality, NOT a quantum operator inequality or novelty claim.

`c1_local_moments.py` uses a positive smooth normalized window W supported
in |x-1.4|<.65, entirely outside the pulse, and the centered local
finite-difference momentum P. The one-body operators are

    A_0=W, A_1=(WP+PW)/2, A_2=PWP,
    Y_r=2*pi*hbar*dGamma(A_r).

PWP is a local momentum-squared observable, not exactly twice the lattice
energy density at finite dx. Its continuum symbol is W*p^2. Supports
expand by at most one site beyond the window; reflected receiver
operators commute exactly. Observables within ONE receiver need not
commute. This calculation does not assume simultaneous precise readings
of density, current and stress there.

For occupied orbitals V the full symmetrized covariance is computed as

    Cov(Y_i,Y_j)=(2*pi*hbar)^2 Re[Tr((A_i V)^dagger A_j V)
                         -Tr((V^dagger A_i V)(V^dagger A_j V))].

It is checked against independently lifted many-fermion operators, not
against another implementation of the same Wick formula.

At t=.5 in the minus branch, classical window averages (801 quadrature
points) are (2.44048056,.72764563,1.92675985). Integrating the POINTWISE
two-edge stress from the same density/current gives 1.46931325: excess
.45744660. Applying closure to averaged density/current is different and
must not be substituted. The independent plus branch in the narrower
window is a two-edge zero-excess control.

| hbar | M | Exact mean Y_2 | Exact variance Y_2 |
| --- | --- | --- | --- |
| .025 | 2048 | 1.94016911 | .08025885 |
| .0125 | 4096 | 1.92799638 | .01994392 |
| .00625 | 8192 | 1.91951769 | .00495623 |
| .00625 | 16384 | 1.93280763 | .00499704 |

The first three rows keep dx/hbar fixed, so their lattice-symbol bias
does not vanish in that sequence. The last row explicitly controls it.
201 versus 801 classical samples changes the closure by .000055.
Root enumeration near double roots is numerical, not interval-certified.

For the last row, Cantelli's inequality bounds the probability of finding
Y_2 <= 1.46931325+.1 by about .03645. The reflected receiver has the same
bound; the union bound is about .07290. This is a ONE-STATE concentration
test relative to a known closure prediction, not a binary hypothesis
test with a constructed matching two-edge quantum state. Density/current
profiles in that prediction are theoretical inputs, not simultaneous
single-shot measurements. It therefore establishes native access to an
extra moment, not a new independent redundantly encoded moment label.

## Prior-art audit and interpretation

- [Das and Mathur](https://arxiv.org/html/hep-th/9507141) already identify
  extra fold variables with collective quantum dispersions and call them
  additional classical quantities. Main text read. Our access test is
  consistent with that, not a reversal or discovery of their conclusion.
- [Ruggiero et al., 2107.05655](https://arxiv.org/html/2107.05655), Sections
  I and II.1 read: split Fermi seas need more hydrodynamic fields; quantum
  fluctuations require a further theory. This directly precedes the
  conceptual distinction tested here. Other sections not yet audited.
- [Urilyon et al., 2403.08875v2](https://arxiv.org/html/2403.08875v2),
  introduction and Section III through III.1.2 read: phase-space shock
  transport and microscopic interference are direct adjacent prior art.
- [Marques, 2020 thesis](https://repositorio.ufmg.br/items/4305cf2f-685f-45de-a8cf-39d445c81a52),
  Chapter 6.2-6.4 and conclusions read from the downloaded PDF. It studies
  a trapped Fermi environment and an impurity, with fermion-fraction
  distinguishability still incomplete. This already proposes fermionic
  Darwinism; our spatial pulse protocol is different, not evidence of
  priority. No reliance on its intermediate formulas for our calculation.

The useful conclusion is that collective closure failure, quantum
fluctuations, and loss of locally readable information are not equivalent
diagnostics in this toy model. It does not establish that they are always
independent, nor settle how a string-target observer accesses the states.

## Verification and next gate

Run `python -m unittest test_c1_spatial_export test_c1_local_moments -v`:
12 tests pass, 1.428 s. `python c1_local_moments.py` reproduces the moment
table and one-sided probability bounds. No common library changed.

Stop more receiver/size sweeps. The consequential next gate is the actual
map of observer algebras from fermions to string target space, especially
the leg-pole transform and its nonlinear validity after folds. A nonlocal
field redefinition must not silently turn native records into local
spacetime records. First read the physical map and its regime of validity;
do not invent a Fourier filter and call its outputs string observers.
