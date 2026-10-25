#!/bin/sh
# Assemble the arXiv upload set for the wormhole monopole paper.
#
# arxiv/ is gitignored: every file in it is a copy of tracked source, so the
# directory is regenerated rather than committed.  Run this immediately before
# submitting -- the pack goes stale with the next edit to the manuscript.
#
# Usage: sh scripts/make_arxiv_pack.sh
set -eu

cd "$(dirname "$0")/.."
STEM=wormhole_paper_v8_working
FIG=figures/fig_thinshell_fixed_monopole_flux_v7.pdf

# The .bbl is a build artifact and is gitignored, so rebuild it from
# references.bib before copying.
latexmk -pdf -interaction=nonstopmode "$STEM.tex" >/dev/null 2>&1

rm -rf arxiv
mkdir -p arxiv/figures
cp "$STEM.tex" "$STEM.bbl" arxiv/
cp "$FIG" arxiv/figures/

# Verify the pack builds from its own three files, with no path back to the
# working tree: a missing figure or a stray input shows up here.
cd arxiv
pdflatex -interaction=nonstopmode "$STEM.tex" >/dev/null 2>&1
pdflatex -interaction=nonstopmode "$STEM.tex" >/dev/null 2>&1
PAGES=$(grep -oE '\([0-9]+ pages' "$STEM.log" | tail -1 | tr -dc '0-9')
for pat in 'Undefined control sequence' 'undefined' 'LaTeX Error' 'Overfull'; do
  if grep -qi "$pat" "$STEM.log"; then echo "FAIL: $pat in log"; exit 1; fi
done
rm -f ./*.aux ./*.log ./*.out ./*.pdf ./*Notes.bib

echo "arxiv/ rebuilt and verified: $PAGES pages"
find . -type f | sort | sed 's/^/  /'
