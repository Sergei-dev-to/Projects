# Protected dynamics versus conditional information

Date: 2026-09-06. A9: known-model audit, no novelty claim.

## Complete toy Hamiltonian

Use the supersymmetric flat-valley model in the Spectrum chapter of
[Nicolai and Helling, hep-th/9809103](https://arxiv.org/html/hep-th/9809103),
with our normalization H=Q^2/2 and adjustable M,g:

    Q = sigma_x*p_r/sqrt(M) + sigma_y*p_y + sigma_z*g*r*y
    H = p_r^2/(2M) + p_y^2/2 + g^2*r^2*y^2/2
        + g*r*sigma_x/2 - g*y*sigma_y/(2*sqrt(M)).

The full coordinates are on R^2; r>0 denotes one asymptotic valley, not an
imposed boundary. The mixed spin term follows from Q^2. Dropping it while
subtracting bosonic zero-point energy would not be this complete model.
The source gives the classical confinement/continuous-supersymmetric-spectrum
contrast; that contrast is not a new result of this program.

At fixed positive r the leading fast state is the oscillator vacuum of
frequency omega=g*r times the sigma_x=-1 spin state. Its bosonic and spin
zero-point energies cancel. Its conditional quantum Fisher information is
nevertheless 1/(2*r^2). A momentum measurement already attains this leading
information: p_y is Gaussian with variance omega/2. This is one conditional
readout, not public redundancy or the formation of spacetime.

## The geometric scalar also cancels at leading order

The changing normalized oscillator vacuum gives a Born-Huang term

    V_BH = +1/(16*M*r^2).

The required mixed-spin interaction connects |0,-> to |1,+>, separated by
energy 2*omega. Second-order perturbation theory gives

    delta_E = -g^2*<0|y^2|0>/(8*M*omega)
            = -1/(16*M*r^2).

Their sum vanishes at this order although conditional information remains
positive. The numerical fast eigenvalue is negative at this order; this is
not a negative spectrum for H=Q^2/2, because the clamped fast operator omits
radial kinetic energy. Higher-order terms and velocity-dependent response
are not calculated here, so do not promote this cancellation into an exact
free Hamiltonian at all orders.

Four tests verify the expanded supercharge square away from Fock truncation
edges, the two scalar terms and their cancellation, cutoff convergence, and
the classical Fisher information of the momentum readout.

## What maximal supersymmetry says separately

[Paban, Sethi and Stern, hep-th/9805018](https://arxiv.org/pdf/hep-th/9805018),
section 2.1, derives a flat order-v^2 metric for the specified sixteen-
supercharge, Spin(9)-invariant low-energy system. Its field content matters;
the paper explicitly distinguishes other supersymmetric sigma models. Thus
bosonic induced-inertia terms cannot simply be carried into that complete
effective action. This is a literature result, not numerically verified here.
It is distinct from the smaller toy model's scalar cancellation.

No full BFSS gauge-invariant information metric has been computed in this
step. Positive Gaussian conditional information is not by itself a proof
about an exact physical BFSS subsystem decomposition.

## Research decision

The A8 vacuum-force obstruction has a genuine symmetry-based escape, but
symmetry can remove geometric response terms without removing conditional
distinguishability. These observables are not interchangeable. This alone
neither establishes nor refutes a common origin of classicality and geometry.

The operational question becomes record EXPORT: can an independent meter
retain information after it stops interacting, and what does producing it do
to the moving coordinate? The [first export control](VALLEY_RECORD_EXPORT.md)
already rules out an unavoidable persistent-fast-excitation claim. It also
identifies direct prior work, so its basic mechanism is not a novelty candidate.

    python -m unittest test_supersymmetric_valley -v
