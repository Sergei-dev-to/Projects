# A quantum incoming state for the folded-pulse calculation

Date: 2026-09-07. Controlled preparation check; no novelty or common-origin claim.

Follow-up: `C1_SCATTERING_ACCESS_RESULT.md` uses the actual two-channel
fermion S matrix. Its weak-pulse leakage bound excludes two informative
outgoing channels in the stated completion, with a no-fold control.

## Result

The classical pulse in `C1_MAP_REGIME_RESULT.md` has an explicit pure,
unitarily prepared incoming-channel fermion state. Its number of particle-
hole excitations approaches the classical moved-area estimate at large
phase strength, but not at small strength. Exact energy fluctuations are
also accessible. None of these incoming quantities singles out folding.
The target-field contact prescription remains unresolved.

## The actual inverted oscillator

For H=(p^2-q^2)/2, take R=(p-q)/sqrt(2), K=-(p+q)/sqrt(2).
Then [R,K]=i*hbar and H=-(RK+KR)/2. In the R>0 incoming channel,
y=log(R/sqrt(mu)), including the square-root Jacobian in wavefunctions,
gives H=i*hbar*partial_y. Its reference sea occupies conjugate momenta
pi_y>=mu, corresponding to energies H<=-mu.

Apply the one-body phase unitary

    U(y)=exp(i*phi(y/sigma)),
    phi(z)=nu*z*exp(-z^2/2),
    nu=mu*epsilon*sigma/hbar, sigma^2=kappa*epsilon.

Since hbar*partial_y phi=-mu*a(y), the semiclassical occupied boundary
has H=-mu*(1-a(y)), exactly the incoming contour used previously. The
evolved state is still a projection, P(t)=U_t P0 U_t^dagger, with
U_t(y)=U(y+t). This is an exact channel construction, not exact quantum
equality to a sharp classical phase-space droplet.

The other scattering channel and nonperturbative transmission must be
specified to make a complete nonperturbative string model. They are not
silently removed by this channel calculation. No claim that a one-sided
classical droplet is an exact spectral projector of the full quantum H.

For separation s=y-y', the sea kernel away from coincidence is
i*exp(i*mu*s/hbar)/(2*pi*s). Multiplication by
exp(i*(phi(y/sigma)-phi(y'/sigma)))-1 gives the excess kernel. Its
point-split limit is mu*a(y)/(2*pi*hbar); its integral is zero.
This uses the infinite-sea subtraction. A finite occupied band with two
moving edges does NOT give this limit by taking its on-site density first.
It is not a prescription for the target G2 composite.

## Exact counts and their limit

Let c_n be Fourier coefficients of U on a long periodic y/sigma interval.
With sea modes n>=0, exact infinite-sea formulas on that circle give

    N_particles = sum_(n<0) (-n)*|c_n|^2,
    N_holes     = sum_(n>0) n*|c_n|^2.

They agree for this zero-winding pulse. The crossing block
A_ij=c_[-(i+j+1)] has singular values squared p_j. Particle counting is
the product of Bernoulli generating factors (1-p_j)+p_j*exp(i*chi).
This concerns energy-mode particles, NOT independent spatial observers.

[Keeling, Klich and Levitov, cond-mat/0604017v2](https://arxiv.org/html/cond-mat/0604017),
main text read: the phase-unitary construction, crossing-block excitation
counts and particle-hole content are explicit prior art. Their Eq. 19
supplies the continuum Fourier formula. Our Gaussian derivative pulse
is not their minimal, charged Lorentzian excitation. This is an application
of established electron quantum optics, not a new mechanism.

For our pulse on the line, the weak-strength count per species is
nu^2/(4*pi)+O(nu^4). Its semiclassical large-strength leading term is
abs(nu)*exp(-1/2)/pi. Numerical circle length160, grid65536:

| nu | Exact circle count per species | Classical area estimate |
| --- | --- | --- |
| .1 | .00079550638 | .019306471 |
| 1 | .076962996 | .19306471 |
| 5 | 1.0472312 | .96532353 |
| 20 | 3.9363337 | 3.8612941 |
| 100 | 19.416317 | 19.306471 |

These are converged Fourier calculations for the circle, not certified
continuum quadratures. At nu100, lengths80,160,320 give19.41574035,
19.41631680,19.41646059. The small difference does not explain the
physical finite-nu correction to the classical leading term.

The coherent-current vacuum probability on the line is
exp(-nu^2/(4*pi)). On the circle its exponent is
sum_(n>0) n*|phi_n|^2. Independent determinants det(1-A*A^dagger)
agree for nu1,5,10. A sinusoidal phase checks the implementation against
the Bessel crossing matrix and exponent nu^2/4.

## Energy, not just counts

For the normal-ordered channel Hamiltonian, the exact line results are

    mean Delta_E = 3*hbar*nu^2/(16*sqrt(pi)*sigma),
    Var Delta_E  = hbar^2*nu^2/(2*pi*sigma^2),
    sd(Delta_E)/mean Delta_E = 8*sqrt(2)/(3*abs(nu)).

The mean follows both from Fourier particle-hole energy sums and
hbar/(4*pi)*integral dy (partial_y phi)^2. The variance follows from the
coherent-current oscillator distribution and independently from the full
one-edge Wick expression Tr[P0 B(1-P0)B], B=U^dagger H U=H-hbar*phi'.
Numerically checked by constructing the buffered Fourier unitary and
its transformed Hamiltonian, not by assuming diagonal occupations.
At nu20, sigma=hbar=1, the mean is42.31421877, variance63.66197724,
and fractional standard deviation .18856181.

Thus the incoming source energy becomes relatively concentrated smoothly
as nu grows. This is neither decoherence nor redundancy; U^dagger reverses
the preparation, and the global state is pure. Fold parameter kappa and
this dimensionless phase strength play different roles. Varying them
does not produce a demonstrated joint transition of access and geometry.

## Relation to the physical next question

[Karczmarek and Wang, 0810.2365](https://arxiv.org/html/0810.2365),
Sections3-4 now read, identifies the integrated incoming stress as the
coefficient of a leading gravitational contribution to scattering of a
second pulse. Its nonlinear bulk reconstruction is perturbative; higher
orders need additional string states. The arXiv history has only v1,
which is its latest arXiv version, not an omitted v3. The journal-version
comparison has not been completed.

This gives a physical reason to compute source energy statistics. It does
NOT justify exponentiating that classical scattering coefficient into an
invented QND source-receiver unitary. Nor does it determine the full
quantum bulk map at the fold. Next use the exact incoming state with the
actual asymptotic scattering operator or a matched composite prescription.
Stop if this only reproduces known coherent-state source concentration;
it cannot count as the requested original common-origin mechanism.

## Reproduction

`python c1_incoming_state.py` prints counts, energy statistics and vacuum
determinants. Seven tests cover preparation, subtraction, charge balance,
grid checks, weak/strong limits, crossing probabilities, a Bessel control,
and an independent transformed-Hamiltonian Wick calculation.
Combined focused suite:57 tests/7.672s. Last full suite739/366.453s has
not been rerun after the standalone additions. No live command remains.
