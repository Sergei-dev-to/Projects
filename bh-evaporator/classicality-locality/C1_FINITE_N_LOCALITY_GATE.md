# Does emergent locality remain controlled during record formation?

Date: 2026-09-07. Next physical gate; no novelty established.

Executed: `C1_GAP_RECORD_RESULT.md` gives two initially uninformative spatial
receivers with a full-Hamiltonian joint sign-error bound below .000969 at
N262144, and a sufficient growing-amplitude joint limit. This is controlled
compatibility, not a common transition. Follow-up
`C1_GAP_EXACT_RESPONSE_RESULT.md` now computes exact response and dephasing:
strong-pulse records coexist with early signals outside the low-energy
cone. Native excited-fermion counts expose an additional interpretation
limit. Next check the physical gap/fermion operator map, not more sweeps.

The original goal needs a common physical mechanism, not two phenomena
present in a chosen representation. The single-pass scattering calculation
does not provide that mechanism. A finite-N operator construction permits
a different test without inventing a record Hamiltonian.

## Primary construction

[Mandal and Mohan, 2406.07629v2](https://arxiv.org/html/2406.07629),
introduction, Hamiltonian subsection2.1.1, Section3.1, and AppendixD read.
It maps fixed-N fermions exactly to N gap bosons. Its spatial lattice
variables are exact, but its local Hamiltonian is a low-energy
approximation to a generally nonlocal exact Hamiltonian. The stated
regime uses low mode numbers and O(1) occupations. AppendixD matches
selected local-operator matrix elements on four low-lying states; it is
not a uniform theorem for growing excitation sectors. This is explicit
prior art for finite-N emergent locality, not our discovery.

## What to test

Start from the exact fermion spectrum and the exact gap map, not a
postulated source-probe coupling. For a hard box, define occupation gaps
r_k, R_k=sum_(i>=k)r_i, and alpha=(hbar*pi/L)^2. The exact energy is

    H = alpha/2 * sum_k (R_k+N-k+1)^2.

Derive all interactions from this expression. The familiar local leading
term is alpha*N*sum_k k*r_k. The correction is diagonal in occupations,
so conditional phase shifts exist, but a record in normal modes is not
automatically a record in separated spatial lattice regions.

1. Verify the exact gap energies against fermion fillings, then check a
   controlled growing-excitation sector rather than only O(1) states.
2. Specify source alternatives and initially uninformative receivers in
   the published lattice algebra. Evolve with the FULL exact Hamiltonian.
3. Compare local record error and persistence with the validity of the
   local propagation approximation over the SAME observation time.
4. If only generic cross-Kerr copying or coherent-state concentration
   results, close this route. Those effects alone do not generate geometry.

The possible useful connection is between the approximation that makes
propagation local and the dynamics that distributes persistent information.
Do they constrain one another, or remain parametrically independent?
This must be answered in the operator/state calculation, not by comparing
two unrelated thresholds. A positive compatibility window would still
fall short of the original common-formation aspiration.

## Source algebra cautions

Direct expansion of the exact square gives the correction

    alpha/2 * sum_k [R_k^2-2*(k-1)*R_k].

The arXiv HTML and PDF Eq35 instead display -k*(k-1)*R_k. They disagree
for general gaps: at N3,r3=1, the exact square gives excitation7.5*alpha,
whereas the displayed decomposition gives6.5*alpha. Check the journal
version and rederive from the exact spectrum before using the expanded
formula. This is an algebraic consistency issue, not new physics.
Update: the downloaded journal PDF Eq(2.22) has the same discrepancy;
the corrected expansion is verified against exact fermion fillings.

Some coefficients in AppendixD's particular local-polynomial ansatz
have denominators vanishing as omega2 approaches2*omega1. The lattice
frequencies approach that relation at large N. This does not by itself
prove a locality obstruction: a different operator basis or a removable
combination may resolve it. Any argument from that example needs an
actual matrix-element and norm check on increasing sectors. Do not turn
it into a generic factorization-ambiguity exercise already covered by
`RECORD_ORBIT_AMBIGUITY_GATE.md`.
