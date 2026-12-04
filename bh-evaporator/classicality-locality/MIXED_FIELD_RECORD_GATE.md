# Mixed-field decoherence and sign records

Status: candidate application of an exact symmetry selection rule. The
general symmetry argument is elementary; cosmological novelty and a
spatially accessible record have NOT been established.

## Physical motivation and scope

[Burgess, Dineen, Holman and Kaplanek, 2607.22914v1](https://arxiv.org/html/2607.22914)
identifies a leading scalar-decoherence channel involving a short scalar
and a short tensor together. Sections 2.2 and 3.1-3.2 specify a momentum
split, a Bunch-Davies initial state and the interaction

    H_int = -2*epsilon*M_p^2*a^2 * integral
            (partial_i zeta_s) gamma_e^(ip) (partial_p zeta_e).

Their target is system purity, not separate-field or spatial record
distinguishability. We read those sections and the introductory/results
discussion, not all loop integrals. The following is our deduction for
the retained interaction, not a result attributed to the paper. It does
not modify their computed decoherence rate.

## Exact selection rule

Let S be the system, A the short-scalar sector and B the short-tensor
sector. Each has a field-inversion parity P_S, P_A, P_B, including its
conjugate momenta. These are field-sign operations, not spatial inversion.
Consider a possibly time-dependent Hamiltonian

    H = H_S + H_A + H_B + sum_alpha C_alpha A_alpha B_alpha,

with each free Hamiltonian parity even and C, A, B each odd in its own
sector. Derivatives and sums over momenta do not change this property.
Then H commutes with P_S P_A and with P_S P_B. If the initial density
operator has both symmetries, so does the full evolved density operator.
The product free vacuum satisfies this assumption.

Choose system amplitude projectors P_+ and P_- related by P_S, with
equal probabilities p_+=p_-. Define conditional environmental states by
tracing the system after the corresponding projection. Conjugating by
P_S P_B and then tracing S and B gives

    rho_(A|+) = rho_(A|-).

Conjugating by P_S P_A similarly gives

    rho_(B|+) = rho_(B|-).

These equalities hold for each entire environmental species sector, so
also for any of its fragments. They do not require a fixed classical
source, a QND Hamiltonian, commuting interactions at different times, or
a Gaussian approximation to the evolved state. The joint conditional
states need not coincide; instead they are related by a single-sector
parity conjugation.

Thus the retained channel alone cannot place a sign record in either
species separately. It can encode magnitude, and can encode sign jointly.
With multiple system modes the guaranteed ambiguity is simultaneous
system-field inversion; do not claim every relative sign is hidden.
This is an ensemble discrimination test, not a demonstration of stable,
nondisturbing classical records or autonomous observers.

## What can break it

The full interacting cosmology does not have both of these symmetries.
Environment-only gamma_e*(partial zeta_e)^2 is even under P_A and odd
under P_B; it breaks P_S P_B but preserves P_S P_A. It can therefore make
the A sector distinguish signs while the B sector remains blind in that
restricted extension. Other scalar/tensor vertices, background
conditioning or initial non-Gaussian states can break more symmetries.

All-orders statements about this retained Hamiltonian are not all-orders
statements about gravity. In particular, an interaction negligible for
leading system purity can be leading for a marginal record whose lower
order vanishes. A long-time resummation cannot omit those terms solely
on the grounds that the purity calculation did not need them.

## Quantum-source control

`mixed_field_record_gate.py` evolves a finite 3 x 5 x 5 oscillator
truncation with noncommuting source free dynamics and two time segments.
For q_S*q_A*q_B, positive/negative source-coordinate bins yield

    D_A = 5.2e-17, D_B = 5.8e-17, D_AB = .5823497660.

Adding .3*q_A^2*q_B gives

    D_A = .1866479068, D_B = 1.3e-16, D_AB = .5881779591.

These are exact finite-model controls, not convergence claims for the
untruncated oscillator or gravitational field. The extension is a symmetry
test; a single q_A^2*q_B oscillator is NOT a literal allowed Fourier
triad of the transverse-traceless gravitational vertex.

## Explicit normalizable packet control

Take independent Gaussian coordinates A,B with variance one and momentum
variance 1/4, and a qubit source s=+1,-1. The conditional packet is

    psi_s(A,B)=psi_0(A) psi_0(B)
               * exp[-i*B*(s*lambda*A + mu*A^2)].

All phases are implemented unitarily. They commute, so the environmental
mu term cancels out of the source overlap exactly:

    L = <psi_-|psi_+> = 1/sqrt(1+4*lambda^2),
    D_AB = 2*abs(lambda)/sqrt(1+4*lambda^2).

At mu=0 both marginal distances vanish. Tracing B at nonzero mu gives
the scalar kernel

    rho_(A|s)(a,a') = psi_0(a) psi_0(a')^*
      * exp[-(s*lambda*(a-a') + mu*(a^2-a'^2))^2/2].

It depends on s through the interference term lambda*mu. The B marginal
remains sign blind by a -> -a. At lambda=.4:

| mu | D_A | D_B | D_AB | L |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | .6246950476 | .7808688094 |
| .1 | .1620965956 | 0 | .6246950476 | .7808688094 |
| .2 | .2692322494 | 0 | .6246950476 | .7808688094 |

For mu=.2 the 60-to-100-node change in D_A is 3.92e-10. Quadrature nodes
are numerical integration points, not physical tensor factors.

## Weak signal and an explicit reader

For lambda and mu jointly small, the leading difference kernel is

    delta rho_A = -2*lambda*mu*psi_0(a)*psi_0(a')
                 *(a-a')^2*(a+a') + higher orders.

In normalized Gaussian-Hermite states u_0,...,u_3, the even-to-odd block
inside the polynomial is M=[[2,sqrt(6)],[-sqrt(2),0]]. Its singular values
sum to sqrt(12+4*sqrt(3)). Consequently

    D_A = 4*sqrt(3+sqrt(3))*abs(lambda*mu) + O(epsilon^4),

when lambda,mu=O(epsilon). The coefficient is 8.7013109886. This contrasts
with D_AB=2*abs(lambda)+O(lambda^3). It is not a cosmological slow-roll
scaling result: matching lambda and mu to physical kernels remains undone.

A positive quadrature measurement X_theta=A*cos(theta)+p_A*sin(theta)
already reads part of this information. Conditional on B=b its output is
normal with

    mean = -s*lambda*b*sin(theta),
    variance = (cos(theta)-2*mu*b*sin(theta))^2 + sin(theta)^2/4.

Average this density over the unit Gaussian b. Its third moment is
12*s*lambda*mu*sin(theta)^2*cos(theta). Pure A or pure p_A readout is
blind; a rotated quadrature is not. At lambda=.4, mu=.2, theta=pi/4,
the outcome total variation is .13005375855. The 100-to-140-node change
is 4.4e-12, while the adaptive outcome integral reports error about
6.6e-10. No claim of accuracy beyond that estimate is warranted.

## Next physical gate

This is not yet spatial redundancy. The actual gravitational contraction
must be retained, along with momentum conservation. Two identical
collinear scalar Fourier legs cannot couple to a transverse-traceless
tensor leg through gamma_ij*k_i*k_j. Thus the toy q_A^2*q_B symmetry
breaker cannot simply be renamed a cosmological vertex.

Next construct a noncollinear short-mode triad linked to the long mode
through a shared tensor exchange. Identify the first nonzero scalar-only
conditional observable, including its momentum dependence, and compare
it with established graviton-exchange trispectra and phase/momentum
correlators. A frozen diagonal phase changes no field-amplitude
probabilities, so an ordinary equal-time scalar bispectrum is not
automatically the right record witness. Only after this gate should a
spatial window, readout duration or record-count calculation be attempted.

The candidate framing is that the leading channel for losing coherence
need not be the leading channel for making a metric alternative publicly
readable. Both halves separately are familiar quantum-information facts.
Whether their quantitative separation in this physical interaction is
new and useful remains to be demonstrated; keyword searches alone do
not establish priority.

Immediate prior-art lead: [Seery, Sloth and Vernizzi,
0811.3934](https://arxiv.org/abs/0811.3934) computes the scalar trispectrum
from graviton exchange. Only the abstract was read at this checkpoint.
The exchange diagram and angular structure are not proposed as new.
Read its full wavefunction/in-in treatment before interpreting the
record witness as additional physical content.

Verification checkpoint: seven focused tests pass; complete suite passes
378 tests in 33.452s. Both result JSON files have been regenerated.
