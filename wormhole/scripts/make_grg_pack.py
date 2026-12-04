#!/usr/bin/env python3
"""Build and verify the PDF and editable-source uploads for GRG."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile
import zipfile

import make_arxiv_pack as tex


# Canonical input paths map to flat archive names for Springer/Snapp.
SOURCE_FILES = {
    Path(f"{tex.STEM}.tex"): Path(f"{tex.STEM}.tex"),
    Path("references.bib"): Path("references.bib"),
    Path(f"{tex.STEM}.bbl"): Path(f"{tex.STEM}.bbl"),
    Path("sn-jnl.cls"): Path("sn-jnl.cls"),
    Path("sn-mathphys-num.bst"): Path("sn-mathphys-num.bst"),
    tex.FIGURE: Path(tex.FIGURE.name),
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_bibtex(directory: Path) -> None:
    tex.run(["bibtex", tex.STEM], directory, isolated=True)
    log = (directory / f"{tex.STEM}.blg").read_text(errors="replace")
    if re.search(r"Warning--|I couldn't open|I found no|error message", log):
        raise RuntimeError("BibTeX needs attention; inspect " + str(directory))


def main() -> None:
    for command in ("pdflatex", "bibtex", "pdftotext"):
        if shutil.which(command) is None:
            raise RuntimeError(f"Required command is unavailable: {command}")
    for relative in SOURCE_FILES:
        if relative.suffix != ".bbl" and not (tex.ROOT / relative).is_file():
            raise RuntimeError(f"Required input is missing: {relative}")

    print("Building the canonical manuscript...", flush=True)
    tex.latex(tex.ROOT)
    check_bibtex(tex.ROOT)
    tex.settle(tex.ROOT)
    canonical_text = tex.pdf_text(tex.ROOT)

    build = tex.workspace_path(tex.ROOT / "build")
    build.mkdir(exist_ok=True)
    check = tex.workspace_path(Path(tempfile.mkdtemp(prefix="grg-check-", dir=build)))
    archive = check / f"{tex.STEM}_grg_source.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as package:
        for relative in SOURCE_FILES:
            package.write(tex.ROOT / relative, SOURCE_FILES[relative].as_posix())
    with zipfile.ZipFile(archive) as package:
        if package.testzip() is not None:
            raise RuntimeError("Source archive failed its integrity check")
        if set(package.namelist()) != {p.as_posix() for p in SOURCE_FILES.values()}:
            raise RuntimeError("Source archive contains unexpected files")
        package.extractall(check)
    for relative in SOURCE_FILES:
        if digest(check / SOURCE_FILES[relative]) != digest(tex.ROOT / relative):
            raise RuntimeError(f"Packaged input differs from the manuscript: {relative}")

    print("Checking the extracted archive with the supplied bibliography...", flush=True)
    tex.settle(check, isolated=True)
    tex.check_local_inputs(check)
    if tex.pdf_text(check) != canonical_text:
        raise RuntimeError("The extracted archive's PDF text differs from the manuscript")

    print("Checking regeneration of the bibliography from editable sources...", flush=True)
    check_bibtex(check)
    tex.settle(check, isolated=True)
    tex.check_local_inputs(check)
    if tex.pdf_text(check) != canonical_text:
        raise RuntimeError("Regenerating the bibliography changed the PDF text")

    output = tex.workspace_path(tex.ROOT / "submissions" / "grg" / "upload")
    if output.exists():
        if not output.is_dir() or output.is_symlink():
            raise RuntimeError(f"Unexpected upload-output path: {output}")
        backup = tex.workspace_path(build / f"grg-previous-{check.name}")
        output.rename(backup)
    output.mkdir(parents=True)
    pdf = output / f"{tex.STEM}.pdf"
    shutil.copy2(tex.ROOT / pdf.name, pdf)
    upload_archive = output / archive.name
    shutil.copy2(archive, upload_archive)

    source = (tex.ROOT / f"{tex.STEM}.tex").read_text(encoding="utf-8")
    abstract = re.search(r"\\abstract\{(.*?)\}\s*\\keywords", source, re.S)
    if abstract is None:
        raise RuntimeError("Abstract not found")
    words = len(abstract.group(1).replace("~", " ").split())
    if not 150 <= words <= 250:
        raise RuntimeError(f"Abstract has {words} words; expected 150–250")
    keywords = re.search(r"\\keywords\{([^}]+)\}", source)
    if keywords is None or not 4 <= len(keywords.group(1).split(";")) <= 6:
        raise RuntimeError("Expected 4–6 keywords")
    log = (tex.ROOT / f"{tex.STEM}.log").read_text(errors="replace")
    count = re.search(r"Output written on .*?\((\d+) pages?", log)
    pages = int(count.group(1)) if count else None
    bibliography = (tex.ROOT / f"{tex.STEM}.bbl").read_text(errors="replace")
    report = {
        "pages": pages,
        "abstract_words": words,
        "references": len(re.findall(r"(?m)^\s*\\bibitem\b", bibliography)),
        "archive_integrity": "passed",
        "extracted_inputs_match_canonical": True,
        "extracted_pdf_text_matches_canonical": True,
        "bibtex_regeneration_matches_canonical": True,
        "project_input_fallback": False,
        "latex_dependencies": "Official Springer Nature sn-jnl class and sn-mathphys-num bibliography style (both bundled); standard LaTeX packages named in the preamble",
        "archive_layout": "flat; all six files in one directory",
        "source_files": {p.as_posix(): digest(check / p) for p in SOURCE_FILES.values()},
        "uploads": {p.name: {"bytes": p.stat().st_size, "sha256": digest(p)} for p in (pdf, upload_archive)},
    }
    (output.parent / "verification.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Verified: {pages} pages, {words} abstract words; both extracted-source builds match.")
    print(f"PDF: {pdf}")
    print(f"Editable sources: {upload_archive}")
    print(f"Verification directory: {check}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, zipfile.BadZipFile) as error:
        raise SystemExit(str(error)) from error
