# G0: acoustic geometry, thermal records, and a rejected pair extrapolation

Date: 2026-09-06. Status: primary-source audit and known conditional controls.
No original common-origin mechanism has been established. The useful decision
is that a tempting scale-separation obstruction does NOT follow from an
isolated Landau-pair calculation. Do not develop it into a no-record theorem.

## 1. What the fluid literature actually supplies

Keser and Galitski, [1612.08980v3](https://arxiv.org/html/1612.08980), sections
II-V, start with a bosonic field and density/phase variables. A quadratic
phonon expansion gives an acoustic propagation kernel; the same phonons
contribute response and noise to the background. The background-field,
one-loop treatment does not by itself calculate redundant records of two
quantum flow alternatives. Its auxiliary stochastic field is derived from
unitary dynamics, not a fundamental collapse postulate. Their equilibrium
fluctuation-dissipation relation assumes a suitable stationary thermal state
and a globally timelike Killing vector. Do not carry that assumption across
a transonic horizon without checking it. The microscopic measure has a
preferred-frame contribution, and the laboratory space is supplied.

Ciliberto et al., [2509.08706](https://arxiv.org/html/2509.08706), sections
I, III.4, IV and Appendix A, calculate backreaction on stationary analogue
flows. Their waterfall and delta-barrier profiles use external potentials;
translating the potential is not automatically a quantum alternative of the
same Hamiltonian. Their mean-field/fluctuation split also does not supply a
superposition of backgrounds with fragment-resolved records. This is a
backreaction lead, not permission to freeze the flow in a record calculation.

For our proposed application the relevant hierarchy is

    q_background << k_probe << 1/xi,
    xi = hbar/(m c).

The right inequality controls dispersive corrections. The left makes a
slow background an effective geometry for the probe. Neither inequality
proves classicality, supplies a record receiver, or derives GR.

## 2. Why a thermal phonon argument looked promising

In the hydrodynamic variables, a useful starting Hamiltonian is

    H = integral [rho*(grad theta)^2/2 + e(rho)
                  + hbar^2*(grad rho)^2/(8*m^2*rho)].

Density and velocity variations change the quadratic propagation of the
other fluctuations. This gives a physical connection between a background
alternative and its possible record carriers. It is better motivated than
attaching an unrelated dephasing meter to a prescribed graph.

Pitaevskii and Stringari, [cond-mat/9708104](https://arxiv.org/html/cond-mat/9708104),
derive the three-phonon channels relevant to damping. A soft phonon can
scatter a thermally present phonon into a neighboring-energy mode (Landau
channel). Vacuum decay into two phonons instead requires their energies to
sum to the soft mode's energy (Beliaev channel). For monotone dispersion,
one soft phonon cannot spontaneously emit much higher-energy geometric-optics
probes. This does not exclude soft daughter records, virtual dressing,
off-resonant finite-time processes, or externally prepared probes.

Thermal decoherence need not produce readable records. This is already
explicit in Zwolak, Quan and Zurek,
[0904.0418](https://arxiv.org/html/0904.0418), including the dependence on
the mixed environment's initial entropy. Lee and Korbicz,
[2304.12222](https://arxiv.org/html/2304.12222), sections II-IV, distinguish
noise and information kernels in a recoil-less treatment. Their thermal
kernel ratio contains tanh(beta*hbar*omega/2)^2. This distinction is prior
physics, not a new horizon principle. Their neglected recoil must not be
silently imported into a fully unitary-fluid claim.

## 3. Exact isolated-pair control

Set hbar=1 in this section. Let two thermal oscillators have energies
omega_l and omega_h=omega_l+Omega, and occupation parameters

    r_l = exp(-beta*omega_l), r_h = exp(-beta*omega_h),
    n_j = r_j/(1-r_j), rho = tau_l tensor tau_h.

Define X=b_h^dagger*b_l+b_l^dagger*b_h and two opposite branch rotations
U_s=exp(-i*s*theta*X). These are conditional unitaries, not yet a quantized
background. A Fock trace and thermal-energy difference give

    visibility = Tr[rho exp(-2i theta X)]
               = (1-r_l)(1-r_h)
                 / [1-(r_l+r_h) cos(2 theta)+r_l*r_h],

    D(rho_+ || rho_-) = beta*Omega*(n_l-n_h)*sin(2 theta)^2.

The second identity follows because both branches have the same entropy;
relative entropy equals beta times the bath energy increase under the
relative rotation. Natural logarithms are used throughout.

For M independent identical pairs the visibility is raised to M and D is
multiplied by M. With delta=beta*Omega small and beta*omega_l fixed,

    D = M*delta^2*n_l*(n_l+1)*sin(2 theta)^2 + O(M*delta^3).

Pinsker gives trace distance <= sqrt(D/2), including any restriction of
this bath. At beta*omega_l=1, delta=.01, theta=pi/4, M=10:

    log visibility = -10.37317446,
    D = .000910811239,
    trace distance <= .0213402348.

At exactly zero gap the pair states are identical even though visibility
can be small. A purification of the thermal input changes which joint
algebra carries information; the statement is about the specified bath,
not absence of information from the globally pure state.

This calculation is verified by independent, total-occupation-conserving
Fock blocks. It reproduces known mixed-environment behavior.

## 4. The extrapolation fails for coherent frequency ladders

The step that would have been wrong is treating an entire fluid as disjoint
pairs at all relevant times. One phonon can undergo repeated energy shifts.
Moreover the matrix element grows with the probe frequency. Small energy
transfer per elementary event does not bound the accumulated signal.

A particularly simple check has bosonic modes n=1,2,... and

    H0 = Omega*L0, L0 = sum_n n*b_n^dagger*b_n,
    Aplus = sum_n sqrt(n*(n+1))*b_(n+1)^dagger*b_n,
    Aminus = Aplus^dagger, K = Aplus+Aminus.

The operators satisfy [L0,Aplus]=Aplus and [Aminus,Aplus]=2*L0. The omitted
scalar zero mode is fixed. The positive-frequency oscillator representation
is the familiar chiral-boson global conformal algebra.

For rho0 proportional to exp(-delta*L0) and U_s=exp(-i*s*theta*K),

    D(rho_+ || rho_-) = delta*<L0>*(cosh(4 theta)-1),
    <L0> = sum_(n>=1) n/(exp(delta*n)-1).

This follows directly by adjoint action on L0, followed by the same thermal
energy identity as above. In the small-gap limit,

    delta*<L0> = pi^2/(6*delta) - 1/2 + O(delta).

Consequently D grows like 1/delta at FIXED theta. It does not have the
isolated-pair upper bound with a bounded angle per elementary link.

A prescribed traveling modulation illustrates the time scaling:

    H_s(t) = Omega*L0 + s*epsilon*Omega/2
             * [exp(-i Omega t)*Aplus + exp(i Omega t)*Aminus].

Its interaction-picture angle is theta=epsilon*Omega*t/2. The associated
chiral velocity modulation is proportional to
1+s*epsilon*cos(q*x-Omega*t). At a fixed acoustic-time fraction Omega*t,
theta is fixed, while the elementary coupling near n~1/delta is theta*n.
One cannot both take that long-time limit and assume bounded, independent
pair rotations. At fixed laboratory t as Omega decreases, theta decreases;
these are different limits.

The deformation and thermal relative-entropy calculation have direct
precedent in de Boer et al.,
[2306.00099v2](https://arxiv.org/html/2306.00099), especially sections 3.1
and 4.1. The paper treats driven conformal states and their information
geometry. Our calculation is a specialization/control, not a new information
metric. The drive here is prescribed; neither its quantum recoil nor a
self-generated acoustic background has been derived.

## 5. Actual measurement control, not just a large D

A large relative entropy alone does not prove small single-shot error.
For an output band F, joint heterodyne has zero-mean complex Gaussian
distributions with covariances

    C_s = I_F + [V_s N V_s^dagger]_F,
    N_nn = 1/(exp(delta*n)-1).

For this real ladder generator C_-=C_+^*. The classical Bhattacharyya
coefficient and an achievable equal-prior error bound are

    B_F = sqrt(det(C_+)*det(C_-)) / det((C_++C_-)/2),
    error_heterodyne <= B_F/2.

No Gaussian approximation to a non-Gaussian state is made: these conditional
passive-boson states are exactly Gaussian. Heterodyne assumes a phase reference
and joint access to the stated frequency band. It is not a model of spatially
separated observers. Individual frequency modes have identical states in the
two branches; the useful signal is in inter-mode correlations.

For theta=.15 and 0.5 <= delta*n <= 2, numerical results are:

| delta | Modes in band | log B_F | Achievable error upper bound |
| --- | ---: | ---: | ---: |
| .1 | 16 | -.0920853 | .456014 |
| .05 | 31 | -.1839995 | .415968 |
| .025 | 61 | -.3678341 | .346116 |
| .0125 | 121 | -.7355063 | .239631 |
| .00625 | 241 | -1.4708520 | .114865 |

The band is parametrically at k/q >> 1 as delta decreases. These finite
results show that the declared collective measurement becomes more useful,
not less, along this sequence. They do not establish spatial redundancy or
prove an asymptotic error exponent. For theta=.15 the infinite-ladder D at
delta=.2,.1,.05 is 1.43420321, 2.95882072, 6.00921489.

The upper mode cutoff matters more after the boost than the initial thermal
tail suggests. A test at cutoff 24/delta missed its requested 2e-6 relative
tolerance by a factor of about 1.8. Raising to 32/delta resolves it. This was
a cutoff error, not a change to the analytic result. Band readout is checked
independently under cutoff doubling and by real Gaussian quadrature.

## 6. Decision and next physical gate

Retain the pair and ladder as controls. Reject the proposed inference
"geometric-optics scale separation inevitably makes thermal phonons unable
to record their background." No further parameter sweep is warranted for
these already understood conditional models.

The remaining question is physical, not an improved discrimination formula:
can the coherent ladder arise from the SAME fluid's quantum long mode while
that mode remains a controlled, recoil-sensitive acoustic background?

Before claiming this, derive the cubic density/velocity Hamiltonian, keep
the background's second harmonic and bath feedback, and define fragments
that do not directly contain the prepared long-wave label. A scalar
expectation-value flow with an externally prescribed drive does not pass.

One possible calculational route is nonlinear one-dimensional hydrodynamics
and its free-fermion representation. That may allow exact unitary evolution
instead of a fixed classical pump. It is only a lead until the subsystem
algebra and initial state are checked. In particular, reading the initial
slow density wave in several places is NOT independent production of
environmental records. Laboratory locality remains an input in any such
fluid analogue; no GR or universal classicality scale follows.

Verification: `python -m unittest test_phonon_record_gate -v` (nine tests);
`python -m unittest discover -q` (228 tests, 19.277 seconds).
