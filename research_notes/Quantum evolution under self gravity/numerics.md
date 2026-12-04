# Quantum evolution under dark-matter self-gravity

## What did the exact few-mode calculations establish?

### Takeaway

The most direct numerical benchmark is Eberhardt et al.'s five-mode bosonic Hamiltonian. They evolved the amplitudes of the many-body state and found that **two definitions of quantum breaktime give different scalings even for the same coherent initial state and attractive long-range interaction**. [Eberhardt et al., Figs. 3–6](https://arxiv.org/pdf/2111.00050)

### Cited Findings

- **Reproducible setup.** QIBS integrates the Schrödinger equation in a Fock basis partitioned by conserved total particle number and momentum. The gravity-like test uses five momentum modes, quadratic dispersion \(\omega_j=j^2/2\), attractive coupling \(C=-0.1/r\), and zero contact interaction. Initial mean occupations are \((0,2r,2r,r,0)\). Scaling the coupling with occupation holds the classical evolution fixed. The authors compare coherent, fixed-total-number single-orbital, and mode-by-mode number states. “Exact” applies to the retained modes and sectors, with finite time steps and at least 0.999 initial norm retained for the superpositions. [§§ III–IV.A and Eq. 35](https://arxiv.org/pdf/2111.00050) · [QIBS code](https://github.com/andillio/QIBS)
- **Observable matters.** They track mode occupations, field amplitudes, quadrature squeezing, and the one-body matrix \(M_{ij}=\langle a_i^\dagger a_j\rangle\). For coherent initial data, \(Q=\sum_i(\langle a_i^\dagger a_i\rangle-|\langle a_i\rangle|^2)/N\) reaches 0.15 on a time fitted by \(\log N\) in the gravity-like test. The time when the largest eigenvalue of \(M\) falls below \(0.9N\) instead fits a power law over the simulated range. Mode occupation numbers for the fragmented number-state initial condition diverge from the chosen single classical trajectory on a dynamical time. [Figs. 3, 5–9 and conclusions](https://arxiv.org/pdf/2111.00050)

### Inferences

- For a fixed-total-number state, \(\langle a_i\rangle=0\) by number conservation, so \(Q=1\) even for a perfectly condensed orbital. For a number-conserving independent calculation, mode occupations and \(\lambda_{\max}(M)/N\) give meaningful comparisons from the initial time. [Definitions and field-number-state test](https://arxiv.org/pdf/2111.00050)

### Gaps

- Five modes test the solver and low-order observables in a finite Hamiltonian. They provide no continuum or galactic-scale convergence test. [Eberhardt et al., §§ IV–V](https://arxiv.org/pdf/2111.00050)

## What was validated in the larger self-gravitating simulations?

### Takeaway

The field-moment method was checked against small exact systems. The larger truncated-Wigner runs were checked for numerical convergence and consistency across methods and dimensions. These support different levels of confidence. [Exact moment benchmarks](https://arxiv.org/pdf/2108.08849) · [Wigner convergence tests](https://arxiv.org/pdf/2310.07119)

### Cited Findings

| Calculation | What was evolved and checked |
|---|---|
| **Field-moment benchmark** | CHiMES evolves \(\langle a_i\rangle\) and the normal and anomalous second central moments, truncating higher moments. Against exact single-mode Kerr and five-mode interacting solutions, including long-range attraction, it reproduces the field amplitude and \(Q\) through the chosen break threshold. Accuracy depends on initially small fluctuations and a hierarchy of moments. [Figs. 2–3, 5–6](https://arxiv.org/pdf/2108.08849) |
| **1D gravitational collapse, 2022** | Eberhardt, Kopp & Abel evolved a sinusoidal overdensity with 256 modes. At fixed classical dynamics, the time to \(Q=0.15\) scales logarithmically with occupation for crossings during nonlinear infall and as a power law for crossings after collapse. The authors explicitly leave the late condensed core unresolved once the moment truncation fails. [Eq. 14 and Figs. 1–6](https://arxiv.org/pdf/2206.06519) |
| **1D–3D truncated Wigner, 2024** | Coherent-state Wigner samples evolve independently under Schrödinger–Poisson, each with its own gravitational potential. The runs include 3D collapse and a stable object, plus a 2D merger. They track \(Q\), mean spatial density, and amplitude and phase variance. \(Q\) grows approximately exponentially during nonlinear growth and quadratically in the stable case. When corrections become large, interference granules lose contrast in the **ensemble-mean density**. Figs. 4–5 check occupation rescaling, grid resolution and sample count. Appendix C compares matched dynamical times across dimensions. [§§ III–V and Appendix C](https://arxiv.org/pdf/2310.07119) · [MSM code](https://github.com/andillio/MSM) |

### Inferences

- The 2024 fit \(t_{\rm br}\sim t_{\rm dyn}\ln N/7\) uses \(Q\sim1\) during nonlinear growth. The authors extrapolate small-\(Q\) growth to physical occupations. Their illustrative 65 Gyr dwarf-halo breaktime therefore depends on the growth regime and dynamical time. Smoothing in a mean density also leaves open the variance of density in an individual realization. [Eqs. 49–50, 78 and § VII](https://arxiv.org/pdf/2310.07119)

### Gaps

- Increasing the grid and sample count tests convergence of the truncated-Wigner solution. It does not measure the error from discarding higher derivatives in the exact Wigner equation once fine structure develops. I found no exact 3D halo benchmark for the extrapolated breaktime or for late-time connected density correlations. [Method and checks, §§ II–III](https://arxiv.org/pdf/2310.07119)

## What do independent papers add through 20 November 2026?

### Takeaway

Independent work supplies useful comparisons for isolated collapse and internal mode correlations. The closest recent exact result follows entanglement and revivals in two dark modes. [Lentz et al.](https://academic.oup.com/mnras/article/493/4/5944/5801026) · [Fragkos & Pikovski, § III](https://arxiv.org/html/2610.25466v1)

### Cited Findings

- **Independent halo calculation.** Lentz et al. simulate isolated axion and collisionless collapse using a phase-space model with an exchange-correlation force. Increasing the assumed correlations accelerates infall and changes velocity dispersion, while the final radial density profile changes relatively little. They check time step, force softening and particle sampling. The simulated particles sample a reduced kinetic model with a prescribed correlation parameter. [§§ 4, 6–7 and numerical convergence appendix](https://academic.oup.com/mnras/article/493/4/5944/5801026)
- **Independent citing calculation with an exact observable.** Fragkos & Pikovski (October 2026 preprint) project the gravitational interaction onto two modes, then solve the restricted self- and cross-Kerr Hamiltonian analytically for initially coherent modes. They obtain a reduced density matrix, quadrature variance and linear entropy. Tracing one dark mode gives loss and complete revival of the other's coherence while the joint state stays pure. Mode-changing terms of the general projected Hamiltonian are omitted in the solvable example. [§ III.B, Eqs. 19–31](https://arxiv.org/html/2610.25466v1)
- **Independent citing paper on initial conditions.** Goswami (June 2026 preprint) tests field-amplitude classicality using the ratio of field variance to mean amplitude for different quantum states. Large occupation alone fails this criterion. This is a state-level test, so it supplies no independent measurement of the gravitational breaktime. [Goswami](https://arxiv.org/abs/2606.10055)

### Inferences

- A useful comparison across solvers reports the same initial state, Hamiltonian, observable and threshold. A deviation in \(\langle a_i\rangle\), depletion of a dominant orbital, a change in mean density and entanglement between modes answer four different physical questions. [Five-mode comparison](https://arxiv.org/pdf/2111.00050) · [Two-mode reduced state](https://arxiv.org/html/2610.25466v1)

### Gaps

- A search of the four Eberhardt papers' forward citations and independent self-gravity calculations through the cutoff found no independent reproduction of the 3D breaktime coefficient against full many-body evolution. The available evidence concerns highly occupied bosonic states or explicitly reduced models. Generalization to arbitrary dark-particle statistics, initial correlations or masses remains open. [2022 collapse citation index](https://inspirehep.net/literature?q=refersto%3Arecid%3A2095936) · [2024 citation index](https://inspirehep.net/literature?q=refersto%3Arecid%3A2708751)
