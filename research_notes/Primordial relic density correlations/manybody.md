# Can gravitational correlations of Planck-mass relics select a galactic scale?

## What do stationary many-body calculations establish?

### Takeaway

Gravity alone admits stationary states with correlated particle separations. The strongest direct few-body calculation found here measures their binding energy. Its exact two-particle limit also lets us test whether a bound state produces a preferred wavelength. [Rebane & Yusupov, Sov. Phys. JETP 75, 950 (1992)](https://www.jetp.ras.ru/cgi-bin/dn/e_075_06_0950.pdf)

### Cited Findings

- Rebane and Yusupov use the Newtonian Hamiltonian for identical bosons with pair potential \( -Gm^2/r_{ij}\). Their variational wavefunction depends explicitly on interparticle distances, so it retains information lost in a product of single-particle orbitals. For three and four particles they report correlation energies of about 35% and 30% of the binding energy relative to their self-consistent-field reference. These percentages describe energy. They give neither the amplitude nor the wavelength of a density fluctuation. The two-particle internal ground state is exact, while the three- and four-particle results are variational. [Hamiltonian and trial state, Eqs. 1–4, and results](https://www.jetp.ras.ru/cgi-bin/dn/e_075_06_0950.pdf)

### Inferences

- **An exact structure-factor check.** From their two-particle solution, the relative probability density is \(p(r)=e^{-2r/b}/(\pi b^3)\), with \(b=2\hbar^2/(Gm^3)\). Put the center of mass in a uniform momentum eigenstate in a large volume. For nonzero wavevector, \(\hat n_{\mathbf k}=\sum_j e^{-i\mathbf k\cdot\mathbf r_j}\) has zero mean. Thus \(S_2(k)=\langle|\hat n_{\mathbf k}|^2\rangle/2=1+\int d^3r\,p(r)\cos(\mathbf k\cdot\mathbf r)=1+[1+(kb/2)^2]^{-2}\). This decreases monotonically from 2 toward the self-particle term 1. The pair size gives a turnover without a finite-\(k\) peak. This transform is derived here. The paper supplies the wavefunction. [Exact two-body solution following Eq. 2](https://www.jetp.ras.ru/cgi-bin/dn/e_075_06_0950.pdf)
- For the unreduced \(m_{\rm Pl}=\sqrt{\hbar c/G}\), the formal ground-state length is \(b=2\ell_{\rm Pl}\) and the dimensionless coupling \(Gm^2/(\hbar c)=1\). Relativistic and short-distance gravitational physics then limit this extrapolation. Large excited or diffuse states would require a physical explanation for their occupation and size. A bound object's internal pair distribution alone also leaves the spatial distribution of different objects undetermined. [Starting Hamiltonian and length scale](https://www.jetp.ras.ru/cgi-bin/dn/e_075_06_0950.pdf)

### Gaps

- I found no stationary many-relic calculation that derives a galactic feature in the connected density spectrum for stable, directly formed Planck-mass particles interacting only through gravity. This is a scoped literature finding. The few-body result leaves open which collective states a specified formation process can populate.

## Does quantum Jeans growth select a bound state or a density peak?

### Takeaway

The quantum Jeans scale marks a change in the evolution of perturbations about a specified homogeneous state. Computing it requires a background density. It supplies neither a bound-state radius nor the initial fluctuation power. [Chakrabarty et al., Phys. Rev. D 97, 043531 (2018), Sec. IV](https://doi.org/10.1103/PhysRevD.97.043531)

### Cited Findings

- Chakrabarty et al. first linearize the Schrödinger–Poisson mean field for a cold, homogeneous condensate in a matter-dominated expanding universe. For physical wavenumber \(q=k/a\), the perturbation equation contains \(\hbar^2q^4/(4m^2)-4\pi G\rho\). Far below the threshold \(q_J=(16\pi G\rho m^2/\hbar^2)^{1/4}\), all growing modes share the same leading growth law \(\delta_k\propto a\). They then quantize fluctuations about the condensate and calculate production of opposite-momentum pairs, time-dependent mode occupations, and depletion. These are dynamical beyond-mean-field results for an initially degenerate state. A mode occupation \(\langle b_k^\dagger b_k\rangle\) alone does not specify a density covariance. [Eqs. 4.15–4.19 and 4.62–4.69](https://inspirehep.net/files/56e4e6acd0f822d9810b03bd44fe12fd)

### Inferences

- As a units check, insert \(m=m_{\rm Pl}\) and the paper's illustrative \(\rho=10^{-29}\,\mathrm{g\,cm^{-3}}\). The physical \(q_J^{-1}\) is about 29 micrometres, or \(2\pi/q_J\simeq0.18\) mm. The corresponding mean relic spacing \((m/\rho)^{1/3}\) is about 1,300 km. At that density the formal Jeans wavelength encloses far less than one relic on average. Treating it as a measured cutoff for a dilute particle population would require independent justification. [Density normalization and wavelength convention, Eq. 4.18](https://inspirehep.net/files/56e4e6acd0f822d9810b03bd44fe12fd)

### Gaps

- A Planck-mass application needs the initial occupation numbers or phase-space density and evidence for the assumed condensate. An approximately stationary description in an expanding background also needs an interval on which internal equilibration is fast compared with expansion. Single-relic stability supplies neither condition.

## Has a superheavy-relic density spectrum been calculated, and what does the horizon fix?

### Takeaway

There is a published superheavy-relic density spectrum. It illustrates how specifying a production state yields a calculable answer. Causal contact separately constrains what a local formation process can generate from initially independent regions. [Chung et al., Sec. IV](https://arxiv.org/abs/astro-ph/0411468) · [Durrer & Kunz, Sec. II](https://doi.org/10.1103/PhysRevD.57.R3199)

### Cited Findings

- Chung, Kolb, Riotto and Senatore explicitly subtract the mean from the normal-ordered energy-density correlator of a gravitationally produced superheavy scalar. Eq. 94 Fourier transforms it into dimensionless density-contrast power, including kinetic, gradient and mass terms. This goes beyond computing the abundance or momentum distribution. Its inputs are scalar modes on an inflationary background and the transition out of inflation. It computes production-induced isocurvature without solving for a self-bound many-relic eigenstate. Inflation is specific to this example. [Eqs. 87–94 and 99–102](https://lss.fnal.gov/archive/2004/pub/fermilab-pub-04-328-a.pdf)
- Durrer and Kunz formulate a causal-seed model whose stress correlator vanishes beyond the sum of the two comoving light-travel distances. At equal times, for initially independent regions at \(t_i\), that common-cause bound is \(r\le 2\int_{t_i}^{t}c\,dt'/a(t')\). Compact support implies an analytic Fourier transform. Many spectrum shapes satisfy the same bound. Their assumption concerns locally generated seed correlations and allows one to distinguish these from correlations inherited in the initial state. [Eqs. 2–4](https://arxiv.org/abs/astro-ph/9711133)

### Inferences

- For a homogeneous population of equal-mass nonrelativistic point relics, define \(S(k)=\langle\delta n_{\mathbf k}\delta n_{-\mathbf k}\rangle/N\) in a comoving box. At \(k\ne0\), the dimensional density-contrast power is \(P_\delta=S/\bar n_{\rm com}\), while dimensionless power is \(k^3P_\delta/(2\pi^2)\). Independent Poisson positions give \(S=1\). Any claim of scale selection should say which spectrum has the feature and whether the self-particle term is included. A peak in an individual halo's Fourier profile would answer a different question. [Compare the cosmological normalization in Chung et al., Eq. 94](https://lss.fnal.gov/archive/2004/pub/fermilab-pub-04-328-a.pdf)
- The particle horizon depends on the available causal history. The instantaneous comoving Hubble radius \(c/(aH)\) is a different quantity. To identify a present galactic comoving scale, one needs the formation epoch, the expansion history and a mechanism that gives power near that scale within the allowed region. Neither a horizon boundary nor the choice of a finite simulation volume selects such a peak. [Durrer & Kunz, Eq. 3](https://arxiv.org/abs/astro-ph/9711133)

### Gaps

- The missing prediction is \(S(k,t)\) for a specified directly formed relic state, followed through expansion and gravitational growth. A decisive calculation would specify statistics and initial correlations, separate inherited power and discreteness from correlations generated by mutual gravity, and test whether a feature with sufficient amplitude survives at galactic comoving \(k\) when the box size and short-distance treatment change. This question can be posed without either inflationary production or black-hole evaporation.
