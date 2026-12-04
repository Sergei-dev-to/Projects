# Quantum states of a few mutually gravitating particles

Literature checked through 20 November 2026. The few-body results below concern isolated point particles in three spatial dimensions with pair potential $-Gm_i m_j/r_{ij}$. Stationarity refers to the internal state after removing the free center of mass. [Rebane, Eqs. (10)–(13)](https://jetp.ras.ru/cgi-bin/dn/e_072_06_0924.pdf#page=2)

## Which gravitational bound-state data can be reused?

### Takeaway

The two-body problem supplies an exact wavefunction. For three equal bosons, an explicit correlated trial wavefunction and independent numerical ground-state observables are available. They support different checks on a calculation. [Rebane (1991)](https://jetp.ras.ru/cgi-bin/dn/e_072_06_0924.pdf) · [Semay (2015), Sec. III.B](https://arxiv.org/pdf/1501.01383#page=6)

### Cited Findings

- **Two particles.** In the relative coordinate, write $g=Gm_1m_2$, $\mu=m_1m_2/(m_1+m_2)$ and $a_g=\hbar^2/(\mu g)$. The exact normalized ground state is $\psi_{1s}(r)=e^{-r/a_g}/\sqrt{\pi a_g^3}$, with $E_n=-\mu g^2/(2\hbar^2 n^2)$. This follows directly from the Coulomb Hamiltonian. It supplies a radial benchmark before introducing triangle shape. [Semay, Eq. (16) and two-body limit](https://arxiv.org/pdf/1501.01383#page=7)
- **Three identical bosons.** Rebane gives a translationally invariant trial amplitude proportional to $\exp[-b(r_{12}+r_{23}+r_{31})]$. It is an exact eigenfunction of the paper’s *auxiliary* Hamiltonian. For the physical Newtonian trimer it gives a variational upper bound. In units of $G^2m^5/\hbar^2$, the lower bound is $-1.125$ and the upper bound rounds to $-1.07143$. Equation (13) supplies the state used for the upper bound. [Rebane, Eqs. (13)–(16), (39a) and (43)](https://jetp.ras.ru/cgi-bin/dn/e_072_06_0924.pdf)
- **Two to eight bosons.** Horne, Salas and Varga used explicitly correlated Gaussians in a stochastic variational calculation. Semay reproduces their gravitational benchmarks for binding energy, mean pair separation and the pair density at zero separation under the convention of Eq. (9). His improved energy approximation gives much less improvement in the two structural observables. [Horne et al. (2014), publisher abstract](https://link.springer.com/article/10.1007/s00601-014-0912-5) · [Semay, Eqs. (8)–(9) and Figs. 3–4](https://arxiv.org/pdf/1501.01383#page=7)

### Inferences

- For equal masses the natural Newtonian length is $\hbar^2/(Gm^3)$. At the unreduced Planck mass it equals the Planck length and the gravitational coupling $Gm^2/(\hbar c)$ equals one. Compact low-lying states then lack a small parameter for the nonrelativistic approximation. This limitation applies to extrapolating these benchmarks to relics and leaves weakly bound, widely separated preparations a distinct question. [Scaling from Rebane’s Hamiltonian](https://jetp.ras.ru/cgi-bin/dn/e_072_06_0924.pdf#page=2)

### Gaps

- I could verify the numerical observables through Semay and the original authors’ abstract. I did not locate downloadable optimized Gaussian widths and coefficients, an exact Newtonian trimer eigenfunction, or a published off-diagonal size–shape kernel for that trimer. [Horne et al.](https://link.springer.com/article/10.1007/s00601-014-0912-5) · [Semay, Sec. III.B](https://arxiv.org/pdf/1501.01383#page=6)

## What does tracing out size or shape tell us about stationarity?

### Takeaway

A bound energy eigenstate can have a mixed, time-independent shape state. A coherent superposition can evolve in shape if the trace over size preserves coherence between distinct energies. [Hyperspherical state expansion, Wang, Ch. 2](https://jila-pfc.colorado.edu/sites/default/files/2019-04/phdthesis_jiawang.pdf)

### Cited Findings

- For three particles, two mass-scaled Jacobi vectors define $R^2=x^2+y^2$. Wang uses $u=R^{5/2}\Psi$, so normalization uses $dR\,d\Omega$. The five hyperangles include three overall rotations and two triangle-shape coordinates. For total orbital angular momentum $L=0$, overall orientation factors out with the induced measure. The adiabatic channel functions $\Phi_\nu(\Omega;R)$ are orthonormal at each fixed $R$. [Wang, Eqs. (2.11)–(2.16)](https://jila-pfc.colorado.edu/sites/default/files/2019-04/phdthesis_jiawang.pdf)

### Inferences

- **Two complementary traces.** With the above measure, $\rho_R(R,R')=\int d\Omega\,u(R,\Omega)u^*(R',\Omega)$ and $\rho_\Omega(\Omega,\Omega')=\int dR\,u(R,\Omega)u^*(R,\Omega')$. Their diagonals are probability densities in their respective measures. In an $R$-dependent channel basis, the first trace requires overlaps $\langle\Phi_\mu(R')|\Phi_\nu(R)\rangle$ at different radii. A radial histogram or a mean pair distance cannot recover them. [Derived from Wang, Eqs. (2.14)–(2.16)](https://jila-pfc.colorado.edu/sites/default/files/2019-04/phdthesis_jiawang.pdf)
- **An analytic check on an approximate state.** Set $s(\Omega)=(r_{12}+r_{23}+r_{31})/R$. Rebane’s trial state gives $\rho_\Omega(\Omega,\Omega')\propto[s(\Omega)+s(\Omega')]^{-6}$, normalized with the angular measure above. The exponent follows by integrating $R^5e^{-bR(s+s')}$ over positive $R$. This kernel is exact for that trial amplitude. Rebane reports the amplitude and energy bound. The partial trace here is a deduction. [Rebane, Eq. (13)](https://jetp.ras.ru/cgi-bin/dn/e_072_06_0924.pdf#page=2) · [Wang, Eq. (2.11)](https://jila-pfc.colorado.edu/sites/default/files/2019-04/phdthesis_jiawang.pdf)
- **Time dependence.** For a time-independent Hamiltonian, a density operator commuting with $H$ is stationary, including mixtures diagonal in energy and coherences within a degenerate eigenspace. For a pure superposition, each shape cross term carries $c_m c_n^*e^{-i(E_m-E_n)t/\hbar}\operatorname{Tr}_R|m\rangle\langle n|$. A nonzero gap produces an observable beat only if the corresponding terms survive the trace and the chosen measurement. Mixedness alone gives no arrow of time. [Derived from the stationary-state expansion](https://jila-pfc.colorado.edu/sites/default/files/2019-04/phdthesis_jiawang.pdf) · [Explicit fixed-potential interference example, Li et al.](https://link.aps.org/accepted/10.1103/PhysRevD.103.023508)

### Gaps

- The trial kernel is a benchmark at preparation. Its subsequent evolution under the physical pair Hamiltonian requires a propagation or spectral decomposition. Assigning the variational mean energy as a global phase would impose stationarity by hand. [Rebane, Eqs. (13)–(16)](https://jetp.ras.ru/cgi-bin/dn/e_072_06_0924.pdf#page=2)

## What can a Schrödinger–Poisson halo calculation establish?

### Takeaway

A halo simulation can track a stationary soliton and time-dependent density interference in a highly occupied field. Its state variable is one complex amplitude on ordinary space. [Li, Hui & Yavetz (2021), Eqs. (1)–(3)](https://link.aps.org/accepted/10.1103/PhysRevD.103.023508)

### Cited Findings

- Li, Hui and Yavetz evolve the self-consistent field with $\rho=m|\psi|^2$. They then project a simulated halo onto eigenmodes of a fixed potential. Interference reproduces the main features of central-density oscillations and core wandering. Linear superposition applies in that fixed-potential reconstruction. In the full evolution, the potential responds to the instantaneous density. [Primary paper, Secs. I–III](https://link.aps.org/accepted/10.1103/PhysRevD.103.023508)
- Guzmán, Castellanos and Mastache (September 2026) solve for stationary condensate profiles. In the gravity-only limit they recover the ground-state mass–radius scaling $R\propto\hbar^2/(G M m^2)$, where $M=Nm$ is the halo mass. Even on that stationary branch the radius depends on the mass assigned to the configuration. [Primary paper, zero-scattering-length limit](https://link.springer.com/article/10.1140/epjc/s10052-026-16373-w)

### Inferences

- A time-averaged halo profile can conceal oscillations in an individual realization. Extracting a quantum trimer shape state would require specifying the underlying joint particle state. The measured halo field and the stationary mean profile alone do not determine its partial trace. [Li et al.](https://link.aps.org/accepted/10.1103/PhysRevD.103.023508) · [Rebane’s finite-particle Hamiltonian](https://jetp.ras.ru/cgi-bin/dn/e_072_06_0924.pdf#page=2)

### Gaps

- I found no mapping in these papers from a stationary few-body shape kernel to a preferred galactic length. Shape is dimensionless. Such a prediction would also need the physical size distribution and a mechanism relating the prepared few-body state to the halo population. [Wang, Ch. 2](https://jila-pfc.colorado.edu/sites/default/files/2019-04/phdthesis_jiawang.pdf) · [Li et al.](https://link.aps.org/accepted/10.1103/PhysRevD.103.023508)
