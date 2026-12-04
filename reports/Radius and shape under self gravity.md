# Radial coherence in a self-gravitating quantum trimer

Three identical spinless bosons in three spatial dimensions start in a pure state with independent size and shape. Under their mutual Newtonian attraction the purity of the size coordinate falls from 1 to about 0.50 and recovers to 0.82 over four initial dynamical times. At two dynamical times two radii spanning the middle half of the *current* distribution have normalized coherence 0.21, whereas the two radii spanning the middle half of the *initial* distribution retain 0.98. The depletion is selective and partially reversible. The model contains no baryons, radiation, expansion or explicit noise.

## Model and preparation

With the center of mass removed, take mass-normalized Jacobi vectors \(\mathbf x=(\mathbf r_1-\mathbf r_2)/\sqrt2\) and \(\mathbf y=(\mathbf r_1+\mathbf r_2-2\mathbf r_3)/\sqrt6\). Their hyperradius \(R=(x^2+y^2)^{1/2}\) equals \(\sqrt3\) times the rms particle distance from the center in a given configuration. At total angular momentum zero, the other two internal coordinates \(\Omega\) specify the triangle's shape. The potential is \(-Gm^2 W(\Omega)/R\), where \(W=\sum_{i<j}R/r_{ij}\). The physical reason for the coupling is that triangles of equal overall size can have very different pair separations.

Choose a length \(L\), set \(G=m=L=1\), and take \(\hbar/\sqrt{Gm^3L}=0.45\). The initial angular state is constant. After absorbing the six-dimensional radial Jacobian into the wavefunction, the real radial amplitude is proportional to \(\exp[-(R-\sqrt3)^2/(4\sigma^2)] [1-\exp(-(R/0.24)^2)]^{5/4}\), with \(\sigma=0.24\). The last factor enforces regularity at the origin. This is one packet coherent across a continuum of radii. Its initial radial probability is centered close to \(\sqrt3\); its radial current vanishes. The mean energy is approximately \(-1.548\,Gm^2/L\). This preparation permits contraction and re-expansion; it is neither an equilibrium halo nor a cosmological production model. Negative mean energy alone does not put every component below the breakup threshold.

Times are in units of \(t_{\rm dyn}=[r_{\rm rms}(0)^3/(3Gm)]^{1/2}\), where \(r_{\rm rms}(0)=\sqrt{\langle R^2\rangle/3}=1.00955 L\). This is a reference time constructed from initial size and mass. The measured first minimum in rms size occurs near \(1.25\,t_{\rm dyn}\), after a roughly 4% contraction. Most of the later expansion and the partial recovery occur after that minimum.

## Reduced state and numerical evolution

Expand the Jacobian-weighted amplitude in permutation-symmetric, total-angular-momentum-zero hyperspherical harmonics, with radial coefficients \(u_a(R)\) and angular degrees \(K_a\). In these units the coupled radial Hamiltonian is

\[
H_{ab}=\delta_{ab}\frac{\hbar^2}{2}
\left[-\partial_R^2+\frac{(K_a+2)^2-1/4}{R^2}\right]
-\frac{\langle a|W|b\rangle}{R}.
\]

The code projects all permutations, evaluates the unsoftened pair potential by Gauss–Jacobi and Gauss–Legendre quadrature, and uses a centered radial difference and a unitary Crank–Nicolson step. The angular measure incorporates the integrable binary-collision singularity. The production run uses \(K_{\max}=48\), 61 symmetric shape channels, radial spacing \(0.016L\), an outer Dirichlet boundary at \(14L\), and 240 steps per initial dynamical time. This is a converged-in-practice few-body calculation with finite numerical cutoffs.

\[
\rho_R(R,R')=\sum_a u_a(R)u_a^*(R'), \qquad
{\cal V}(R,R')=\frac{|\rho_R(R,R')|}{\sqrt{\rho_R(R,R)\rho_R(R',R')}}.
\]

The global state evolves unitarily. The radial purity \({\cal P}=\mathrm{Tr}\rho_R^2\) averages over the radial distribution. The visibility \({\cal V}\) equals the overlap magnitude of the shape states at two specified radii. Purity loss alone cannot identify which radii have become distinguishable. The fixed radii below are \(1.568L\) and \(1.888L\), the initial quartiles on the production grid. Current quartiles sample a changing pair of radii and do not follow fixed branches.

