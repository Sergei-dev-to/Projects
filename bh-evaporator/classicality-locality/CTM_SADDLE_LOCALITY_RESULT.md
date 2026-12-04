# Spatial circle data do not by themselves fix local deformation structure

Status: tested classical saddle calculation. No original-priority claim,
selected quantum state, physical signaling experiment, or public records.

FOLLOW-UP: `CTM_SADDLE_SELECTION_RESULT.md` now gives the analytic null
tensor and exact cutoff2 nullity. The leading phase is flat along the family;
the fluctuation Hessian changes rank. This prevents using a naive Gaussian
prefactor ratio as state selection. Its bounded next action supersedes the
older next-step wording below.

## Literature anchor

[Sasakura,2104.11845v1](https://arxiv.org/html/2104.11845), Sections 2-4 and
the start of 5, supplies simultaneous eigenvector/decomposition saddle
equations. Its positive-contour branch has

    P(phi_i,phi_i)=(2k*tilde_phi_i/3)*phi_i,
    Q=sum_i phi_i^tensor3,
    k*|phi_i|^2=3*tilde_phi_i^2.

The paper distinguishes Q-based geometry from earlier P-based continuum
geometry. Its time interpretation from wavefunction phase is qualified,
and the saddle-volume prefactor is left unevaluated. Its SO(N-1)-invariant
P ansatz motivates the explicit branch below. We do not infer a unique
classical history from a phase gradient.

[1506.04872](https://arxiv.org/html/1506.04872) already identifies a
nonlocal cosmological contribution in the formal continuum deformation
algebra. The calculation below tests an explicit Q-geometric saddle; it
does not claim discovery of that general issue.

## Constructed saddle, not dynamical geometry emergence

Let v(theta) be a normalized real truncated Fourier embedding of a circle:
its zeroth component s is constant and positive, and its remaining
components are weighted cos(p theta), sin(p theta), p=1,...,L. Paired equal
weights ensure |v|=1 at every angle. Use positive heat-type weights
exp(-alpha*p^2/L^2), with alpha=.5 in the tests, and form

    Q = average_theta v(theta)^tensor3.

The circle is INPUT to this construction. It is not evidence that a random
tensor evolves into a circle. Even cutoffs L give integer CTM replica count
R=(N+2)(N+3)/4, N=2L+1; equally spaced R samples integrate the cubic Fourier
products exactly. L=1 is only an algebraic control with rounded R.

For Lambda>0, write ell=sqrt(Lambda) and choose

    P_000=a=ell*(3s^2-1)/(2s^3),
    P_0ii=P_i0i=P_ii0=b=ell/(2s), i>0,
    all other entries zero.

Then P(v,v)=ell*v for the entire latitude, including the circle orbit.
With phi_i=R^(-1/3)*v_i, tilde_phi_i=sqrt(k/3)*R^(-1/3), and
Lambda=4k^3/27, all three source saddle equations hold. In the classical
constraint convention used in CTM_MATTER_CLOSURE_RESULT.md, both H and J
vanish. This direct constraint check avoids assuming a Fourier phase-gradient
normalization for the physical momentum operator.

## Persistent remote deformation block

For lapse vectors u,v with u_0=v_0=0, direct matrix multiplication gives

    C(u,v)=[P u,P v]+2 Lambda*(u v^T-v u^T)
          =(b^2+2 Lambda)*(u v^T-v u^T).

The positive cosmological term does not cancel this branch's global wedge.
Use orthonormal zero-mean derivative-heat packets centered at opposite circle
points. Their Fourier coefficients are proportional to p*exp(-p^2/(2L));
the second packet has the additional factor (-1)^p and is orthogonalized.
In the standard Fourier function basis, examine the block of C connecting
arcs of radius pi/4 around the two centers, divided by the full Frobenius
norm of C. The scalar coefficient cancels in this ratio.

| Cutoff L | Packet norm outside its arc | Remote block fraction |
| --- | --- | --- |
| 8 | 0.0190908 | 0.693607 |
| 16 | 0.000204349 | 0.706962 |
| 32 | 1.59065e-8 | 0.707107 |
| 64 | roundoff | 0.707107 |

The limit 1/sqrt(2) follows directly from the two opposite blocks of a wedge
of orthonormal localized vectors. This is not a fixed-cutoff leakage artifact.
It is failure of this unreduced deformation structure to become local in
the circle representation, NOT a measured superluminal signal. Constraints
generate gauge transformations; a detector and relational observables have
not been constructed. Discarding nonlocal gauge generators would require
an explicit reduction rather than identifying this matrix with propagation.

## Alternative saddles and the gauge qualification

For this fixed orbit, any symmetric tensor W satisfying W(v_i,v_i)=0 gives
another saddle P+tW with the SAME Q. It retains the H/J constraints because
the decomposition contracts every W into one of those vanishing products.

The linear saddle-map nullities are 0,1,35 at cutoffs 1,2,4. At cutoff 2,
the nonzero direction changes C. These are numerical SVD ranks with well
resolved nonzero singular values, not a proven formula for arbitrary L.
The sampled equations have enough points to determine their degree-2L
Fourier dependence, so this is not just interpolation on too few points.

We also computed the full H/J infinitesimal gauge action. At the cutoff-2
base saddle, delta Q has rank 14 out of 15 generators; its stabilizer has
zero delta P image to numerical precision. The normalized distance of W
from the fixed-Q gauge tangent is 1, stable for tolerances 1e-8 to 1e-12.
Independent symbolic gradients verify the gauge-vector formula. Thus the
extra direction is not an infinitesimal gauge motion at that point. This
does not establish global gauge inequivalence, a physical inner product,
or observational distinguishability of the full family.

## What changed in the program

The saddle equations permit an explicitly nonlocal branch with spatially
geometric Q. They also leave alternative conjugate data; one must not label
the whole quantum geometric phase nonlocal from this branch alone. Nor can
one infer causal locality from its Q-decomposition alone.

NEXT: derive the cutoff-2 null direction analytically and audit whether any
state-selection information in the source distinguishes these conjugate
saddles. Only then extend to a higher-cutoff locality test over the whole
saddle family. Do not minimize the response of one chosen pair and call it
locality. A useful positive result must survive a complete set of localized
probe pairs and a controlled change in cutoff. A physical record calculation
still requires the unitary relational matter sector missing in the prior test.

This remains a test of a candidate realization, not the requested common
mechanism itself. The broader objective and novelty requirement remain unmet.

## Reproduction

    python ctm_saddle_locality.py
    python -m unittest test_ctm_saddle_locality

Nine tests cover orbit and full constraints, cosmological normalization,
the wedge identity, localized packet sequence, alternative saddles,
gauge vectors and the local gauge qualification. 59 combined focused tests
passed in 3.012s. Full historical suite not rerun.
