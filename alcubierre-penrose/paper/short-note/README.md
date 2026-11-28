# Short note

*The Alcubierre Diamond Chain: How Far Can You Go?* is in [main.pdf](main.pdf).
The note derives the spherical tidal divergence, constructs the crossing through a transversely symmetric cap, and follows the timelike geodesic through the diamond chain in Figure 1. Section 3 states the extension criterion. Appendix A proves it. Appendix B derives the cap matching and the causal bound.

The arXiv and CQG manuscript builds from the same source. Run `pdflatex main`, `bibtex main`, then `pdflatex main` twice in this directory. The [CQG supplement archive](cqg-supplement.zip) contains the verification scripts, figure code and plotting coordinates.

The [arXiv source package](arxiv-source.zip) contains `main.tex`, the bibliography and compiled `.bbl`, both figures, and the contents of `cqg-supplement.zip` under the top-level `anc/` directory. Refresh the package after changing any of these files. On posting, arXiv links the ancillary files from the abstract page.

Run `python checks/axial_tidal.py` and `python checks/extension_metric.py` for the symbolic checks. To regenerate the diagram, run `python ../supplement/scripts/bubble_extension_comparison.py --chain --output-dir images` and copy `images/bubble_extension_comparison.pdf` to `images/bubble_comparison.pdf`. [Axial plotting coordinates](axial-plotting.md) gives the compactification. Use `python scripts/transverse_geometry.py` to regenerate the transverse-disk figure.

See also the [composition and style checklist](../../notes/paper_style_reference.md).
