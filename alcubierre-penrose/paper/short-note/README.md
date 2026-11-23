# Short note

The [composition and style checklist](../../notes/paper_style_reference.md)
records the criteria used to review this draft and the agreed revisions
from the 17 November 2026 review.

`main.tex` is a draft of *The Alcubierre Diamond Chain: How Far Can You Go?*.
It contains
one extension proposition, its proof, and a compact example with a crossing
from the core. An infinitely flat transverse perturbation produces an
inextendible comparison profile with identical metric derivatives on the
axis. Section 2 states and explains the criterion and its consequences;
Appendix A contains its complete proof. The longer `../main.tex` is unchanged.

The PDF builds independently in this directory using `pdflatex`, `bibtex`,
and two further `pdflatex` passes. The bibliography and figures are
included locally.

The appendix retains the capture, transverse-disk, and Hausdorff-attachment
arguments, organized in three subsections. Standard boundary-geodesic
existence is cited directly; global hyperbolicity is not needed for this
C2 argument. The capture proof uses the conserved energy and the normalized
spatial momentum to rule out escape to infinity. A limit of time-translated
trajectories then locates an accumulation point on the wall. The regular
metric is checked by `checks/extension_metric.py` against the original metric.
`checks/axial_tidal.py` checks the axial tidal identity of Section 2, its
limit at the wall, and both curvature identities of the appendix.

The compact example is specified by the required properties of its smooth
profile rather than numerical shape parameters. The explicit joins give a three-copy bound, attained by an axial
null ray and by the plotted timelike geodesic. The longer draft retains the transverse launch-data estimate.
The no-disk consequence also excludes globally real-analytic profiles,
including profiles with asymptotic tails.

Generate and check the five-diamond diagram from this directory with
`python ../supplement/scripts/bubble_extension_comparison.py --chain --output-dir images`.
Copy `images/bubble_extension_comparison.pdf` to `images/bubble_comparison.pdf`
for the manuscript. See axial-plotting.md for the coordinates used by the
plot. Regenerate the appendix figure with python scripts/transverse_geometry.py.
The CQG supplement includes both figures, their generators, and the symbolic
checks.

For the comparison profile, h(s)=exp(-1/s) for s>0 and zero otherwise.
Then h(y^2+z^2) is flat on the axis, and
W(A+epsilon*h)-W(A) equals epsilon*h times the smooth integral of W'
along the intervening arguments. Thus all metric derivatives agree there.
The modified transverse shape is strictly increasing at every positive
radius, so none of its stationary-limit slices x=constant contains an open
disk. The inextendibility conclusion uses the proved criterion.
