# G2: local access is not a count of readable Fourier modes

Date: 2026-09-06. Classification: diagnostic/control, not established novelty.

## Question and access definition

G1 certified three Fourier-mode readouts but supplied no spatially separate
observers. Here each allowed observable is a smeared chiral current

    Q_f = integral f(x)*:rho(x): dx/(2*pi),

in the current normalization where its one-body matrix is
q_kl=f_hat(k-l). The real filter has support in one interval of half-width
.9 on a ring of circumference 2*pi. Centers are 0,2*pi/3,4*pi/3.
The intervals have positive gaps. The exact continuum current algebra has
[Q_f,Q_g] proportional to integral f*g', hence these disjoint smearings
commute. Finite band compressions only approximate these local operators.

Filters use a compact cos^6 window and the classical branch difference
as a target, with cos(x) and sin(x) projected out using the same window.
The resulting filter remains spatially supported and has f_hat(1)=0.
This is a predefined discrimination measurement, not a state-independent
discovery of a classical pointer algebra or a globally optimal local POVM.

In the ideal chiral model the initial coherent displacement shifts Q_f by
2*a*Re(f_hat(1)). Consequently the ENTIRE selected-observable distribution
is initially identical for both branches, not just its first two moments.
Any rigid translation of the original fundamental retains this null.

Important: the initial state of each WHOLE INTERVAL is not branch independent.
Other density measurements there already read the prepared long wave.
This calculation tests access to generated nonlinear structure, not a
previously blank local environment acquiring its first information.

The initial plan also removed the constant Fourier component. That extra
constraint is unnecessary: both branches have the same total charge, and
normal ordering subtracts the common background. It was removed from the
default calculation rather than using an artificially weak measurement.
It remains an optional tested control in local_filter.

## Results at the same G1 parameters

Amplitudes 100 and 50; common g*t=.002; exact Slater evolution, B=340.
Variance is computed by the same Wick/commutator identity used in G1,
now with a Toeplitz operator instead of a single-mode shift. The threshold
readout uses Cantelli, with no Gaussian-state assumption.

| Interval center | Mean A | Mean B | Variance A | Variance B | Error bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 1.77916 | .46293 | 3.63090 | 3.63092 | .5 |
| 2*pi/3 | 11.12489 | 1.70848 | 3.77697 | 3.71544 | .14457 |
| 4*pi/3 | .79645 | .37290 | 3.65235 | 3.65234 | .5 |

Unlike the three good spectral readouts, these three local filters do not
certify 5% errors. An error UPPER BOUND of .5 is uninformative; it does NOT
prove that the true error is .5, that the interval contains no information,
or that other local measurements cannot work. No spatial no-go is claimed.

The means and variances survive B=420 and twice the spatial grid resolution.
Initial branch-mean differences are below 1e-10; initial variances agree
within roundoff. A direct dense Wick contraction independently verifies
the Toeplitz implementation. Vacuum noise matches sum_(n>0) n|f_hat(n)|^2.
Spatial support, fundamental rejection and the central current commutator
are separately tested. The relative semiclassical mean error decreases
by more than a factor of three between amplitudes 50 and 100.

An initial absolute tolerance of .0005 on a classical mean comparison was
too strict: a finite quantum correction is .0007124 in the strongest
interval. The test now verifies decreasing error with amplitude instead
of demanding exact classical equality. The quantum readout values were
not changed to fit a classical approximation.

## What this changes

Harmonic creation plus an error bound is not automatically production of
spatially public records. Locality restricts the allowed combination of
frequencies; rejecting the original smooth source makes this restriction
substantial. G1 remains a valid spectral calculation but does not pass a
physical-receiver gate by itself. G2 does not yet implement finite-duration
meters or prove that the selected measurements can be exported while
retaining the continuing nonlinear evolution.

More importantly, the closest literature is closer than the initial
Darwinism-keyword searches suggested. We have now read sections 1-11 and
the beginning of the derivation in
[Bettelheim, Abanov and Wiegmann (2006)](https://arxiv.org/html/cond-mat/0607453).
They study local-potential probes of a freely evolving nonlinear Fermi wave,
relate their response to hydrodynamic information, and distinguish that
response from simply translating a linearized wave. Their observable is
a transition amplitude, not our binary quadrature error bound. Nevertheless,
the broad wave/probe/common-dynamics connection is already present there.
An added discrimination calculation is not enough to claim an original
common-origin mechanism for spacetime and classicality.

Decision: retain G1/G2 as reproducible controls and pause fluid sweeps.
An extension needs a new physical dependency, not more thresholds, larger
amplitudes, optimized filters, or a renamed shock. Laboratory locality and
the ring remain inputs; no gravitational horizon or GR is obtained.

Artifacts:

    python chiral_local_readouts.py --output chiral_local_results.json
    python -m unittest test_chiral_local_readouts -v

Six focused tests pass. The overall research objective remains active.
