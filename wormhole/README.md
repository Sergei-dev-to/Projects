# Wormhole paper

The active manuscript is `wormhole_paper.tex`; its latest compiled PDF is
`wormhole_paper.pdf`. Its bibliography is `references.bib`.

- `figures/` — figures used by the active manuscript
- `scripts/` — figure generators and symbolic/numerical utilities
- `notes/` — research, review, planning, and handoff notes
- `reference-material/` — downloaded papers and extracted source bundles
- `archive/` — historical material kept separately from the active paper
- `build/` and `tmp/` — ignored local build and review outputs

The reviewed v12 draft and earlier working copies remain recoverable from
Git history at checkpoint `9be5e5b`. The historical Russian translation is
in `archive/translations/`; it is not synchronized with the active paper.
Uncited literature is retained in the bibliography and
`notes/uncited_literature.bib`.

Build from this directory with:

```powershell
pdflatex -interaction=nonstopmode -halt-on-error wormhole_paper.tex
bibtex wormhole_paper
pdflatex -interaction=nonstopmode -halt-on-error wormhole_paper.tex
pdflatex -interaction=nonstopmode -halt-on-error wormhole_paper.tex
```

Prepare the arXiv upload with:

```powershell
python scripts/make_arxiv_pack.py
```

The script rebuilds the paper, verifies a separate build using only the
upload inputs, and checks that its PDF text matches the main build. It writes
`arxiv/wormhole_paper_source.zip`, containing the TeX source, generated `.bbl`,
the included figure, and the Springer class and bibliography style. Re-run it
after any manuscript change.

Prepare the General Relativity and Gravitation upload with:

```powershell
python scripts/make_grg_pack.py
```

This produces the manuscript PDF and a source ZIP in `submissions/grg/upload/`.
The ZIP includes the editable bibliography as well as the generated `.bbl`.
It uses the official Springer Nature `sn-jnl` class with the numbered
mathematics/physical-sciences bibliography style. Both template files are
included unmodified, and the ZIP has a flat directory layout for submission.
The script verifies builds from the extracted ZIP both with the supplied
bibliography and after rerunning BibTeX. Both must match the canonical PDF
text. Cover-letter and submission-field text is kept separately in
`submissions/grg/`; it is not included in the manuscript source ZIP.
