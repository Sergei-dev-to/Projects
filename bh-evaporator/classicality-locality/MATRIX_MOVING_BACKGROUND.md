# Can intrinsic transfer operate before the background changes?

Date: 2026-09-06. Status: conditional calculation, not a novel mechanism claim.

## Model and question

Continue the four-real-oscillator residual-Gauss-invariant sector of
[MATRIX_FAST_TRANSFER.md](MATRIX_FAST_TRANSFER.md). Set hbar=1, fast masses=1,
omega=g*r, and give the separation a radial mass M. This explicitly chosen
radial completion is not the full gauge-reduced matrix Hamiltonian.

The initial source is the invariant pair A and the receiver is the other
target-direction doublet. In the N=2 shell, fast energy is 4*g*r to leading
order. From rest, its force gives r(t)=r0-2*g*t^2/M. At r=c*r0:

    tc = sqrt((1-c)*M*r0/(2*g))
    theta = tc/(8*r0^2) * [1/c + atanh(sqrt(1-c))/sqrt(1-c)]
    P(A -> B) = sin(theta)^2                  (resonant approximation)

For fixed c and small theta, P is proportional to M/(g*r0^3). For c=1/2,
the coefficient is about 0.04117. This is a model-specific parameter,
not a universal state count or a Planck scale.

The implementation retains the nonresonant quartic terms and the moving-basis
generator S=i*sum(a_dagger^2-a^2)/4. Its contribution to H is (rdot/r)*S.
Fast evolution is unitary; the radial coordinate is either prescribed BO or
self-consistent Ehrenfest, not a quantized wavepacket. Ehrenfest uses the
physical force -g*<sum Q_i^2>, not a naive derivative at fixed Fock labels.

## Numerical checks

M=g=1, c=1/2, cutoff=8; probability of the joint final pair state B:

| r0 | Resonant prediction | Moving-basis evolution | Ehrenfest evolution |
|---:|---:|---:|---:|
| 16 | 1.0051e-5 | 1.0848e-5 | 1.0854e-5 |
| 32 | 1.2564e-6 | 1.2698e-6 | 1.2699e-6 |
| 64 | 1.5705e-7 | 1.5726e-7 | 1.5727e-7 |

The maximum BO adiabatic parameters are 0.125, 0.0442, and 0.015625.
The r0=8 row retained in the JSON is marginal (0.354), not an asymptotic test.
Cutoff=10 and tighter solver tolerances agree. Ehrenfest energy errors are
below 1e-9 in the tabulated regime. BO total energy is not exactly conserved:
its prescribed trajectory neglects subleading fast feedback.

Receiver excitation alone is misleading. At r0=64 its probability is
1.5414e-5, but 1.5252e-5 remains with the quartic interaction removed on the
identical trajectory. An independent fixed-coordinate mode-function ODE
reproduces that Gaussian control, including its pair-state probability.

Instead compare receiver occupation distributions for source inputs vacuum
and A on the SAME trajectory. The equal-prior advantage over random guessing
is 4.8210e-6, 6.0045e-7, 8.0246e-8 for r0=16,32,64. With no quartic it
vanishes to cutoff/numerical accuracy. This is a receiver-only measurement,
not an optimized POVM. Different input-dependent trajectories would introduce
another communication channel, so were deliberately not used in this test.
The common path is self-consistent only to leading order for input A.

Pair transfer itself is a joint diagnostic, not independently readable public
redundancy. Neither this calculation nor the occupation readout establishes
spatially separated observers, durable records, or a causal horizon.

## A quantum-radial correction that cannot be omitted

The semiclassical calculation is NOT the complete leading quantum answer.
Projecting quantized radial kinetic energy into the moving N=2 shell gives
the Born-Huang matrix P*S*(1-P)*S*P/(2*M*r^2), since P*S*P=0. On A,B:

    P*S^2*P = [[3/2, 1/2], [1/2, 3/2]]

This is exactly the projected quartic matrix. For this radial completion the
geometric off-diagonal term is 1/(4*M*r^2), compared to the quartic
1/(4*r^2). At M=1 it is equally large. Thus even removing the quartic is not
a no-communication control once the shared radial coordinate is quantum.

The energy-denominator-weighted virtual matrix through adjacent shells is

    P*S*(2-N)^(-1)*(1-P)*S*P = -I/2.

Its leading velocity-dependent contribution is diagonal on A,B; it does not
cancel the displayed geometric off-diagonal term at this order. These are
verified algebraic identities, not yet a converged radial-wavepacket result.
Full radial quantization and its approximation errors are the next gate.

## Interpretation and prior work

The known bosonic linear confinement mechanism is not our discovery.
[Berenstein and Guan, 2105.04577](https://arxiv.org/html/2105.04577), especially
sections II-III, already use adiabatic off-diagonal occupations to control
linear radial forces and return times. They also discuss the fermionic
zero-point contribution needed for their evaporation model. Our additional
diagnostic compares a specified invariant information-transfer channel to
that return motion; priority for this comparison remains unestablished.

The finite-M result does not give a no-go theorem. On the prescribed trajectory
theta is proportional to sqrt(M/(g*r0^3)); increasing M can permit substantial
transfer while making motion more adiabatic. A collective origin of that
inertia, its own records, and stability must be derived, not inserted and
called emergent classicality. Supersymmetry and higher occupation are other
untested changes. The quantum-radial correction further limits any conclusion
drawn from the semiclassical coefficient.

## Reproduction

    python matrix_moving_background.py --output matrix_moving_background_results.json
    python -m unittest test_matrix_moving_background -v

Nine tests cover analytic trajectory and phase, independent Gaussian
dynamics, absence of source information in the prescribed no-quartic control,
norm and energy checks, cutoff/tolerance convergence, transfer scaling,
operator identities, and invalid parameters.
