# Spatial records under the full finite-N gap Hamiltonian

Date: 2026-09-07. Status: controlled compatibility result, NOT an original
common-origin mechanism. Code: `c1_gap_records.py`, seven focused tests.

Follow-up executed: `C1_GAP_EXACT_RESPONSE_RESULT.md` computes exact moments
past the perturbative window. Records survive substantial waveform changes
and can become readable before the low-energy cone arrives. The native
fermion-sector check cautions against treating these pulses as a smooth
classical bulk. Continue with the physical operator map, not fixed-A sweeps.

## Question and answer

Can the low-energy local regime of exact finite-N bosonization actually
distribute a classical alternative to separated, initially uninformative
receivers, without dropping the exact interaction during record formation?

Yes, for the explicitly prepared smooth pulse below. At N=262144 and A=6,
the full-unitary probability that either of two receiver sign measurements
is wrong is bounded by 0.000969 throughout t in [1.1,1.5]. This is an
analytic sufficient inequality evaluated in double precision, not an
interval-arithmetic proof of the displayed decimal. Bounds include mode
truncation and temporal interpolation; omitted floating-point roundoff is
far below the stated rounding margin in the checks performed.

The receivers are regions of the PUBLISHED GAP-BOSON LATTICE. We have not
identified them with eigenvalue-local or string-target observer algebras.
The result is therefore not gravitational horizon formation or GR.

## Source and exact spectrum

