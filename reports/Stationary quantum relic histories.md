# Can a gravitational probe record an overdensity in a stationary quantum field?

## Model

Four identical spinless bosons occupy a uniform lattice around a ring of radius \(R\). A fixed quartic interaction gives every unordered pair the softened three-dimensional Newtonian potential \(-Gm^2/\sqrt{d^2+0.16R^2}\), where \(d\) is the chord distance. The kinetic energy is the periodic second-difference Laplacian. There is no distinguished location in the source Hamiltonian. The arc is designated only when asking a question about density. This geometry has been used for classical studies of gravitational clustering. Here the field is quantized in the occupation-number basis. [Self-gravitating ring model](https://arxiv.org/abs/astro-ph/0009412)

Write \(E_R=\hbar^2/(2mR^2)\), \(t_R=\hbar/E_R\), and \(g=Gm^2/(R E_R)\). Compare \(g=0\) and \(g=4\), selecting in both cases the second-lowest eigenstate in the rotation-invariant, reflection-even subspace. This specifies a pure excited state without selecting it for its density or interference properties. Each site has exactly the same mean occupation. For each eigenstate the script checks the full-space energy residual and uniform mean density. The time evolution retains the full occupation basis, including all symmetry sectors populated by a local density alternative.

## Histories and probe

Define \(P_H\) as the projector onto occupations with at least three of the four quanta in a chosen quarter of the ring; \(P_L=I-P_H\). Sample at \(0,t_R/2,t_R\). For \(U=e^{-iHt_R/(2\hbar)}\), compute the branch vectors

\[
 |v_{abc}\rangle=P_c U P_b U P_a |\psi\rangle,\qquad a,b,c\in\{H,L\}.
\]

The probability of being dense at the final time without intermediate measurements is \(\|\sum_{ab}v_{abH}\|^2\). With density measurements at the first two times and the results discarded it is \(\sum_{ab}\|v_{abH}\|^2\). Their difference is the sum of the interference terms. The separate weights can be read as ordinary probabilities for unmeasured histories only when interference is sufficiently small. The measured return fraction \(\|v_{HHH}\|^2/\langle P_H\rangle\) says nothing about density between sampling times. These are histories of coarse mass, not measurements of individual positions. [Stationary states and decoherent histories](https://arxiv.org/abs/1608.05672)

In a separate run, add a distinguishable probe of equal mass on a concentric ring of radius \(2R\), initially in a pure angular-momentum eigenstate \(\ell=+1\) in units of \(\hbar\). Use the unsoftened inter-ring pair potential, whose minimum separation is \(R\). The initial source retains the same eigenstate at preparation. The joint source–probe product is not an eigenstate of the coupled Hamiltonian. Evolve the full joint wavefunction including backreaction. No intermediate measurements are made for the final angular-momentum statistic.

To quantify a record of the initial source density, prepare its normalized \(H\) and \(L\) components separately, evolve each, trace out the source, and evaluate \(D_{\rm p}=\tfrac12\|\rho_{\rm p}^{H}-\rho_{\rm p}^{L}\|_1\). For equal priors the best probe-only discrimination success is \((1+D_{\rm p})/2\). This operational test separates information about a particular overdensity from changes in probe angular momentum that could arise for other reasons. A different calculation in the script compares the conditional end states for HHH and LHH. Neither test converts interfering, unmeasured histories into classical alternatives by itself.

## Numerical checks and physical scope

The script checks norm preservation, the interference sum rule, stationarity without the probe, the free ground-state binomial density distribution, and vanishing probe response without coupling. All occupation configurations of the chosen lattice are included. Numerical matrix exponentiation has no perturbative expansion in gravity. The arc projector has sharp edges, and persistence statistics depend appreciably on grid spacing. Refine the grid when comparing numbers. Do not interpret any one value as a continuum prediction.

Example command (from the reports directory):

    python quantum_relic_histories.py --sites 20 --gravity 4 --state 1 --probe

On 16 and 20 sites without a probe the dense-arc probability is 0.182 and 0.175. At those resolutions, including the probe gives probabilities of leaving its initial momentum of 0.704 and 0.699 and initial-density record distances of 0.527 and 0.497. At 20 sites in the isolated source, the four diagonal history weights for final H sum to 0.0898 while the coherent final probability is 0.1746. The equal-energy-phase stationarity of the source is compatible with a nonzero, observable-in-principle interference term. The no-gravity control at 20 sites has dense-arc probability 0.1154.

On the finest grid (24 sites), without the probe the initial and final dense probability is 0.1718, the incoherent sum is 0.08756, and the measured HHH return fraction conditional on initial H is 0.1388. Its free controls are 0.1152 for the snapshot and 0.03977 for the return fraction. With the probe, the final dense probability is 0.1772 and the incoherent sum is 0.1004. The probability of changing probe momentum is 0.6994 and its initial-density record distance is 0.4847.

The ring constrains motion, the radius and softening set lengths, and only four mass quanta are present. No clump location or initial clumped profile is imposed. The selected coupling demonstrates collective effects on the quantum kinetic timescale. At the unreduced Planck mass \(m_{\rm P}=\sqrt{\hbar c/G}\), \(g=4\) implies \(R=2\ell_{\rm P}\), where this Newtonian model fails. No galactic timescale, clump mass, or SIDM cross section follows from these numbers.
