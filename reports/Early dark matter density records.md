# Can short dark-matter waves record a long density fluctuation?

In a pressureless, matter-dominated universe, a long density wave changes the relative growth and positions of shorter waves. The size of that imprint can bound the interference between amplitudes of the long wave if the density statistics describe the Born probabilities of a quantum state. The bound uses only density information. The phase of the wavefunction could suppress interference further.

## Initial state and regime

Take subhorizon, collisionless, single-stream cold dark matter in a periodic comoving volume \(V\). Set \(a=(1+z)^{-1}\). At \(z_i=150\) assume a pure Gaussian product over independent real Fourier modes, squeezed around the linear growing density–velocity relation. The mean density is homogeneous. Individual mode amplitudes have a nonzero variance. The pure-state preparation, its mode factorization, and the identification of semiclassical density probabilities with those of cold-fluid trajectories are assumptions. Structure already present at initialization is an input. No particle production mechanism is specified.

Use \(h=0.674,\ \Omega_m=0.315,\ A_s=2.10\times10^{-9},\ n_s=0.965\) at \(k_*=0.05\,\mathrm{Mpc}^{-1}\), with all gravitating matter treated as cold dark matter. Use the zero-baryon transfer fit and matter-era growth \(P(k,a)\propto a^2\). This retains the radiation-era turnover in the input spectrum and extrapolates the primordial power law to the recording band. The subsequent dynamics omit radiation, baryonic forces, and particle free streaming. The prerequisites for a particular relic species include a cold-fluid regime throughout the band and the assumed initial density and velocity statistics. [Planck cosmological parameters](https://arxiv.org/abs/1807.06209), [Eisenstein & Hu transfer function](https://arxiv.org/abs/astro-ph/9709112)

For one standing wave \(A\cos(\mathbf K\cdot\mathbf x)\), take two amplitudes \(A_\pm=\pm\Delta A/2\), separated by the rms of that real Fourier amplitude, \(\Delta A=\sqrt{2P(K,a)/V}\). Together they specify one off-diagonal matrix element of the long mode in the density-amplitude basis. Follow the long amplitude at linear order and calculate its effect on the joint probability of the short modes. This neglects short-mode backreaction on the long amplitude.

## Growth and overlap

Take the second-order density and velocity perturbations to vanish initially. With \(x=a_i/a,\ \mu=\hat{\mathbf p}\cdot\hat{\mathbf q}\), the finite-start matter-era density kernel is

\[
\begin{split}
\alpha_s&=1+\tfrac12\mu(p/q+q/p),\\
F_2&=5/7+\tfrac12\mu(p/q+q/p)+2\mu^2/7,\\
F_2^{(i)}&=(1-7x/5+2x^{7/2}/5)F_2+2(x-x^{7/2})\alpha_s/5 .
\end{split}
\]

The last line follows by adding the two homogeneous density solutions \(a\) and \(a^{-3/2}\) to the growing second-order solution and matching both initial conditions. It vanishes at initialization. The two-factors-of-\(a\) normalization uses linear input fields at the evaluation time. This matters when the scale factor has only grown by a factor of two. [Scoccimarro on initial-condition transients](https://arxiv.org/abs/astro-ph/9711187), [Barreira & Schmidt on the power response](https://arxiv.org/abs/1703.09212)

At fixed \(A\) retain terms linear in the short field and in the long amplitude. In units of the unperturbed short-mode standard deviations, the conditional covariance is \(I+A B\). For \(\mathbf p=\mathbf k-\mathbf K\), the nonzero response entries and their transposes are

\[
B_{\mathbf k,\mathbf p}=
F_2^{(i)}(\mathbf K,\mathbf p)\sqrt{P(p)/P(k)}
+F_2^{(i)}(-\mathbf K,\mathbf k)\sqrt{P(k)/P(p)} .
\]

Only edges with both ends inside the retained band contribute. Positive and negative wavevectors together count the real degrees of freedom of a real density field. A linear evolution that propagates each Fourier mode independently would leave \(B=0\).

Write \(p_\pm(d)\) for the probability density of the short-wave configuration \(d\) conditional on the long amplitude. Cauchy–Schwarz applied to the conditional state amplitudes gives

\[
\mathcal V\equiv\frac{|\rho_L(A_+,A_-)|}
{\sqrt{\rho_L(A_+,A_+)\rho_L(A_-,A_-)}}
\leq \int dd\,\sqrt{p_+(d)p_-(d)} \equiv e^{-D}.
\]

The inequality holds also when additional unobserved degrees of freedom are traced out. Its evaluation here assumes Gaussian conditional short-mode distributions. With \(d_A=\Delta A/2\), Gaussian integration gives

\[
D=-\tfrac14\ln\det(I-d_A^2 B^2)
=\frac{\Delta A^2}{16}\operatorname{Tr}(B^2)+O(d_A^4\operatorname{Tr}B^4).
\]

This conditional model neglects the short modes' own nonlinear coupling and higher-order responses to the long wave. The determinant sums the Gaussian likelihood exactly for the specified covariances. The numerical implementation checks it against a direct dense determinant on two small lattices. Agreement checks numerical normalization. It does not test the accuracy of the fluid or Gaussian approximations.

## Scale dependence in one volume

Take a cube of side \(4\pi\,\mathrm{Mpc}\). Use the same 870,718 real short density degrees of freedom with \(10\le k/(\mathrm{Mpc}^{-1})\le30\) for each long wavelength. Each row asks about an rms separation for its own long mode. Thresholds use the leading exponent. Values at \(z=100\) use the determinant.

| Long wavelength (comoving Mpc) | \(D\) at \(z=100\) | Visibility ceiling at \(z=100\) | Redshift at \(D=1\) |
|---:|---:|---:|---:|
| 12.57 | 5.673 | 0.0034 | 124.8 |
| 6.28 | 1.160 | 0.314 | 102.6 |
| 3.14 | 0.214 | 0.807 | 70.6 |

The weak ceiling in the last row permits both strong and weak coherence. In the squeezed limit the leading exponent scales approximately as \(P(K)\) times an integral over the response of the available short waves. The number of short degrees of freedom grows with volume, while the variance of one normalized Fourier amplitude falls as \(1/V\). The scale ordering therefore depends on the input spectrum, the amplitude separation, and the recording band. Extrapolation to the homogeneous mode or a particle's position requires a different calculation.

## Coasting control and sensitivity

In a cube of side \(2\pi\,\mathrm{Mpc}\), follow \(K=1\,\mathrm{Mpc}^{-1}\) with the same physical wavenumber band. To isolate ongoing gravitational acceleration, repeat the calculation with the same initial velocities, expansion history, and initial branch separation, setting the perturbing gravitational force to zero. Matter still drifts and compresses. With \(u=\sqrt{a_i/a}\) the linear density growth relative to initialization becomes \(g=3-2u\). Integrating the pressureless continuity and Euler equations gives the normalized coasting kernel

\[
F_{2,\mathrm{coast}}=
\frac{7(1-u)^2F_2+(1-u)(3u-1)\alpha_s}{g^2}.
\]

| Redshift | \(D\) with self-gravity | \(D\) with coasting |
|---:|---:|---:|
| 125 | 0.202 | 0.154 |
| 100 | 1.161 | 0.633 |
| 75 | 4.324 | 1.512 |
| 50 | 16.21 | 2.972 |

Both columns use the leading exponent. The initial motion already imprints information. Continuing self-gravity strengthens it. At \(z=100\) the unconditioned rms density contrast per logarithmic interval at \(k=30\,\mathrm{Mpc}^{-1}\) is 0.084. Even while each mode is weakly perturbed, many modes contribute information.

Keeping \(K=1\,\mathrm{Mpc}^{-1}\), moving the upper edge of the recording band from 20 to 30 to 50 \(\mathrm{Mpc}^{-1}\) gives threshold redshifts of 77, 103, and 125. These are choices of which modes to trace and use as records. A physical cutoff from free streaming or wave pressure would also modify the dynamics. Reinitializing an independent state at \(z_i=100,150,200\) with the middle band gives 77, 103, and 123. Initialization erases any earlier correlations by construction.

## Physical scope

This calculation identifies a channel by which collective density modes in a pure matter state can lose reduced interference during the dark ages. The global state can stay pure. A classical random field with the same density dynamics gives the same conditional density statistics. An astronomical measurement of the mode coupling alone would therefore leave the field's quantum origin undetermined. The result does not establish the epoch of first decoherence, the particle-position coherence length, or an ordering of dark and baryonic records in the actual universe. An earlier quantum calculation of short modes recording long fluctuations treats a different, initially massless field. [Nelson & Riedel](https://arxiv.org/abs/1711.05719)
