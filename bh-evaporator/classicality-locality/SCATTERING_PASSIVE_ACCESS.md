# I1: passive position access to the parity records

2026-09-06. Status: analytic readout limitation and finite-time literature
audit. No new numerical experiment or novelty claim. The parity records
remain valid on their specified asymptotic algebra.

## Question and answer

Can the three parity records in SCATTERING_PARITY_RECORDS.md be read merely
by letting the massive fragments propagate freely and measuring their
positions far in the future?

For the fixed normalizable preparations used there, the answer is NO in
the asymptotically late limit: the total-variation distance between the
two conditional position distributions tends to zero. This is a standard
dispersive-scattering consequence, not a new gravitational no-go. It does
not settle a finite-distance arrival experiment, a coherent recombination,
an interacting detector, or a massless output channel.

## Why the hypotheses hold for the present construction

The outgoing joint S-matrix for the free seed is momentum diagonal.
Conditioning on the original source alternative and tracing the other
particles leaves the same observer momentum probability distribution for
both source alternatives. They differ in off-diagonal phases only.
This statement holds for the normalizable charge packets, not only the
ideal fixed-charge states. Changing from flattened (r,B,phi) measure to
Lebesgue momentum measure multiplies both densities by the same Jacobian.

The relevant asymptotic Hamiltonian for N observed massive particles is

    H_0(p) = sum_i sqrt(m_i^2+p_i^2),  m_i>0.

Its velocity map is one-to-one:

    v_i=p_i/sqrt(m_i^2+p_i^2),
    p_i(v)=m_i*v_i/sqrt(1-v_i^2),
    det(dp/dv)=product_i m_i/(1-v_i^2)^(3/2).

This invertibility, and normalizability, matter. The massless linear
dispersion relation is NOT covered. Nor is an exactly monochromatic
non-normalizable state, a bound memory, or interacting future evolution.

## Strong asymptotic statement

For an outgoing pure momentum wavefunction f, stationary phase gives,
with x=t*v and |v_i|<1,

    t^(N/2) exp[-i*t*(p(v).v-H_0(p(v)))+i*N*pi/4] psi_t(t*v)
      -> sqrt(det(dp/dv))*f(p(v))

in L2(dv). The limiting function is zero outside the velocity cube.
One first establishes the result for smooth compactly supported f, where
the Hessian of H_0 is positive and bounded away from zero on its support.
The corresponding asymptotic transform is an isometry. Density of that
class in L2 and unitarity of free evolution then extend strong convergence
to every L2 packet, including our discontinuous compact momentum windows.

The elementary inequality

    || |a|^2-|b|^2 ||_1 <= (||a||_2+||b||_2)*||a-b||_2

turns this into L1 convergence of probability densities:

    t^N |psi_t(t*v)|^2 -> det(dp/dv)*|f(p(v))|^2.

Finite-rank approximation extends the result to trace-class mixed states.
Consequently any two states with the same momentum probability density
have D_TV(position distributions at t) -> 0. Rescaling x to v does not
change total variation. This is stronger than weak convergence of a few
velocity bins; weak convergence alone would not justify the conclusion.

As a transparent nonrelativistic check, the exact free propagator factors
into a chirp, a Fourier transform and a dilation. The input chirp is
exp(i*sum_i m_i*x_i^2/(2*t)), which converges strongly to identity by
dominated convergence. The same L1 result follows without stationary-phase
asymptotics. No new Gaussian simulation is needed to establish this fact.

Literature lead: Farina and Mosley, *The asymptotic localization of position
probability in quantum mechanics*, J. Math. Phys. 31, 1435-1440 (1990).
The indexed primary scan's abstract/introduction and a section-IV excerpt
were accessible; direct retrieval of the issue PDF failed. Do not describe
that paper as fully read or attribute the stronger total-variation version
to it without checking its complete argument. The proof above explicitly
uses strong wavefunction asymptotics, not only its advertised localization
statement. The general far-field/time-of-flight correspondence is established
physics, also illustrated in
[Witten's scattering lectures](https://member.ipmu.jp/yuji.tachikawa/lectures/2019-theory-of-elementary-particles/wittenlectures1.pdf).

## What this means for access

- Any classical processing of the simultaneous position outcomes, including
  finite-resolution bins or relative positions of the measured particles,
  can only decrease their total variation. Even arbitrarily fine bins do
  not evade the full-distribution late-time limit.
- Adding a finite number of freely propagating MASSIVE reference particles
  does not help within the free-seed model if they are included from the
  outset and their conditional joint momentum distributions are identical.
  Apply the same statement to the enlarged observed system. This is not a
  theorem about arbitrary quantum clocks or all possible references.
- The limiting result gives NO preparation-independent finite readout
  time, no universal number of states, and no horizon. It is not uniform
  over all incoming phases or time-dependent families of preparations.
- A first-arrival detector is an instrument with dynamics, not automatically
  a position measurement on one late time slice. Its entire click history,
  intermediate backaction and switching are not covered by this proof.
- Canonical asymptotic particle positions are not by themselves a covariant
  local QFT detector model. The statement is conditional on this specified
  passive position readout; it does not manufacture a local observable.

The parity projector connects different velocity configurations, so it is
not becoming a passive trajectory label. Its distinguishability remains
high while this particular readout loses access. This is an operational
distinction between an encoded quantum phase record and a demonstrated
locally readable classical record, not evidence for a gravitational horizon.

## Finite-time dynamics: what the next primary source supplies

Read [Cardy and Doyon 2010.15733](https://arxiv.org/pdf/2010.15733),
sections 2.1-2.2, the relevant many-species passage of 3.6, section 4 and
the conclusion. They give a microscopic particle-width interpretation of
current-current deformations, a quantum coordinate-shift construction in
the nonrelativistic hard-core setting, and the relativistic scattering
phase and coordinate flow. Their many-species transmitting collision
dynamics is explicitly not fully derived. These are known results.

Two restrictions are decisive here. Our particles are distinguishable,
transmitting, and have different masses across fragments; reflecting
hard-core quantum rods are not automatically the same model. Also the
positive delay phase used here corresponds, in their convention, to the
negative-width/added-free-space interpretation. Replacing it by ordinary
positive excluded-volume rods would reverse the relevant physical sign.

The paper therefore supplies a useful finite-time lead but NOT an already
verified quantum instrument for our parity packets. In particular, the
separated-particle canonical flow does not specify what the wavefunction
and detector coupling do across collision/coincidence regions.

## Next deciding calculation

Do not free-propagate an out-state backwards into an interaction region
and label the result an exact finite-time prediction. A finite readout
must identify its underlying dynamics and its relation to the S-matrix.

The next bounded audit is the quantum realization of the transmitting,
massive finite-time coordinate map, including its domain and collision
matching. Ask whether it defines a unitary evolution and a finite-resolution
relational detector observable for the SAME phase and preparations. If
additional matter interactions are needed, separate their readout role
from the gravitational imprint. Do not silently replace this task with
a classical rod simulation or another abstract parity gate.
