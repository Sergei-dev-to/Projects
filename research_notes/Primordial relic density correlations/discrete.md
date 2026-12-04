# Primordial relic number correlations

## Does the formation horizon force enhanced clustering?

### Takeaway

No. In radiation-era primordial black hole (PBH) collapse, the Hubble radius sets the approximate size of a formation patch. Counting distinct collapse sites can **suppress** close pairs. A horizon size alone predicts neither a positive correlation nor a preferred galactic wavelength. [Desjacques & Riotto, Eqs. 2–3, 8](https://arxiv.org/pdf/1806.10414) · [Auclair & Blachier, §§ III–VI](https://arxiv.org/html/2402.00600v2)

### Cited Findings

- Desjacques & Riotto (2019) write the PBH number-contrast covariance as a self-pair contact term plus the correlation of distinct centres. Their Eq. 8 shows that the volume integral of the latter determines whether long-wavelength power exceeds or falls below the Poisson level. Chisholm's earlier biased-peak calculation found enhancement for a spiky input spectrum. Desjacques & Riotto identify a consequential choice in that calculation: starting the integral at the horizon radius omits the negative contribution from excluded pairs. For the narrow feature and rare PBHs they study, they estimate little initial clustering of practical importance. [Desjacques & Riotto, §§ II–IV](https://arxiv.org/pdf/1806.10414) · [Chisholm, 2006](https://doi.org/10.1103/PhysRevD.73.083504)
- Auclair & Blachier (2024) compute the joint first-crossing probability for two sites in a Gaussian density field, counting a collapsing region nested inside a larger one only once. With a constant threshold they obtain a mass-integrated two-point function and a mass-resolved pair statistic. The former tends to −1 at small separation, so the distinct-pair probability tends to zero. Their exclusion geometry is approximate, and converting their smoothing variance to a physical separation requires an input spectrum. [Auclair & Blachier, §§ III–VI, especially the limitations in § VI](https://arxiv.org/html/2402.00600v2)

### Inferences

- A local process can inherit longer-wavelength correlations already present in its environment. Conversely, directly producing particles within a Hubble patch need not preclude multiple particles there. Transferring the PBH exclusion radius to relics requires a formation rule that suppresses a second production site. [Desjacques & Riotto, § II](https://arxiv.org/pdf/1806.10414)

### Gaps

- For direct relic production, the joint probability of formation at two separated sites is an input still to be derived. Even identifying a physical formation length with a present comoving length requires the formation epoch and expansion history.

## What do shot noise and mass compensation measure?

### Takeaway

For a statistically homogeneous population of equal-mass point objects at one epoch, the power of the fractional number contrast is \(P_{\delta_n}(k)=S(k)/\bar n\). Here \(\bar n\) is the comoving mean number density and \(S\) is the dimensionless structure factor. Compensation concerns the **combined energy density** of the objects and whatever supplied their mass. [Desjacques & Riotto, Eqs. 1–2, 8](https://arxiv.org/pdf/1806.10414) · [Afshordi, McDonald & Spergel, § 2](https://arxiv.org/pdf/astro-ph/0302035)

### Cited Findings

- Fourier transforming the point-count covariance gives \(S(k)=1+\bar n\int d^3r\,e^{-i\mathbf k\cdot\mathbf r}[g(r)-1]\), where \(g\) is the distinct-pair distribution. The 1 counts each object paired with itself. Independent Poisson positions give \(g=1\) and white \(P=1/\bar n\). Pair exclusion contributes negatively to the integral at \(k\to0\), while an excess of pairs contributes positively. [Desjacques & Riotto, Eqs. 2, 8](https://arxiv.org/pdf/1806.10414)
- Afshordi, McDonald & Spergel (2003) assume Poisson counts on scales larger than a formation patch. They identify the relative perturbation \(\delta_{\rm PBH}-3\delta_r/4\) and evolve it with an isocurvature transfer function, obtaining a small-scale plateau in the linear matter power. Locally converting radiation into compact mass compensates the initial energy excess on scales enclosing the conversion region. Number fluctuations survive and can source matter fluctuations later as matter and radiation redshift differently. [Afshordi et al., Eqs. 2–8](https://arxiv.org/pdf/astro-ph/0302035)

### Inferences

- For example, a centred, spherically symmetric compensating deficit with normalized Fourier profile \(W(0)=1\) gives a combined mass perturbation per event \(m[1-W(k)]\). With finite second moment the amplitude starts at order \(k^2\), giving order \(k^4\) initial total-density power for independent events. The relic count can simultaneously have white power. This is an illustrative local-conversion model. [Physical basis in Afshordi et al., § 2](https://arxiv.org/pdf/astro-ph/0302035)
- A region containing \(10^{12}M_\odot\) in relics of one unreduced Planck mass has mean count \(\bar N\simeq9.1\times10^{49}\). Its initial Poisson fractional rms is \(1/\sqrt{\bar N}\simeq1.0\times10^{-25}\). White noise has no preferred wavelength. A galactic feature would require scale dependence in the pair statistics or subsequent dynamics. [Poisson normalization in Afshordi et al., Eq. 2](https://arxiv.org/pdf/astro-ph/0302035)

### Gaps

- Applying compensation to a directly produced relic field requires specifying the source of the relic energy and its cross-correlation with relic counts. A mean relic abundance alone leaves both undetermined.

## Has a stationary galactic-scale correlation been calculated for direct Planck-mass relics?

### Takeaway

I found no primary calculation deriving a stationary galactic-scale feature in the **number-density correlations of directly formed, stable, gravity-only relics of one Planck mass**. The closest studies calculate different observables. This is a bounded literature finding, not an impossibility result. [Garny, Sandora & Sloth, Eq. 10 and Fig. 1](https://cds.cern.ch/record/2093194/files/arXiv%3A1511.03278.pdf) · [Chung et al., 2005](https://doi.org/10.1103/PhysRevD.72.023511)

### Cited Findings

- Garny, Sandora & Sloth (2016) directly produce stable massive particles by gravitational scattering in a reheating model. They integrate a homogeneous Boltzmann equation for the comoving abundance and find which masses and reheating histories yield the observed density. Even the allowed mass range is conditional on that history. Their calculation supplies no pair-separation distribution or stationary structure factor. [Production equation and abundance contours](https://cds.cern.ch/record/2093194/files/arXiv%3A1511.03278.pdf)
- A nearby explicit two-point calculation is Chung et al.'s isocurvature power for gravitationally produced superheavy dark matter. It concerns fluctuations of a massive field produced in a specified inflationary background. It does not derive galactic scale selection in a stationary ensemble of Planck-mass objects. Inflation is a premise of that example alone. None of the point-count identities above requires inflation or evaporation. [Chung et al.](https://arxiv.org/abs/astro-ph/0411468) · [Point-count identity](https://arxiv.org/pdf/1806.10414)

### Inferences

- Spatial stationarity means that equal-time correlations depend on separation. It permits a nontrivial \(S(k)\) but leaves its shape undetermined. Time stationarity is a stronger claim. A model predicting a preferred comoving scale would need to derive a feature at \(k_\ast\), identify what fixes \(2\pi/k_\ast\), and show how its position and amplitude evolve. This separates a primordial prediction from a scale acquired during later gravitational growth. [Initial statistics](https://arxiv.org/pdf/1806.10414) · [Transfer calculation](https://arxiv.org/pdf/astro-ph/0302035)

### Gaps

- Searches covered PBH exclusion and shot noise, Planckian interacting massive particles, Planckeons, direct relic production, and superheavy-field isocurvature. The missing link is a specified formation state and gravity-only many-body evolution yielding that scale and its persistence. Neither a general prohibition nor a universal enhancement follows from the studies checked.
