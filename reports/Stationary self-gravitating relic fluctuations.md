# Can equilibrium fluctuations of Planck-mass relics perturb orbits?

## State and approximations

Put a fixed number of nonrelativistic relics of mass \(m=2.176434\times10^{-8}\) kg in a periodic cube. Take the kinetic energy plus Newtonian pair gravity with its spatially constant Fourier component omitted. Multiply the potential kernel by \(W_\epsilon(k)=\exp(-k^2\epsilon^2/2)\), with \(\epsilon=0.1\) pc for a 40 pc box. This deliberate coarse-graining removes unresolved binary binding and makes the finite-volume equilibrium problem well behaved. It preserves translation invariance. There is no inserted density profile or population of clumps. No baryons, expansion, external driving or decoherence postulate enters the source dynamics.

Use the canonical density operator \(\exp[-H/(ms^2)]/Z\), with one-dimensional velocity dispersion \(s=200\) km/s. This mixed state is exactly stationary for the specified interacting Hamiltonian. Its formation through actual halo thermalization is not assumed. Its mass and force correlations are evaluated approximately on the stable uniform branch, by linear collisionless Maxwellian response. For the two 40 pc boxes the largest mode-response parameters are \(5.5\times10^{-7}\) and \(5.5\times10^{-5}\). Even concentrating the entire box mass within the softening radius gives \(GM_{\rm box}/(\epsilon s^2)<0.07\) for both cases. Quantum recoil, exchange and wave granularity are negligible for an ordinary dilute Planck-mass gas at these scales. This calculation does not simulate pure-state branching.

## Static power and persistence

Define \(k_J=\sqrt{4\pi G\rho}/s\) and \(\eta_k=W_\epsilon(k)k_J^2/k^2\). Linear response to the intrinsic finite-number fluctuations divides the uncorrelated density spectrum by \(|\varepsilon(k,\omega)|^2\). With \(x=\omega/(\sqrt{2}ks)\) and Dawson's integral \(F(x)\),

\[
\varepsilon=1-\eta_k[1-2xF(x)+i\sqrt{\pi}x e^{-x^2}].
\]

The stable branch requires \(\eta_k<1\) throughout. The normalized equal-time structure factor and the integral correlation time of each mode are

\[
S(k)=\frac{1}{1-\eta_k},\qquad
\tau_k=\frac{\int_0^\infty C_k(t)\,dt}{C_k(0)}
      =\frac{\sqrt{\pi/2}}{ks(1-\eta_k)}.
\]

The first result also follows from the ideal-gas density free-energy curvature plus the quadratic gravitational energy. The second follows from the zero-frequency power divided by twice the equal-time variance. The code checks the equal-time result by independently integrating the full frequency spectrum at four couplings. This approach to stationary gravitational fluctuations and orbital relaxation is developed in [stellar dynamics in a periodic cube](https://academic.oup.com/mnras/article/507/4/4840/6358532) and [Fouvry & Bar-Or on relaxation in self-gravitating systems](https://academic.oup.com/mnras/article/481/4/4566/5104396).

For comparison with the preceding local calculation let \(X_R=\int d^3x\,e^{-r^2/(2R^2)}(\rho(\mathbf x)-\bar\rho)\), using periodic images. With \(V=L^3\),

\[
\mathrm{Var}\,X_R=\frac{m\bar\rho(2\pi)^3R^6}{V}
\sum_{\mathbf k\ne0}e^{-k^2R^2}S(k).
\]

Its correlation time is the average of \(\tau_k\) under these same variance weights. It is a timescale for the excess at a fixed location. It is not the lifetime of a gravitationally bound object. The mass reported here is the rms **windowed** excess. The earlier \(1.4\times10^{11}\) kg figure integrated the entire conditional Gaussian profile for a one-rms window excitation. These are different mass conventions.

## Impulses accumulated on an orbit

Forces are smoothed with a normalized Gaussian of width \(R\). With the signed lattice sum counting both signs, each term in the vector acceleration variance is

\[
A_k=(4\pi G W_\epsilon/k)^2 (m\bar\rho/V)e^{-k^2R^2} S(k).
\]

The Maxwellian dressed temporal power has its maximum at zero frequency since \(xF(x)\ge0\). For a prescribed unperturbed orbit the temporal transform of its phase \(e^{i\mathbf k\cdot\mathbf x(t)}\) on \(0<t<T\) has integrated squared modulus \(2\pi T\). Bounding the spectrum by its maximum, or bounding the autocorrelation by its equal-time value, gives

\[
\left\langle|\Delta\mathbf v|^2\right\rangle
\le \sum_{\mathbf k\ne0} A_k\,\min(T^2,2T\tau_k).
\]

This is a bound within the kinetic and weak-probe approximations. It includes repeated fluctuations during the chosen 10 Gyr and does not assume that every kick has the same sign. It concerns perturbations from the selected spatial scales, not the mean gravitational orbit or all possible sub-parsec encounters. Direct comparison with SIDM-like collisional behavior would require substantial redistribution relative to the local orbital speed. The predicted kicks are small even relative to 1 m/s.

## Results

| Mean density (\(M_\odot/\mathrm{pc}^3\)) | 1 pc rms windowed excess (kg) | rms gain from self-gravity | Integral time (yr) | 10 Gyr rms impulse bound (m/s) |
|---:|---:|---:|---:|---:|
| 0.01 | \(4.91\times10^{10}\) | \(1+1.18\times10^{-8}\) | 6,842 | \(1.97\times10^{-18}\) |
| 1 | \(4.91\times10^{11}\) | \(1+1.18\times10^{-6}\) | 6,842 | \(1.97\times10^{-17}\) |

The result also constrains typical energy eigenstates of the box under their thermal weights. The impulse second-moment operator is positive. Its thermal expectation averages the nonnegative eigenstate expectations. Within the accuracy of the thermal estimate, the total Gibbs weight of eigenstates with rms impulse exceeding 1 m/s in the denser case is at most \(3.9\times10^{-34}\). This argument gives a typicality bound for this observable, not a calculation for a specified unusual pure state or for a formation-selected ensemble.

At a wavelength of 10 kpc and the lower density, the single-mode rms half-wave excess is 9.53e15 kg, its integral time is 10.1 million years, and its 10 Gyr rms impulse bound is 5.95e-19 m/s. The homogeneous Jeans stability threshold at this wavelength and velocity dispersion is 0.292 solar masses per cubic parsec.

A separate stress test moves the fundamental wavelength to \(0.99\lambda_J\) at the lower density, with negligible softening on that wavelength. For one real cosine mode the rms density amplitude is \(\sqrt{2m\rho S(k)/V}\), the mass excess integrated over the positive half-wave is that amplitude times \(V/\pi\), and the force amplitude is \(4\pi G/k\) times the density amplitude. The wavelength is 53.5 kpc, \(S=50.3\), the rms half-wave excess is \(8.22\times10^{17}\) kg, and the integral time is 2.62 Gyr. The 10 Gyr rms impulse from this mode is bounded by \(2.89\times10^{-17}\) m/s. This is a formal test of the stable homogeneous kinetic solution. It does not establish that a nearly Jeans-unstable uniform gas is a global thermal equilibrium, or that a real halo is uniform over 53.5 kpc.

The model says little about nonlinear collapse, unusually correlated excited eigenstates, bound substructure at the cutoff, or primordial correlations inherited from production. A static or time-dependent mass spectrum for such a state would have to be calculated separately.
