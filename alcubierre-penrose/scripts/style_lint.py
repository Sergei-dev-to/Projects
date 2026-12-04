"""Flag countable AI-writing patterns in the prose of a LaTeX manuscript.

Usage:
    python style_lint.py main.tex                 # every paragraph with a flag
    python style_lint.py main.tex --against old.tex   # only paragraphs that changed

Scans from \\begin{abstract} to \\paragraph{Acknowledgments} (or the end of
the file). Math, citations and references are stripped before matching. The
script counts patterns; it cannot judge register, recap sentences or
sentences about the argument. Those still need reading.
"""
import argparse
import re

BANNED = r"\b(sits?|datum|delve|realm|landscape|showcase|underscores?|crucial|nuanced|leverage|worth noting|serves as|stands as|testament|pivotal|key role|notably|robust|seamless(ly)?|intricate|tapestry|fosters?|highlights?|highlighting|ensures?|ensuring|garner|boasts?|meticulous(ly)?|vibrant|enduring)\b"
INTENSIFIERS = r"\b(even|precisely|entirely|merely|simply|genuinely|actually|indeed|truly|clearly|obviously|of course)\b"
NEG_PARALLEL = r"\b(rather than|not only|but also)\b|, not \w+"
TAIL = r",\s+(with(?!\s+X\b)|including|[a-z]+ing)\b"   # ", with X" (math) is notation, not a tail
SO_CHAIN = r",\s+so\b"
COLON = r":\s+[a-z]"
CURVE_PRONOUN = r"\b(they|them|their)\b"


def prose_paragraphs(path):
    src = open(path, encoding="utf-8").read()
    start = src.find(r"\begin{abstract}")
    end = src.find(r"\paragraph{Acknowledgments")
    if start < 0:
        start = 0
    if end < 0:
        end = len(src)
    first_line = src.count("\n", 0, start) + 1
    body = src[start:end]
    paras, buf, line0 = [], [], first_line
    for i, line in enumerate(body.split("\n")):
        if line.strip() == "":
            if buf:
                paras.append((line0, "\n".join(buf)))
                buf = []
            line0 = first_line + i + 1
        else:
            if not buf:
                line0 = first_line + i
            buf.append(line)
    if buf:
        paras.append((line0, "\n".join(buf)))
    return paras


def clean(tex):
    tex = re.sub(r"(?m)%.*$", "", tex)
    tex = re.sub(r"\\begin\{(equation|split|align)\*?\}.*?\\end\{\1\*?\}", " MATH ", tex, flags=re.S)
    tex = re.sub(r"\\\[.*?\\\]", " MATH ", tex, flags=re.S)
    tex = re.sub(r"\\\(.*?\\\)", "X", tex, flags=re.S)
    tex = re.sub(r"\\(cite|ref|eqref|label|includegraphics)(\[[^\]]*\])*\{[^}]*\}", "R", tex)
    tex = re.sub(r"\\(textit|emph|texttt)\{([^}]*)\}", r"\2", tex)
    tex = re.sub(r"\\[a-zA-Z]+\*?(\{[^}]*\})?", " ", tex)
    tex = tex.replace("~", " ").replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", tex).strip()


def sentences(text):
    return [s for s in re.split(r"(?<=[.?!])\s+(?=[A-Z(])", text) if s]


def lint(text):
    flags = []
    for s in sentences(text):
        hits = []
        for name, pat in [("banned", BANNED), ("intensifier", INTENSIFIERS),
                          ("neg-parallel", NEG_PARALLEL), ("tail", TAIL),
                          ("colon", COLON), ("pronoun", CURVE_PRONOUN)]:
            for m in re.finditer(pat, s, flags=re.I):
                hits.append(f"{name}:{m.group(0).strip(', ')}")
        if "?" in s:
            hits.append("question")
        words = len(re.findall(r"[A-Za-z]+", s))
        if 0 < words < 7 and "X" not in s and "MATH" not in s:
            hits.append(f"short:{words}w")
        if hits:
            flags.append((s, hits))
    so = len(re.findall(SO_CHAIN, text))
    return so, flags


def report(paras, only=None):
    total = {"so": 0, "flags": 0}
    for line, tex in paras:
        text = clean(tex)
        if len(re.findall(r"[A-Za-z]{2,}", text)) < 4 or (only is not None and text in only):
            continue
        so, flags = lint(text)
        total["so"] += so
        total["flags"] += sum(len(h) for _, h in flags)
        if so < 2 and not flags:
            continue
        print(f"--- line {line}: {text[:70]}...")
        if so >= 2:
            print(f"    ', so' x{so} in one paragraph")
        for s, hits in flags:
            print(f"    [{', '.join(hits)}] {s[:150]}")
    print(f"=== totals: ', so' {total['so']}, sentence flags {total['flags']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex")
    ap.add_argument("--against", help="older version; report only changed paragraphs")
    a = ap.parse_args()
    only = None
    if a.against:
        only = {clean(t) for _, t in prose_paragraphs(a.against)}
    report(prose_paragraphs(a.tex), only)


if __name__ == "__main__":
    main()
