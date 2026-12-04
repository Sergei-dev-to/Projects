# Does the long-range condensate phase carry a mass source?

Date: 2026-09-07. Completed source gate, not a common-emergence mechanism.

## Primary proposal and audit status

Sindoni [1011.4411v1](https://arxiv.org/html/1011.4411), VII.2-VII.3,
identifies a common phase potential and projects the imaginary fluctuation
source onto it. Its equation 142 has a conjugation-sign inconsistency.
The [published version](https://pure.mpg.de/rest/items/item_559584/component/file_743630/content),
PRD 83, 024022, page 15, retains that entry and the source prescription.
Downloaded published PDF and checked extracted equations 142, 147-149;
the preprint equation had already been visually checked (see previous note).
The following calculation uses the Hermitian microscopic dynamics, NOT
that inconsistent matrix. A typo alone is not our physical conclusion.

The author's [2012 overview](https://arxiv.org/html/1110.0686), section 5.3,
repeats the long-range/equivalence interpretation; it does not supply a
different source calculation there. Targeted searches have not located
a correction. This is not an exhaustive citation audit or a priority claim.

## Independent reconstruction

Normal-ordered Hamiltonian, with hbar=m_atom=1:

```
H = integral [sum_A (|grad Psi_A|^2/2 - mu Psi_A^dag Psi_A
                    + kappa Psi_A^dag^2 Psi_A^2/2)
              + sigma sum_A<B Psi_A^dag Psi_A Psi_B^dag Psi_B
              - lambda sum_A<B (Psi_A^dag Psi_B + Psi_B^dag Psi_A)].
```

This supplied laboratory-space Hamiltonian has total U(1) and permutation
symmetry. The homogeneous solution is psi_A=sqrt(n)*exp(i*theta), with
n=[mu+(Nc-1)*lambda]/[kappa+(Nc-1)*sigma]. The physical bosonic dynamical
matrix is K=[[A,B],[-B*, -A*]], not an ordinary Hermitian matrix.
For real homogeneous background, using Ones for the all-ones matrix:

```
A = [k^2/2-mu+2*kappa*n+(Nc-2)*sigma*n+lambda]*I
    + (sigma*n-lambda)*Ones
B = (kappa-sigma)*n*I + sigma*n*Ones.
```

Common phase changes B to exp(2i*theta)*B. With Z=diag(I,-I),
K^dag Z=ZK and K(theta)=Q K(0) Q^dag, Q=diag(exp(i theta)I,exp(-i theta)I).
These identities and the full color spectrum pass numerical tests.

For the monometric choice sigma*n=lambda, the massive color multiplet has
a=k^2/2+mu+(Nc-1)*lambda and b=mu-lambda. Its energy and real coefficients:

```
E=sqrt(a^2-b^2), u^2-v^2=1, u^2+v^2=a/E, 2*u*v=-b/E.
```

The singlet instead has b=mu+(Nc-1)*lambda and is gapless. Our massive
oscillator tests do not try to normalize the singular singlet zero mode.

## Occupation-dependent backreaction, not just a spectral gap

Expand Psi_A=psi_A+chi_A. Define n_AB=<chi_A^dag chi_B> and
m_AB=<chi_A chi_B>. Direct expansion of the cubic Heisenberg equation gives

```
Sigma_A = kappa*(2*psi_A*n_AA + psi_A^*m_AA)
          + sigma*sum_B!=A (psi_A*n_BB + psi_B^*m_BA + psi_B*n_BA).
```

Use the occupation contrast relative to the quasiparticle vacuum, avoiding
UV-sensitive absolute depletion. In one real normalized massive color
mode r, sum r_A=0, sum r_A^2=1, a stationary quasiparticle number N gives

```
Delta n_AB = r_A*r_B*(u^2+v^2)*N*f(x)^2
Delta m_AB = r_A*r_B*2*u*v*N*f(x)^2.
```

Both are real. Thus Im(Sigma_A)=0 for EVERY color. The common real source is

```
mean_A Delta Sigma_A = sqrt(n)/Nc *
 [(2*kappa+(Nc-2)*sigma)*(u^2+v^2)+(kappa-sigma)*2*u*v]*N*f(x)^2.
```

For Nc=3, mu=kappa=n=1, lambda=sigma=.2, k=0, N=1, f=1:

| Quantity | Value |
| --- | ---: |
| Massive rest energy | 1.148912529308 |
| Common density-direction source | 0.707915800887 |
| Common phase-direction source | 0 |
| Direct operator/covariance discrepancy | 3.33e-16 |

The independent check constructs chi_A=r_A*(u*b+v*b^dag) in a finite
quasiparticle Fock space and evaluates the actual normal-ordered cubic
operator in |1> minus |0>. Cutoffs 8/9 keep all used paths away from the
truncated commutator. Other unoccupied modes cancel in this occupation
contrast. This is not a complete atomic CCR simulation: projected chi_A
alone are not independent full atomic fields. Cubic and linear fluctuation
moments vanish in the states tested, so the covariance expansion is exact
for this projected occupation contrast.

The tests also use f=cos(k*x), a real standing mode on a compatible periodic
box. It is stationary in the quadratic theory and spatially inhomogeneous.
It is NOT a localized self-bound body. Profiles in the tests have an
arbitrary fixed mode normalization; only their f^2 scaling is used.

Rephasing the condensate and fluctuations transforms Sigma by exp(i*theta).
The physical phase projection Im(exp(-i*theta)*Sigma) remains zero. We have
not assumed an externally measurable absolute condensate phase.

## A positive control: phase-sensitive pairs

In the quasiparticle state (|0>+i|2>)/sqrt(2), the imaginary anomalous
covariance is nonzero. At the same parameters its common phase source is
0.188561808316. Under the free quasiparticle Hamiltonian it oscillates as
cos(2*E*t), averaging to zero over a period. Direct cubic and covariance
calculations agree throughout the period. The claim is NOT that the phase
has no possible source, but that stationary populations have no proposed
Newtonian mass source in this approximation.

## Response and range

For a real positive-energy eigenvector w=(u,v), the left Nambu eigenvector
is w^dag Z=(u,-v). The phase derivative is dK/dtheta=2*i*b*[[0,1],[1,0]],
and w^dag Z*(dK/dtheta)*w=0. No uniform-phase rest-energy shift occurs.
A constant Newtonian potential also has clock-calibration freedom, so this
test alone is NOT a no-go against a gravitational interpretation.

Spatial phase gradients can produce physical superflow and Doppler shifts;
we have not excluded acoustic shift geometry or current interactions.
For a uniform flow at fixed density, the kinetic term and background GP
condition give E_flow(p)=v_s*p+E_0(p). This couples linearly to momentum,
not to a quasiparticle at rest. No spatial-flow numerical simulation was
performed in this gate.

The static singlet operators at this order are A-B=-Laplacian/2 for phase
and A+B=-Laplacian/2+2[mu+(Nc-1)*lambda] for amplitude. The nonzero density
source therefore drives a screened amplitude response, with length
1/sqrt(4[mu+(Nc-1)*lambda]) in these units. The gapless phase and sourced
amplitude do not become the same channel by calling both gravitational.

## Outcome and continuation

This fails the proposed common-phase Newtonian source gate for ordinary
stationary massive populations, even after repairing the printed matrix.
It does not rule out nonlinear, boundary-driven, time-dependent, bound-state,
or different condensate models. It establishes no universal no-go and no
classical-record mechanism. The source identity is elementary; its use as
an explicit audit of this proposal is potentially useful, not yet original
research priority. Do not inflate eight tests into eight physical results.

Next check the amplitude-based relativistic model 1407.7896: does its
condensate background solve the actual finite-density dynamics, and does
the geometric trace equation yield an operationally sourced response?
This is a possible evasion, not a reason to keep sweeping the phase model.
Even a successful analogue would still assume spacetime and would not
establish the user's desired common origin of records and geometry.

Reproduce: `python bec_phase_source_gate.py` and
`python -m unittest test_bec_phase_source_gate -v` (eight tests pass).
