# Pair amplitude: self-consistent potential gate

Status: closed diagnostic, not a new mechanism. This calculation blocks the
next naive two-state replacement of the sign bath. It does not rule out
nonequilibrium amplitude dynamics or more complicated pairing phases.

## Assumptions and derivation

Take a clean, separable additional pairing channel b at zero temperature,
with fixed chemical potential and fixed other order parameters. Use a finite
mode regularization with E0_k > 0, real form factors v_k, positive weights w_k,
and attractive coupling g > 0. Fix the convention for the mean-field energy as

    F(b) = b^2/g - sum_k w_k [sqrt(E0_k^2 + b^2 v_k^2) - E0_k].

Weights absorb the mode counting convention. The counterterm b^2/g is part
of the same pairing interaction; it cannot be omitted while treating b as
a dynamical source. Set x=b^2, f(x)=F(sqrt(x)). Direct differentiation gives

    f'(x) = 1/g - (1/2) sum_k w_k v_k^2 / sqrt(E0_k^2+x v_k^2),
    f''(x) = (1/4) sum_k w_k v_k^4 / (E0_k^2+x v_k^2)^(3/2).

If at least one v_k is nonzero, f'' is strictly positive. Therefore the
minimum on x >= 0 is unique: either x=0 or a single x=x*>0. In b coordinates
the latter produces +/-sqrt(x*), NOT two different positive magnitudes.
At the nonzero stationary point,

    F''(b*) = sum_k w_k b*^2 v_k^4 / (E0_k^2+b*^2 v_k^2)^(3/2) > 0.

The sign alternatives in our polar/PdA construction have the same metric
bilinear. They do not repair the distinction between chirality records and
records of different metric magnitudes.

## Exactly evaluable check

One mode with E0=v=w=1 gives

    F(b)=b^2/g - sqrt(1+b^2) + 1.

For g <= 2 the minimum is b=0; for g > 2 it is at
|b|=sqrt(g^2/4-1). At g=4, b*=sqrt(3), F(b*)=-1/4, and
F''(b*)=3/8. Both the derivative criterion and direct substitution agree.
The trial magnitudes b=1 and b=2 have derivatives respectively
1/2-1/sqrt(2)<0 and 1-2/sqrt(5)>0: the force drives them toward
the same positive magnitude, not toward separate stationary alternatives.
No numerical solver or fitted source bias is needed for this check.

## Scope and prior art

This is elementary mean-field gap-equation algebra, independently worked
here as an assumption check, not a novelty claim. It is not a theorem about
all superfluids. Relaxing other order parameters, changing ensembles,
competing pairing channels, or including disorder can change the scalar
potential. Exact nodes require care at x=0. None of these possibilities
licenses inventing a second well without deriving it.

Primary context: [Nakashima and Ikeda, arXiv:2101.10762](https://arxiv.org/html/2101.10762),
Sections III-V, derive a collective Ising field action for the polar-to-PdA
transition with anisotropic disorder. That is not the clean scalar potential
proved above, and not a calculation of public records. The paper's quartic
treatment and dynamical kernel do not supply an arbitrary balanced qubit.

## Decision

Retire affine two-state amplitude sweeps as the immediate extension of
`SHARED_PAIR_BACKREACTION.md`. A valid continuation would evolve amplitude
wavepackets under the microscopic force and consistently derived kinetic
action, or first derive genuinely competing metric-magnitude phases.

Do not integrate out the fermions to obtain a source action and then add
those same fermions again as an independent bath. A partial integration
with retained receiver modes must make the accounting explicit. Neither
that bookkeeping nor ordinary amplitude-mode spectroscopy alone advances
the common-emergence goal. The simple sign/affine bath route is now closed
as the main program, rather than indefinitely enlarged.
