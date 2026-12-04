# Full-spin fixed-resource bound

Date: 2026-09-07. A model-specific obstruction, not a common-emergence
mechanism or a priority claim. Units hbar=1.

## Question and answer

The preliminary QND calculation in `MULTIMODE_CAUSAL_CLASSICAL_GATE.md`
does extend to the full spin dynamics on every fixed time interval. This
does NOT use the source paper's approximation of neglecting spin precession.
For the specified bare-vacuum preparation, increasing only the ultraviolet
mode count at bounded preparation energy makes the finite-time field
channel tend to a constant vacuum channel. The effect is not generic to
large quantum systems: the mode spacing, spin splitting and coupling
profile are fixed below, while the coupling amplitude changes with N.

## Model and proof

Take the multimode Rabi model used in
[Sanchez Munoz, Nori and De Liberato](https://arxiv.org/pdf/1709.09872v2),
with an irrelevant scalar energy shift included:

    H = Hf + Hs + i sigma_x sum_n c_n(a_n^dagger-a_n) + S,
    Hf = sum_n omega_n a_n^dagger a_n, Hs = omega_x sigma_z/2,
    omega_n = n*wc, c_n = g*sqrt(n), S = sum c_n^2/omega_n = N*g^2/wc.

Let alpha_n=-i*c_n/omega_n, and let W apply D(+alpha) or D(-alpha)
conditionally on the sigma_x eigenvalue. Square completion gives

    W^dagger H W = Hf + W^dagger Hs W =: K.
    A = ||alpha||^2 = (g/wc)^2 harmonic(N).

Initially the field is its BARE vacuum. The source may be in any state,
including a purification with any spectator reference. On every normalized
source-reference vector tensor vacuum, both W-I and W^dagger-I have norm

    d1 = sqrt(2*(1-exp(-A/2))).

In the sigma_x basis, Hs flips the source and W^dagger Hs W attaches
the displacement D(+/-2alpha). The two output spin states are orthogonal,
including when their reference vectors are not. Therefore

    ||(W^dagger Hs W-Hs)|psi,0>||
        = |omega_x|/2 * d2,
    d2 = sqrt(2*(1-exp(-2*A))).

Write U=W exp(-itK) W^dagger and U0=exp(-it(Hf+Hs)). Insert the
three intermediate states W exp(-itK)|psi,0>, W U0|psi,0>, U0|psi,0>.
The initial and final displacement errors contribute d1 each. Duhamel's
identity for the middle difference integrates (K-Hf-Hs) along U0's
trajectory; that trajectory still has field vacuum. Unitarity then gives

    ||(U-U0)|psi,0>|| <= epsilon(t) := 2*d1 + |omega_x*t|*d2/2
                                 <= (2+|omega_x*t|)*sqrt(A).

This is uniform over source-reference inputs. It does not assert that
||D(alpha)-I|| is small as an operator on the whole Fock space; that
assertion would be false. Finite N displacements are unitary, Hs is
bounded, and the conjugated generator differs from Hf+Hs by a bounded
operator, so the Duhamel step has no unbounded-interaction shortcut.
The scalar +S fixes a common phase in this vector comparison; it does
not change any channel or energy difference.

## Physical resource and channel consequences

At fixed S=E and wc,

    A_N = E*harmonic(N)/(N*wc) -> 0.

This is also a uniformly bounded preparation-energy family in the full
model, not only the QND control. The ground energy satisfies
Eg >= -|omega_x|/2 by square completion. The bare-vacuum initial mean
energy is S+<Hs>, so its excess above Eg is <= S+|omega_x|.
S itself is NOT generally equal to that excess when omega_x is nonzero.
Conversely Eg <= 0 by a conditional coherent-state trial state, so bounded
excess with fixed omega_x implies S <= excess+|omega_x|/2.

For every fixed time, the field trace distance from vacuum is at most
min(1,epsilon), with trace distance defined as half the trace norm.
For two alternative source preparations it is at most min(1,2epsilon).
Their equal-prior Helstrom error is consequently at least
(1-min(1,2epsilon))/2. The same estimate allows a spectator reference:
the complementary channel's diamond-norm distance from a constant vacuum
channel is at most 2*epsilon. Here diamond norm has NO factor one-half.
No subsequent source-independent processing of these field modes can
increase their source distinguishability.

The bound also vanishes on growing windows |omega_x|*T_N*sqrt(A_N)->0.
It makes no claim at arbitrarily long times, nor for N-dependent spin
frequencies, infrared limits, initially populated baths, many emitters,
or fixed g. At fixed g, S grows as N and this argument does not suppress
the effect studied by the source authors. An increasing UV cutoff is not
an increasing number of macroscopic constituents.

## Readout and interpretation limits

These are the oscillator subsystems of the stated Hamiltonian. They are
not automatically arbitrary local gauge-invariant electric-field receiver
algebras during interaction. Local electric fields can include matter
polarization. A physical detachment/switching protocol remains needed.
Geometry, the mode dispersion and c are supplied, not generated. There
is no implication that an observable wavefront remains at fixed signal
strength when its entire source-dependent amplitude vanishes.

The source's main text and supplement were read through its spatial-field
formula, bound/propagating decomposition and approximation conditions.
It already relates multimode propagation to effective collapse; neither
that connection nor the conditional coherent solution is ours.

[Stokes and Nazir](https://arxiv.org/pdf/1902.05160), Section IV,
shows why an arbitrary time-dependent coupling is not a sufficient
physical switching specification. A prescribed moving dipole requires
motion-dependent terms obtained before the Hamiltonian reduction.
Their Eq.38 identifies the special orientation for which the simple
multipolar switching Hamiltonian agrees with that controlled model.
This is a possible control benchmark, not yet implemented here.

## Verification and priority

`multimode_resource_bound.py` independently builds the sparse full Rabi
Hamiltonian and evolves both input-spin basis vectors. Tests cover the
uniform isometry bound, an entangled reference, dense/sparse agreement,
Fock-cutoff convergence, the exact QND overlap, and preparation energies.
The analytic proof, not a finite cutoff sweep, establishes the N limit.

Polaron transformations, coherent overlaps and Duhamel estimates are
standard. Novelty of this specific resource-constrained channel statement
has NOT been established. Spin-boson ultraviolet renormalization literature
must be compared before interpreting it as more than an elementary useful
control. This closes an approximation gap; it does not meet the original
common-origin research goal.

## Switched effective model: extension checked the same day

Let the real, differentiable control mu(t) vanish at both endpoints, and
use H(t)=Hf+Hs+i*mu(t)*sigma_x*sum c_n(a_n^dagger-a_n)+mu(t)^2*S.
This is a SPECIFIED EFFECTIVE HAMILTONIAN, not a derivation of an arbitrary
experimental switch. A time-dependent W(t)=D(sigma_x*mu(t)*alpha) gives

    K(t) = Hf + W(t)^dagger Hs W(t) - i W(t)^dagger dot(W(t)).

Because the displacement direction is fixed, the last term is linear in
creation/annihilation operators and its action on vacuum has norm
|dot(mu)|*sqrt(A). There is no displacement-area phase for a real mu.
The endpoints W(0)=W(T)=I remove both endpoint dressing errors. Integrating
the two perturbations along the free vacuum trajectory gives

    ||(U(T,0)-U0(T))|psi,0>||
      <= sqrt(A)*TV(mu)
         + |omega_x|/2 * integral_0^T sqrt(2*(1-exp(-2*mu(t)^2*A))) dt
      <= sqrt(A) * [TV(mu) + |omega_x|*integral_0^T |mu(t)| dt].

For finite N the linear generator is Hf-bounded with arbitrarily small
relative bound and the pulse is smooth; the identity can be justified
on the common oscillator domain, then extended to these vacuum inputs.
Again this is a state-dependent bound, not an operator-norm estimate on
all of Fock space. It controls a reference-entangled spin as well.

For mu=sin(pi*t/T)^2, TV=2 and integral |mu|=T/2. The detached field
channel therefore converges to a constant if A_N->0 at fixed T and spin
splitting. At the endpoints the oscillator field is actually decoupled
IN THIS MODEL, so subsequent processing cannot turn its vanishing signal
into records. The bound does not fix pulse work; S, total variation and
duration are distinct controlled resources. Highly oscillatory protocols
or growing durations are not covered by a claim of bounded control.

Numerical checks integrate the full time-dependent Hamiltonian, compare
with the independent QND coherent-force integral, and check both ODE
tolerance and Fock convergence. No local detector or spatial front is
simulated here.

The physical-control gap is narrower but not eliminated: Stokes/Nazir's
parallel-motion/dipole arrangement agrees with simple multipolar
switching at their oscillator-model level. A two-level projection must
also treat the projected polarization self-energy consistently; projecting
r^2 is not generally the square of the projected r. We have not derived
this spin pulse from that moving-atom experiment and do not identify them.

## Prior-art audit update

[Hinrichs, Lampart and Valentin Martin,2502.04876v1](https://arxiv.org/html/2502.04876v1)
was read through the introduction and targeted Section4 Weyl identities
and convergence statements. It treats substantially more general spin-boson
UV limits with established dressing/renormalization methods. Our
N-dependent shrinking coupling is not their fixed-form-factor cutoff
limit; this difference does not establish originality. The current bound
is an elementary application of familiar machinery, not a new UV theory.

[Malekakhlagh, Petrescu and Tureci,1701.07935v3](https://arxiv.org/pdf/1701.07935)
was read through the main physical model and high-mode coupling argument.
Its circuit-consistent coupling turns from growth to n^(-1/2) decay. Thus
the sqrt(n) ultraviolet profile is not a universal physical law. With a
fixed low-frequency coupling and a decaying UV tail, adding modes need
not make A vanish: it instead approaches a finite value. Our fixed-S
sqrt(n) family must not be advertised as the general finite-energy case.
