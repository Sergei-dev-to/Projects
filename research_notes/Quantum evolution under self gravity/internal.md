# Internal decoherence under self-gravity

Literature checked through **20 November 2026**. The closest explicit radius reduction is a self-gravitating shell with an internal clock. Two other primary papers trace out particles or dark-field modes and calculate the resulting off-diagonal suppression. I found no corresponding calculation for the radius of a freely evolving Newtonian dark halo after tracing out its own shape degrees of freedom. [Gooding & Unruh](https://arxiv.org/pdf/1503.05488) · [Miki et al.](https://arxiv.org/pdf/2010.05159) · [Fragkos & Pikovski](https://doi.org/10.3390/universe12110346)

## Has anyone reduced a gravitating system to its radius?

### Takeaway

**Yes, for a thin shell.** Gooding & Unruh (2015) retain its areal radius and radial momentum, trace out one internal oscillator, and derive an evolution equation for the reduced shell state. The internal oscillator is an explicit model input. [Secs. IV–V, Eqs. 43–50](https://arxiv.org/pdf/1503.05488)

### Cited Findings

- The oscillator ticks in the shell’s proper time. Starting from a factorized state, the authors derive a weak-coupling memory term proportional to the oscillator’s energy variance. It vanishes for a clock energy eigenstate at this order. The selected observable generally involves radius **and** radial momentum. It becomes position-like for negligible shell momentum. Self-gravity contributes even for a pressureless shell. Kinematic proper-time differences can also contribute in flat spacetime. [Gooding & Unruh, Eq. 50 and discussion](https://arxiv.org/pdf/1503.05488)
- Two nearby results concern different reductions. Alberghi et al. (1999) quantize shell matter and gravity, then take the semiclassical gravitational limit and compute matter evolution and leading backreaction along the collapse. Kay (1998) estimates coherence between displaced mass configurations by tracing over the accompanying gravitational field. Neither calculation traces the microscopic shape coordinates of a Newtonian aggregate to obtain its radius kernel. [Alberghi et al.](https://arxiv.org/abs/gr-qc/9808026) · [Kay](https://arxiv.org/pdf/hep-th/9810077)

### Inferences

- The shell result establishes a mechanism for internal records of radial motion. Its Eq. 50 is a reduced master equation. Turning it into a halo timescale would require specifying which dark degrees of freedom record radius and how their conditional states evolve.

### Gaps

- Searches for *hyperradius*, *shape degrees of freedom*, *collective radius*, *microshells* and *reduced density matrix* did not identify a freely evolving, pairwise-gravitating N-body calculation reporting the off-diagonal kernel ρ(R,R′;t) after an internal shape trace. This is a scoped literature finding, not a priority claim.

## What do dark-only particle and field calculations actually show?

### Takeaway

Unitary gravity can generate entanglement and leave a chosen subsystem mixed. The clearest computations identify exactly which alternatives lose coherence and, in a two-mode example, when coherence returns. [Miki et al., Eq. 5](https://arxiv.org/pdf/2010.05159) · [Fragkos & Pikovski, Sec. 3](https://doi.org/10.3390/universe12110346)

### Cited Findings

- **N particles, two retained.** Miki, Matsumura & Yamamoto (2021) initialize a line of masses, each in two localized paths. Pairwise Newtonian energies generate branch-dependent phases. Tracing out particles 3 through N gives an explicit two-particle path density matrix whose off-diagonals contain products of cosines of the couplings to the discarded masses. They calculate pair entanglement and a characteristic dephasing time. The paths and separations are prescribed in the phase model. [Eqs. 1–5 and 26, Appendix B](https://arxiv.org/pdf/2010.05159)
- **Two dark modes, one retained.** Fragkos & Pikovski (10 November 2026) start with two coherent axion modes and retain the gravitational interaction proportional to the product of their occupation numbers, alongside the single-mode terms. After tracing out mode b, coherence between occupations n and p of mode a is multiplied in magnitude by exp{Nᵦ[cos(Λ(n−p)t)−1]}. They compute linear entropy and quadrature squeezing. The joint state remains pure, and complete coherence revivals occur at multiples of 2π/|Λ|. This is exact for the truncated Hamiltonian in Sec. 3. [Eqs. 19–24, 27 and 32](https://doi.org/10.3390/universe12110346)

### Inferences

- These calculations offer two benchmarks for an internal trace: branch-dependent phases suppress particular off-diagonals, and a finite internal system can restore them. Neither a single entanglement entropy nor the mere number of constituents specifies how long two halo radii remain distinguishable.

### Gaps

- The retained variables are pair paths and mode occupation. Neither paper identifies a pointer basis for the radius of a self-bound aggregate or establishes persistence of microscopic position coherence within a radial branch.

## What would distinguish classical radial branches from squeezing or spreading?

### Takeaway

A squeezed pure state, a broad distribution of radii, and a reduced state with negligible interference between distinct radii make different predictions. Only the last directly addresses decoherence between radial alternatives. [Kopp et al.](https://arxiv.org/pdf/2105.13451) · [Gooding & Unruh](https://arxiv.org/pdf/1503.05488)

### Cited Findings

- Kopp, Fragkos & Pikovski (2022) derive quadrature squeezing from gravitational self-interaction of an initially coherent, highly occupied axion mode. Eberhardt et al. (2024) use the truncated Wigner approximation for gravitational condensation, a stable object and a merger. In the isolated evolution, field corrections grow exponentially during nonlinear growth and quadratically in stable configurations. These calculations quantify quadrature widths and departure from single-field evolution. Individual Wigner realizations do not by themselves establish mutually decohered halo histories. [Kopp et al.](https://arxiv.org/pdf/2105.13451) · [Eberhardt et al., Secs. III and V.A–B](https://arxiv.org/html/2310.07119)

### Inferences

- For a Newtonian system, remove the free center of mass and choose an internal size, for example the mass-weighted rms radius. Absorb the radial Jacobian into the wavefunction and write Ψ(R,Ω;t) = A(R,t)χᵣ(Ω,t), with the remaining coordinates Ω normalized conditionally at each R. The normalized radial visibility is then |ρ(R,R′)|/√[ρ(R,R)ρ(R′,R′)] = |⟨χᵣ′|χᵣ⟩| wherever both radii have support. This partial-trace identity gives an operational comparison to the published internal-overlap calculations. A state initially separable in radius and shape has unit visibility even if its radius distribution already has two peaks. [Analogous explicit overlap in Fragkos & Pikovski, Eq. 24](https://doi.org/10.3390/universe12110346)

### Gaps

- The outstanding evidence would be substantial probability in separated radius ranges, dynamically suppressed visibility between them over a stated interval, and conditional trajectories that follow distinct approximately classical motions. A claim of persistent branching also needs a time comparison with rephasing. The two-mode calculation shows why suppression at one instant is insufficient. [Fragkos & Pikovski, Sec. 3.2](https://doi.org/10.3390/universe12110346)
