#!/usr/bin/env python3
"""Build and verify the minimal arXiv source upload using standard-library tools."""

from __future__ import annotations

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parents[1]
STEM = "wormhole_paper"
FIGURE = Path("figures/fig_thinshell_fixed_monopole_flux.pdf")
UPLOAD_FILES = (
    Path(f"{STEM}.tex"), Path(f"{STEM}.bbl"), FIGURE,
    Path("sn-jnl.cls"), Path("sn-mathphys-num.bst"),
)
BAD_LOG = re.compile(
    r"Undefined control sequence|undefined|LaTeX Error|Overfull|^!|"
    r"Rerun to get cross-references right",
    re.IGNORECASE | re.MULTILINE,
)


def workspace_path(path: Path) -> Path:
    resolved = path.resolve()
    if resolved == ROOT or not resolved.is_relative_to(ROOT):
        raise RuntimeError(f"Path must remain inside the project: {path}")
    return resolved


def run(command: list[str], cwd: Path, *, isolated: bool = False) -> bytes:
    environment = os.environ.copy()
    if isolated:
        for name in ("TEXINPUTS", "BIBINPUTS", "BSTINPUTS"):
            environment.pop(name, None)
    result = subprocess.run(
        command, cwd=cwd, env=environment,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    if result.returncode:
        tail = result.stdout.decode(errors="replace").splitlines()[-35:]
        raise RuntimeError(f"{' '.join(command)} failed in {cwd}:\n" + "\n".join(tail))
    return result.stdout


def latex(directory: Path, *, isolated: bool = False) -> None:
    run([
        "pdflatex", "-interaction=nonstopmode", "-halt-on-error",
        "-recorder", f"{STEM}.tex",
    ], directory, isolated=isolated)


def check_log(directory: Path) -> None:
    log = (directory / f"{STEM}.log").read_text(errors="replace")
    problems = [line for line in log.splitlines() if BAD_LOG.search(line)]
    if problems:
        raise RuntimeError("Build needs attention:\n" + "\n".join(problems))


def settle(directory: Path, *, isolated: bool = False) -> None:
    """Let labels and bookmarks converge before checking the final log."""
    for _ in range(4):
        latex(directory, isolated=isolated)
        log = (directory / f"{STEM}.log").read_text(errors="replace")
        if not re.search(r"Rerun to get|Rerun LaTeX|rerunfilecheck Warning", log, re.I):
            check_log(directory)
            return
    raise RuntimeError(f"Cross-references did not settle after four passes: {directory}")


def check_local_inputs(directory: Path) -> None:
    """Reject any fallback to a manuscript file outside the isolated package."""
    recorder = (directory / f"{STEM}.fls").read_text(errors="replace")
    for line in recorder.splitlines():
        if line.startswith("INPUT "):
            name = Path(line[6:])
            path = (name if name.is_absolute() else directory / name).resolve()
            if path.is_relative_to(ROOT) and not path.is_relative_to(directory):
                raise RuntimeError(f"Isolated build used an unpackaged project file: {path}")


def pdf_text(directory: Path) -> bytes:
    return run(["pdftotext", "-layout", f"{STEM}.pdf", "-"], directory)


def main() -> None:
    for command in ("pdflatex", "bibtex", "pdftotext"):
        if shutil.which(command) is None:
            raise RuntimeError(f"Required command is unavailable: {command}")
    for relative in (UPLOAD_FILES[0], FIGURE, Path("references.bib")):
        if not (ROOT / relative).is_file():
            raise RuntimeError(f"Required source file is missing: {relative}")

    print("Building the canonical manuscript...", flush=True)
    latex(ROOT)
    run(["bibtex", STEM], ROOT)
    settle(ROOT)

    build = workspace_path(ROOT / "build")
    build.mkdir(exist_ok=True)
    check = workspace_path(Path(tempfile.mkdtemp(prefix="arxiv-check-", dir=build)))
    for relative in UPLOAD_FILES:
        target = check / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / relative, target)

    print("Verifying a build from only the upload inputs...", flush=True)
    settle(check, isolated=True)
    check_local_inputs(check)
    if pdf_text(ROOT) != pdf_text(check):
        raise RuntimeError(f"The isolated PDF text differs from the canonical build: {check}")

    output = workspace_path(ROOT / "arxiv")
    if output.exists():
        if not output.is_dir() or output.is_symlink():
            raise RuntimeError(f"Unexpected upload-output path: {output}")
        backup = workspace_path(build / f"arxiv-previous-{check.name}")
        # Both resolved paths are checked above; preserve earlier packages locally.
        output.rename(backup)
    output.mkdir()
    for relative in UPLOAD_FILES:
        target = output / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(check / relative, target)

    archive = output / f"{STEM}_source.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as package:
        for relative in UPLOAD_FILES:
            package.write(output / relative, relative.as_posix())
    with zipfile.ZipFile(archive) as package:
        if package.testzip() is not None:
            raise RuntimeError("The source ZIP failed its integrity check")
        if set(package.namelist()) != {p.as_posix() for p in UPLOAD_FILES}:
            raise RuntimeError("The source ZIP contains unexpected files")

    log = (check / f"{STEM}.log").read_text(errors="replace")
    count = re.search(r"Output written on .*?\((\d+) pages?", log)
    pages = count.group(1) if count else "unknown"
    print(f"Verified: {pages} pages; isolated PDF text matches the main build.")
    print(f"Upload: {archive}")
    print(f"Verification files: {check}")
    for relative in UPLOAD_FILES:
        print(f"  {relative.as_posix()}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError) as error:
        raise SystemExit(str(error)) from error
