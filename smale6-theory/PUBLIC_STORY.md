# What a Failed AI Search Found in Smale's Sixth Problem

Smale's sixth problem asks whether one fixed set of positive masses can admit
infinitely many gravitationally balanced shapes. In two rounds of work about a
month apart, I used Codex to search for such a family and Claude to audit the
result. The search did not find a counterexample. It produced a candidate
obstruction: after scale is fixed and collisions are excluded, any infinite
family would contain a continuously varying subfamily whose labeled squared
distances trace an algebraic curve of degree divisible by four and at least
eight. At the minimum allowed degree, resolving the curve's singularities gives
a rational or elliptic curve. The divisibility condition remains nontrivial no
matter how many independent distance coordinates the curve uses; in a large
enough span, standard geometry already gives the lower bound. The literature
audit found that an existing theorem supplied the main algebraic input, that a
known negative-mass example reaches degree one, and that the closest recent
comparison is another AI-assisted working paper. Claude's reviews caught two
missing final checks, and some recommendations in those reviews also needed
correction. The first round ended under a fixed stopping rule; I later reopened
a narrower second round without that rule. No human specialist has reviewed the
proof.

A central configuration is a shape in which gravity pulls every body toward the
center of mass in exact proportion to its distance from that center. These
shapes generate rigidly rotating solutions in the plane and, more generally,
solutions that expand or contract without changing shape. Smale asked whether
fixing the positive masses leaves only finitely many possibilities, once
rotations and changes of scale are ignored. The question is settled for some
small systems and for generic choices of masses in broader settings, but not in
full generality.

The search described each shape by the distances between every labeled pair of
bodies. Any infinite fixed-mass collection would contain a continuous arc of
shapes. After the scale is fixed, the squared distances along that arc have an
algebraic curve as their closure. The degree of this curve is a standard measure
of complexity: roughly, it counts how many times a generic linear slice meets
the curve.

Two physical quantities control this curve. Fixing the scale fixes the moment of
inertia. The Newtonian potential is also constant along a family of central
configurations of that size. But in squared-distance coordinates the potential
contains square roots. Ordinarily, those roots might require a branched cover,
potentially with many sheets, over the first curve.

Positivity prevents that extra layer. Algebra separates the square roots into
independent types, and positive coefficients prevent the terms of any nontrivial
type from cancelling. Once singular points are resolved, every ordinary
distance is therefore a rational function on the same curve. Passing from
ordinary distances to squared distances doubles the degree in this full labeled
setting, where a generic point on either curve determines a unique point on the
other. Fixed inertia forces the ordinary-distance degree to be even, while the
behavior at complex poles rules out degree two. The squared-distance degree must
therefore be divisible by four and no smaller than eight.

At degree eight, the ordinary distances trace a curve of degree four. Classical
geometry then allows two possibilities for the resolved curve. It can be
rational, meaning that one algebraic parameter describes it, or it can be
elliptic, with complex points that form a torus. The first possible
counterexample remains, now as a concrete problem about low-complexity curves.

The number eight needs context. If the distance curve's projective span has
dimension at least eight, standard geometry already forces degree eight or more.
Divisibility by four is the part that adds information in every case. The theorem
also proves no new instance of finiteness. No positive-mass continuum is known,
so it constrains an object that may not exist.

A construction by Gareth Roberts tests the sign condition sharply. His
five-body continuum uses one negative mass, and its complete squared-distance
image is a projective line, of degree one. With positivity removed, the simplest
possible curve actually occurs.

The prior-art search narrowed the claim. Carr and O'Sullivan had already proved
the radical-independence theorem that supplies the main algebraic input. What
may be new is applying it to a moving physical configuration, using positive
masses to prevent cancellation, and then deriving the degree restriction from
fixed inertia and complex poles. The closest recent comparison found in the
bounded audit is an [unrefereed working paper by Tamás
Nagy](https://thalens.org/papers/phy_smale6/). It gives a conditional route
toward finiteness and identifies several unresolved analytic steps. It does not
state the global distance splitting or degree restriction described here.

The result emerged in two rounds separated by about a month. Before the final
pass of the first round, I fixed four conditions for keeping any result: a
complete proof, a resolved hostile review, no equivalent theorem in a bounded
literature search, and a conservative novelty claim. That round closed the
counterexample search. The second round began when I asked about the minimum
degree and the six-body problem. It sharpened the theorem but did not inherit the
original stopping rule. I therefore record the rounds separately.

Claude supplied a cross-model review. It found that the draft had extended the
Roberts construction to related force laws without doing the force calculation.
It also found that the draft had assigned a sign pattern to a quadratic surface
without excluding another pattern that would invalidate the next argument. In
both cases the expected conclusion was correct, but the last check was absent.
Two recommendations in the reviews were themselves incomplete: a proposed
bound was valid but could not replace the stronger bound in small dimensions,
and a publication date depended on whether online or print publication was
being cited.

The errors caught so far share a pattern. Once a plausible conclusion appeared,
the workflow sometimes failed to verify its final side condition. A second
model added another fallible check, not independent validation. I set the scope,
resolved disagreements, and control release. Nagy's paper also discloses AI use
in drafting, literature search, symbolic checks, and coding, so part of the
novelty audit compares two AI-assisted projects rather than AI work with an
entirely human baseline.

The [repository](README.md) contains the manuscript, code, stopping decision,
hostile review, prior-art matrix, and model audits. The theorem should be read as
an AI-assisted candidate result with its correction record attached, not as a
settled advance on Smale's problem.
