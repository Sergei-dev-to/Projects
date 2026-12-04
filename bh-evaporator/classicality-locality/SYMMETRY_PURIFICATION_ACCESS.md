# Charge fluctuations are not necessarily accessible symmetry breaking

Date: 2026-09-07. Operational qualification of a proposed micro/macro bridge.
No claim of a new general metrological theorem or a gravity mechanism.

## Source audit

[Nakata, Wakakuwa and Koashi,2007.00895v8](https://arxiv.org/html/2007.00895)
was read at Sections2,4.3,5.1,6.1.3,6.2 and the conclusion. Its random
unitaries preserve charge sectors. The calculated observables are recovery
errors, leakage delay and an information remnant; "Kerr" denotes the spin
model analogy, not a derived Kerr metric. Its thermodynamic interpretation
does not supply a retarded geometric response.

Section6.2 defines zeta using a fixed purification and rotates only the
remaining-system factor. Equations148-153 give zeta=2 Var(Q). That equation
is correct. Interpreting it as operational symmetry breaking of the mixed
remaining system, without access to its purifier, needs qualification.
Our result below concerns that interpretation, not the partial-decoupling
theorem or its recovery-error calculations. The published claim has not
been audited for priority of this particular qualification.

## Exact distinction

For a mixed state rho and specified generator Q, compare

    zeta_pur = -d^2/dtheta^2 |Tr(rho exp(-i theta Q))|^2 at theta=0
             = 2 Var_rho(Q),

    F_local = F_Q[rho, Q]
            = 2 sum_ij (lambda_i-lambda_j)^2/(lambda_i+lambda_j)
                       * |<i|Q|j>|^2.

Terms with zero denominator are omitted. The second quantity concerns
the actual family exp(-i theta Q) rho exp(i theta Q), with all measurements
confined to the indicated system. It vanishes whenever [rho,Q]=0.
The first measures the response of a particular purification with its
other factor held fixed. Full coherent joint access can attain QFI
F_pur=4 Var(Q)=2 zeta_pur, but local access need not attain any of it.

For n maximally mixed spins and Q=sum_i |1><1|_i,

    zeta_pur=n/2,     F_local=0.

For the symmetric mixture of all-zero and all-one strings,

    zeta_pur=n^2/2,   F_local=0.

No large-n threshold changes the exact local invariance. Conversely, a
charge-superposed pure state can attain F_local=4 Var(Q). Charge variance
alone does not distinguish these physically different access situations.

This issue occurs inside the source's allowed setup. If

    [rho_A,Q_A]=[rho_B,Q_B]=0,
    [U,Q_A+Q_B]=0,

then the evolved state remains invariant under the total charge rotation.
Tracing any tensor subset preserves invariance under its additive local
charge. Its F_local stays zero, even when its charge variance is positive.
In particular, a maximally mixed input A and a fixed-charge pure B obey
these conditions. Symmetric evolution cannot turn that unconditional
remaining density matrix into a locally asymmetric state.

That does NOT exclude relational symmetry breaking, conditioned states,
joint phase measurements with radiation, or spontaneous symmetry breaking
in a separately specified thermodynamic-limit construction. Those require
their own access algebra, symmetry action, and limiting prescription.

## Charge records quantify an access loss

Let |Psi>_SE be pure, theta act only through Q_S, and E be excluded from
the observer's accessible system S. S may itself include other memories.
For any Hermitian estimator h_E, the purification family

    exp(-i theta Q_S) exp(+i theta h_E)|Psi>

has the same S marginal as the physical phase-encoded state. Monotonicity
under tracing E and the pure-state QFI formula therefore imply

    F_Q(rho_S,Q_S) <= 4 Var_Psi(Q_S-h_E).

For a specified projective readout x on E, choose h_E=sum_x qhat(x) P_x
with qhat(x)=E[Q|x]. Joint Q and x measurement statistics are well-defined
because the observables act on different factors. The residual mean is
zero, yielding the computable bound

    F_Q(rho_S,Q_S) <= 4 E[(Q-qhat(x))^2].

If Q lies in a finite spectral range of width W, and a decoder reports its
exact eigenvalue except with probability e, the same argument using that
decoder gives F_Q<=4 W^2 e. Degenerate charges cause no difficulty. This
finite-range corollary is not a dimension-free statement for unbounded Q.

A perfect excluded charge record forces zero remaining phase sensitivity.
An imperfect record gives a continuous bound. Multiple copies are not
needed for the inequality, but redundant copies ensure that many proper
accessible regions leave at least one useful record outside. This is a
public/private-access statement under globally unitary dynamics.

Crucially, it concerns records of Q, not records of its conjugate phase.
Public records of clock readings or orientations are a different task.
It would be incorrect to conclude that all classical records destroy
clocks, reference frames, or classical geometric observables.

## Prior art, verification, and research consequence

[Yu,1302.5311](https://arxiv.org/html/1302.5311), equations1-4 and proof,
already distinguishes variance from mixed-state QFI through the convex
roof. [Escher et al.,1207.3307v2](https://arxiv.org/html/1207.3307), equations3-11,
provides the stronger optimization over environment generators; the
estimator bound above is a restricted choice in that established method.
Neither formula is claimed as new. This source-specific access audit
prevents us from promoting purification response to public classicality.

Seven new tests independently check mixed-state scaling, coherent versus
copied purification, explicit charge-conserving unitary evolution, finite
phase rotations, generic pure-state estimator bounds and imperfect records.
With observer-reference, public-cut and existing SYK QFI tests:29 pass/0.274s.
Full suite not rerun.

The symmetry-preserving recovery route is CLOSED as a common-origin model:
it supplies neither spacetime dynamics nor public reference-frame formation.
It remains a useful constraint, not a refutation of the original aspiration.
Next: `HIGHER_FORM_RECORD_GATE.md`, where the symmetry order parameter is
actually tied to bulk contractibility and semiclassical correlators.