[Mandal and Mohan, JHEP03(2025)210](https://link.springer.com/article/10.1007/JHEP03(2025)210)
provide exact finite-N gap bosons and a low-energy lattice field description.
The source's low-energy locality is prior art. Its exact Hamiltonian is
not the local lattice approximation. The journal PDF was downloaded and
its Hamiltonian subsection read, in addition to the earlier arXiv reading.

Let r_k be the gap-boson occupations, R_k=sum_(i>=k)r_i and
alpha=(hbar*pi/L)^2. With ground energy subtracted,

    H/alpha = N sum_k k r_k
            + 1/2 sum_k [R_k^2 - 2(k-1)R_k].

This follows directly from the exact square sum
1/2 sum_k(R_k+N-k+1)^2. Journal Eq(2.22), like arXiv Eq35, instead displays
-k(k-1)R_k. The discrepancy is verified against the exact fermion spectrum:
N=3,r_3=1 gives excitation7.5*alpha, not6.5*alpha. We use the exact square.
This correction is algebra, not a physical novelty claim.

Put L=pi,hbar=1/N, giving Fermi velocity1. The dimensionless generator is

    K = sum_k k r_k
      + [sum_ij min(i,j) r_i r_j - sum_k k(k-1)r_k]/(2N).

Its vacuum is exactly the gap-boson vacuum. On the weighted sector
Q=sum_k k r_k <= B, the interaction obeys |K-Q|<=B^2/(2N).
This sufficient uniform bound is attained on the first-mode number state;
it is not a claim that locality fails above B~sqrt(N).

## A spatial preparation and actual readouts

Set dx=pi/(N+1), x_j=j*dx,

    O_ji = sqrt(2/(N+1)) sin(pi*j*i/(N+1)),
    omega_i = 2 sin(i*dx/2)/dx.

Use canonical site variables [q_j,p_k]=i delta_jk, with q_j equal to
sum_i O_ji(a_i+a_i^dagger)/sqrt(2 omega_i). The nearest-neighbor comparison
generator is K_lat=sum_i omega_i r_i, up to an irrelevant vacuum constant.
It has the SAME vacuum as K.

The compact smooth source f is centered at pi/2 with radius .2. Receiver
w_L is centered at pi/2-.65 with radius .15; w_R is its reflection. Each
bump is exp[-1/(1-z^2)] inside |z|<1 and zero outside, normalized so its
discrete integral is1. The three supports are disjoint.

Prepare two alternatives with the source-supported unitary

    |psi_+/- > = exp[+/- i A sqrt(dx) sum_j f_j q_j] |0>.

The ENTIRE exterior reduced density matrix is identical between the
alternatives at t=0: a unitary on the source cannot alter its complement.
This remains true despite vacuum entanglement. No separate receiver
copying interaction is installed. The amplitudes are

    beta_i = +/- i A sqrt(dx) (O^T f)_i / sqrt(2 omega_i).

Measure Q_L/R=sqrt(dx) sum_j w_L/R,j q_j, guessing the sign from Q>0.
Under K_lat these are Gaussian, with branch means +/-M(t) and variance V:

    M(t) = A dx sum_i w_hat_i f_hat_i sin(omega_i t)/omega_i,
    V = dx/2 sum_i w_hat_i^2/omega_i.

In the continuum the traveling pulse gives M=A/2 during the chosen
readout interval. The numerical bound instead uses the finite lattice:
the lowest2048 modes, an absolute high-mode tail, and a Lipschitz
interpolation error between401 time samples. Reflection makes both
receiver distributions identical. Ideal single error <=Phi(-M_lower/sqrt(V)).

## Full-unitary error bound, not mean-field evolution

K and K_lat commute. Their difference has the form

    D = a.r + r^T B r/2,
    a_i = i-omega_i-i(i-1)/(2N), B_ij=min(i,j)/N.

In the prepared coherent product, r_i are independent Poisson random
variables with means m_i=|beta_i|^2. Their EXACT quadratic moments give

    E D = a.m + [m^T B m + sum_i B_ii m_i]/2,
    Var D = sum_i m_i[a_i+(Bm)_i+B_ii/2]^2
          + 1/2 sum_ij B_ij^2 m_i m_j.

After removing the irrelevant mean phase, the vector phase inequality
implies the pure-state trace distance

    distance(U_exact psi, U_lat psi) <= delta(t)=|t| sqrt(Var D).

The Poisson variance is checked by independent full occupation enumeration
in three modes, including a direct characteristic-function overlap test.
All interaction terms, including self-interactions, enter this bound.
The min(i,j) structure permits O(N) evaluation, with no many-body cutoff.

A measurement-event probability changes by at most delta. Therefore

    exact single sign error <= p_ideal + delta,
    exact probability(either receiver wrong) <= 2 p_ideal + delta.

The last inequality uses the ideal union bound followed by ONE joint
event bound; there is no independence assumption for the receivers.
These are bounds at every readout time in the interval, not a theorem
about repeated measurements or infinite record lifetime.

## Reproduction

`python c1_gap_records.py`, A=6, interval[1.1,1.5]:

| N | Global distance bound | Joint sign-error bound |
| --- | --- | --- |
| 4096 | .05748566 | .05755175 |
| 16384 | .01442265 | .01448874 |
| 65536 | .003608897 | .003674990 |
| 262144 | .000902428 | .000968520 |

At the largest N: M_lower=2.99275427, V=.562615134,
p_ideal<.000033047. Mean total occupation is19.9128 and weighted
occupation60.7605. Individual sign-error bound is .000935474.
Receiver reflection/mean symmetry and the initially zero support overlap
are checked. Temporal sampling refinement improves the lower bound;
changing mode cutoff leaves a negligible absolute tail.

## A growing classical limit does fit inside the controlled regime

Fixed compact smooth source and receiver profiles have uniformly bounded
discrete spectral Sobolev sums. Since 2i/pi<=omega_i<=i, their Poisson
weighted moments satisfy sum_i i^p m_i<=C_p A^2 for each fixed p, uniformly
at sufficiently large N. One way to prove this is to odd-extend the smooth
profile periodically and use the alias sum for its rapidly decaying
Fourier coefficients. The normalization tends to a positive constant.

Use |i-omega_i|<=i^3 dx^2/24 and (Bm)_i<=i sum_j m_j/N in the exact
variance formula. For fixed time this gives

    delta <= C (A + A^2 + A^3)/N,

with profile- and time-dependent C. The ideal mean/s.d. grows linearly
with A on the receiver plateau, giving p_ideal<=exp(-c A^2)/2 for a
positive profile-dependent c. Thus A->infinity with A=o(N^(1/3)) is a
SUFFICIENT joint record/local-wave limit. It does not locate a necessary
breakdown scale. For example A=2 sqrt(log N) yields:

| N | A | Weighted occupation | Joint error bound |
| --- | --- | --- | --- |
| 4096 | 5.76811 | 56.1547 | .05290424 |
| 16384 | 6.23027 | 65.5138 | .01574934 |
| 65536 | 6.66044 | 74.8729 | .00463420 |
| 262144 | 7.06446 | 84.2320 | .00135000 |
| 1048576 | 7.44660 | 93.5911 | .000389473 |

The limiting claim concerns this state family and its propagation, not
a uniform theorem for every operator and state at those energies.

## What classicality means here

This is a binary redundant record criterion, not just diagonalizing one
reduced density matrix. A coherent preparation with a source label,
(|+>_S|psi_+>+|->_S|psi_->)/sqrt(2), remains globally pure under K.
When the other receiver distinguishes the branches with error epsilon,
its root fidelity is at most2 sqrt(epsilon(1-epsilon)), provided the
parity-symmetric branch errors are both bounded by epsilon<=1/2.
The reduced off-diagonal block on S plus the first receiver consequently
has norm bounded by that fidelity. Its trace distance from dephasing S
is at most sqrt(epsilon(1-epsilon)). Quantum phase is hidden from that
restricted observer, not destroyed globally. This standard fidelity
argument does not assume a product environment or a collapse law.

Neither a unique pointer variable nor the spatial algebra was selected by
this calculation. They were specified through the published map and pulse.
At present there are two records, not a proof of unbounded redundancy.

## Review against the aspiration and literature

This is a nonempty, controlled operational overlap beyond only fixed low
occupations. It removes one possible objection: good records need not
automatically invalidate the same state's local propagation description.
It does NOT make locality the consequence of record formation, and gives
no universal state number, Planck scale, gravitational field or horizon.

The quantum-information mechanism is established. In particular,
[Blume-Kohout and Zurek,0704.3615](https://arxiv.org/html/0704.3615) analyze
redundant information in a vacuum oscillator environment. Main text
through the Gaussian-dynamics construction was read here. Their chosen
fragments are bath oscillators/bands; the paper explicitly treats that
decomposition as essential. Our lattice receiver error bound is a different
application, not a discovery of vacuum records or hidden complementary
information. Searches found no exact record calculation for this gap
Hamiltonian, but absence of a search hit does not establish novelty.

Next discriminator: exploit the exact diagonal Hamiltonian to separate
mean-field propagation shifts from quantum dephasing. Determine whether
loss of a local response and loss of record access are actually locked,
or only different sufficient bounds happen to involve A and N. Do not
declare a transition when the global state-distance upper bound becomes
large. No more fixed-A refinement is needed for the compatibility result.