| \(t/t_{\rm dyn}\) | Cloud rms radius / \(L\) | Radial purity | Visibility at fixed radii | Visibility at current quartiles |
|---:|---:|---:|---:|---:|
| 0 | 1.010 | 1.000 | 1.000 | 1.000 |
| 1 | 0.972 | 0.803 | 0.987 | 0.859 |
| 1.25 | 0.967 | 0.672 | 0.973 | 0.425 |
| 2 | 1.030 | 0.507 | 0.985 | 0.214 |
| 2.30 | 1.085 | 0.500 | 0.993 | 0.284 |
| 4 | 1.517 | 0.817 | 0.993 | 0.972 |

At two dynamical times the current quartiles are at hyperradii 0.816 and 2.016, compared with 1.568 and 1.888 initially. Spreading has given substantial weight to configurations whose conditional shapes differ much more. Thus the decrease in the current-quartile curve combines changing radii with the evolution of shape at each radius.

## Controls and accuracy

- **Gravity switched off.** The initial angular channel remains the only occupied one. The packet spreads, and radial purity and visibility stay at 1.
- **Shape-independent attraction.** Replacing \(W\) by its initial angular average \(16/(\pi\sqrt2)\) preserves the initial mean potential as a function of radius and produces contraction. The radius still stays pure. The shape dependence of the pair potential is essential for the observed effect.
- **Stationary control.** An independently diagonalized eigenstate of the full \(K_{\max}=16\) discretization has energy \(-5.29073\) and radial purity 0.997576. Its eigenvector residual is below \(10^{-12}\); its radial purity is constant to numerical precision during propagation. It already has a small radius–shape correlation.
- **Refinement.** Increasing \(K_{\max}\) from 40 to 48 at fixed radial and time resolution changes the sampled purity curve by at most 0.0031 and fixed-radius visibility by at most 0.00057. At \(K_{\max}=28\), refining the radial spacing from 0.020 to 0.0125 and doubling the step count changes purity by less than 0.00064. The production norm differs from 1 by less than \(3\times10^{-13}\), the energy drift is below \(5\times10^{-13}\), and the maximum probability in the outer 15% of the box is below \(4\times10^{-5}\). Resolution differences are empirical checks, not rigorous error bounds. Partial recovery within the simulated interval does not demonstrate an exact recurrence.

## Dependence on particle number at early times

There is also a calculation before angular truncation. For a product of a radial packet and a uniform shape in \(D=3(N-1)\) relative dimensions, the free Hamiltonian preserves the initial angular channel. The entangling part of the initial evolution comes entirely from the product interaction \(-Gm^2 W/R\). Expansion about \(t=0\) gives

\[
1-{\cal P}(t)=\frac{2(Gm^2)^2t^2}{\hbar^2}
  {\rm Var}(1/R)\,{\rm Var}(W)+o(t^2).
\]

For completeness, with \(p=N(N-1)/2\) and uniform hyperangles,
\[
\langle W\rangle=p\sqrt{2/\pi}\,\Gamma(D/2)/\Gamma((D-1)/2),\qquad
\langle W^2\rangle=(D-2)\left[p/2+2{N\choose3}+(6/\pi){N\choose4}\right].
\]
These follow by sampling the relative coordinates as an isotropic Gaussian: its direction is uniform and independent of its radius. In the double sum over pairs one counts coincident pairs, pairs sharing one mass, and disjoint pairs. The displacement vectors of pairs sharing a mass have Gaussian correlation magnitude \(1/2\); disjoint pairs are independent.

Keeping the initial distribution of \(R/\sqrt N\), the individual mass, and \(\hbar\) fixed and using \(t_{\rm dyn}^2=r_{\rm rms}(0)^3/(NGm)\), the coefficients of \((t/t_{\rm dyn})^2\) for \(N=2,3,4,8,16\) are respectively **0, 0.0265, 0.0612, 0.239 and 0.726**. The two-body result vanishes exactly because \(W\) is constant. These numbers give the initial curvature only. The finite-time evolution above was computed for three particles; larger-\(N\) recovery times and the order of baryonic and internal decoherence remain undetermined.

As an independent check, using the projected angular variance on the same 16th-degree angular grid predicts an initial purity-loss coefficient of 0.05789073 per squared code time. A single time step of 0.00025 gives 0.05789085, a relative difference of about two parts per million.

The accompanying Python script reproduces the short-time coefficients, controls, resolution runs, CSV and figure. The CSV gives radii in units of \(L\), energy in \(Gm^2/L\), and time in units of the initial packet's dynamical time. The stationary control uses the same reference time as the packet.
