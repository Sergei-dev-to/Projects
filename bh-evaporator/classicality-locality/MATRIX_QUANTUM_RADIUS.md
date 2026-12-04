# Quantum radial completion: transfer and its limits

Date: 2026-09-06. A7 result: verified mechanism benchmark; mechanism novelty rejected.

## Declared Hamiltonian

On r>0 with flat measure dr, add p_r^2/(2M) to the four-real-mode fast
Hamiltonian in A4. This is a specified radial completion, NOT a derivation
of the full gauge-reduced matrix Hamiltonian, its angular terms or measure.

The fixed-coordinate implementation uses an oscillator basis at omega0=g*r0:

    H = p_r^2/(2M) + omega0*(N+2)
        + [(g*r)^2-omega0^2]*sum(Q_i^2)/(2*omega0)
        + V/(2*r0^2).

In the local-frequency basis, U(r)=exp[i*S*log(r/r0)], the equivalent
continuum Hamiltonian is

    H = [p_r + S/r]^2/(2M) + g*r*(N+2) + V/(2*r^2).

Both are implemented with residual Gauss projection and unitary sparse
matrix-exponential evolution. Initial state is a Gaussian radial packet,
standard deviation sigma=1, times local pair A. The reported pair probability
is the integral of the squared local B amplitude. This is a relational JOINT
observable involving r and both target directions, not a receiver-only record.

## Projection and verification

Using the A6 identities, the projected two-channel Hamiltonian through the
displayed geometric order is

    H_pair = p_r^2/(2M) + 4*g*r
             + (1+1/M)/(2*r^2) * [[3/2,1/2],[1/2,3/2]].

The optional leading velocity correction is the common operator
-p_r*r^(-3)*p_r/(2*M^2*g). This is a controlled expansion at large r, not an
exact effective Hamiltonian for arbitrary wavepackets or proximity to r=0.

For M=g=1, the geometric term doubles the resonant off-diagonal amplitude.
Removing the direct quartic term leaves the shared-radial-mediated coupling.
At r0=32 and the leading half-contraction time:

| Calculation | Pair probability |
|---|---:|
| Moving basis, 480 radial points, cutoff 6 | 5.2620844e-6 |
| Moving basis, 480 radial points, cutoff 8 | 5.2620826e-6 |
| Moving basis, 640 radial points, cutoff 6 | 5.2674943e-6 |
| Projected with geometry, 640 points | 5.2337151e-6 |

The last grid refinement changes the pair probability by 0.103%; the cutoff
change is below 2e-12 absolute. The remaining full/projected difference is
about 0.65%. Norm and energy errors are below 2e-12. At 640 points the mean
radius is 16.0051, close to the leading classical value 16. The 320-point
scan is exploratory: its mean radius 16.1738 is not sufficiently converged
for a precision trajectory claim.

At r0=16, c=0.85, fixed-coordinate cutoff 10 and moving-basis cutoff 8 agree
on pair probability within 4.4e-9 absolute and mean radius within 1.9e-6.
This independent representation check tests the sign and content of the
covariant kinetic term. A low fixed-frequency cutoff fails at larger
contractions, even while conserving norm and energy; those invariants alone
are insufficient accuracy checks.

The boundary-extension test is on the PROJECTED model: enlarging the domain
at essentially fixed spacing changes pair probability by 8.3e-13. A full-model
boundary extension is still missing. Its final edge probability is about
1e-7; this is a warning diagnostic, not a rigorous error bound. The r0=16
half-contraction rows have appreciable edge tails and are not the primary
quantitative result. Changing projected packet width from 1 to 0.7 or 1.5
changes transfer by about 1.4% and 1.3%, respectively; width is physical,
not a numerical parameter that should converge away. The narrower initial
packet spreads more and has larger boundary tails.

## Novelty audit and decision

[Barrera, Arovas, Chandran and Polkovnikov, 2502.17557v1, section II.2](https://arxiv.org/html/2502.17557v1)
explicitly show that the squared adiabatic gauge potential mediates
interactions between otherwise noninteracting fast subsystems. They apply it
to motion-generated spin entanglement and squeezing. Thus the mechanism
behind our no-quartic quantum-radial transfer is already present in primary
literature. Our oscillator/Gauss-sector benchmark does not establish new
physics. The paper also discusses mass renormalization and moving-state
correlations. These are not, on their own, public classical records or
emergent spacetime.

[Levay, PRA 45, 1339 (1992)](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.45.1339)
is earlier work connecting non-Abelian Born-Oppenheimer scalar structure to
the metric of Hilbert subspaces; only its abstract was accessible here.

Do not continue extending this benchmark merely to accumulate simulations.
The next question is whether the SAME degrees of freedom provide enough
inertia and accessible information to support a stable geometric regime.
[The collective-inertia check](MATRIX_COLLECTIVE_INERTIA.md) addresses the
simplest version and finds a self-consistency obstruction, not a general no-go.

## Reproduction

    python matrix_quantum_radius.py --output matrix_quantum_radius_results.json
    python matrix_quantum_radius.py --validate --output matrix_quantum_radius_validation.json
    python -m unittest test_matrix_quantum_radius -v

Finite differences are sixth-order symmetric interior stencils. Dirichlet
edges are numerical boundaries, not proposed physical horizons.
