#!/usr/bin/env python3
"""Build the arXiv source package from overleaf/.

Usage:
    python3 arxiv/build_arxiv.py            # main text only
    python3 arxiv/build_arxiv.py --supp     # main text + appendices

Output:
    arxiv/src/                    main.tex, main.bbl, figures/ (only those used)
    arxiv/arxiv_submission.tar.gz the file to upload

The script flattens every \\input into one main.tex, keeps only the arXiv
branch of the format switches, removes all comments and \\blue{} revision
marks, and then compiles the package in a clean directory as a check.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "overleaf"
OUT = ROOT / "arxiv"
PKG = OUT / "src"
TARBALL = OUT / "arxiv_submission.tar.gz"

# TeX conditionals that are passed through unchanged (only tracked for nesting).
PASS_IFS = {
    "if", "ifx", "ifnum", "ifdim", "ifodd", "ifmmode", "ifvmode", "ifhmode",
    "ifinner", "ifcat", "ifdefined", "ifcsname", "ifpdf", "iftrue", "iffalse",
    "ifcase", "ifvoid", "ifhbox", "ifvbox", "ifeof",
}
# Control words that start with "if" but are not conditionals.
NOT_IFS = {"iff"}
# Words that must not survive in the public source.
BANNED = re.compile(
    r"siam|svjour|springer|siopt|math\.\s*program|paperformat|ifsupp|ifmp\b|"
    r"ifarxiv|supploc|\\blue\b|todo",
    re.I,
)


def strip_comments(text):
    out = []
    for line in text.split("\n"):
        i, cut = 0, None
        while i < len(line):
            if line[i] == "\\":
                i += 2
                continue
            if line[i] == "%":
                cut = i
                break
            i += 1
        if cut is None:
            out.append(line)
        elif line[:cut].strip() == "":
            continue  # comment-only line: drop it, no blank line left behind
        else:
            out.append(line[:cut] + "%")
    return "\n".join(out)


def flatten(path):
    text = strip_comments(path.read_text(encoding="utf-8"))

    def repl(m):
        name = m.group(1)
        f = SRC / (name if name.endswith(".tex") else name + ".tex")
        return flatten(f).rstrip("\n") + "\n"

    return re.sub(r"\\input\{([^}]+)\}", repl, text)


def resolve_ifs(text, known):
    """Keep the live branch of every conditional listed in `known`."""
    tok = re.compile(r"\\\\|\\([A-Za-z@]+) ?|\\.")
    out = []
    stack = []  # entries: [name_or_None, emitting_before, in_else]
    emit = True
    pos = 0
    skip_next = False
    for m in tok.finditer(text):
        word = m.group(1)
        if emit:
            out.append(text[pos:m.start()])
        pos = m.end()
        raw = m.group(0)
        if word is None:
            if emit:
                out.append(raw)
            continue
        if skip_next:  # the \ifxxx right after \newif is a declaration
            skip_next = False
            if emit:
                out.append(raw)
            continue
        if word == "newif":
            skip_next = True
            if emit:
                out.append(raw)
            continue
        if word in known:
            stack.append([word, emit, False])
            emit = emit and known[word]
            continue
        if word.startswith("if") and word not in NOT_IFS:
            if word not in PASS_IFS:
                sys.exit(f"build_arxiv: unknown conditional \\{word}; "
                         "add it to PASS_IFS, NOT_IFS or the known switches")
            stack.append([None, emit, False])
            if emit:
                out.append(raw)
            continue
        if word == "else" and stack:
            name, before, _ = stack[-1]
            stack[-1][2] = True
            if name is None:
                if emit:
                    out.append(raw)
            else:
                emit = before and not known[name]
            continue
        if word == "fi" and stack:
            name, before, _ = stack.pop()
            if name is None:
                if emit:
                    out.append(raw)
            emit = before
            continue
        if emit:
            out.append(raw)
    out.append(text[pos:])
    if stack:
        sys.exit("build_arxiv: unbalanced conditionals")
    return "".join(out)


def brace_group(text, i):
    """text[i] == '{'; return (content, index after the matching '}')."""
    assert text[i] == "{", text[i:i + 30]
    depth, j = 0, i
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[i + 1:j], j + 1
        j += 1
    sys.exit("build_arxiv: unbalanced braces")


def unwrap(text, macro, nargs, pick):
    """Replace \\macro{a1}...{an} by pick(args)."""
    pat = re.compile(re.escape(macro) + r"(?![A-Za-z@])")
    while True:
        m = pat.search(text)
        if not m:
            return text
        args, j = [], m.end()
        for _ in range(nargs):
            while text[j] in " \n":
                j += 1
            a, j = brace_group(text, j)
            args.append(a)
        text = text[:m.start()] + pick(args) + text[j:]


def build_main(supp):
    text = flatten(SRC / "main.tex")
    text = resolve_ifs(text, {
        "ifarxiv": True, "ifmp": False, "ifsiopt": False,
        "ifsupp": supp, "ifshowlinenumbers": False,
    })
    # Everything before \documentclass is format-switch machinery.
    text = text[text.index("\\documentclass"):]
    text = unwrap(text, "\\supploc", 1,
                  (lambda a: f"Appendix~\\ref{{{a[0]}}}") if supp
                  else (lambda a: "the full version of this paper"))
    if not supp:
        text = re.sub(r"the(\s+)supplementary(\s+)material",
                      r"the\1full\2version of this paper", text)
        text = re.sub(r"full(\s+)proof(\s+\S+\s+\S+\s+in\s+the\s+full\s+version)",
                      r"proof\2", text)
    # Class-specific theorem setup: keep the branch used by the article class.
    text = unwrap(text, "\\@ifundefined{newsiamremark}", 2, lambda a: a[0])
    # Revision marks and drafting helpers.
    text = re.sub(r"\\newcommand\{\\(blue|red|del|todo|commyy)\}.*\n", "", text)
    text = unwrap(text, "\\blue", 1, lambda a: a[0])
    text = re.sub(r"\\usepackage\{lipsum\}%?\n", "", text)
    if not supp:
        text = re.sub(r"\\appendix\s*", "", text)
    text = re.sub(r"\\bibliographystyle\{[^}]*\}\s*", "", text)
    text = re.sub(r"\\bibliography\{[^}]*\}", r"\\input{main.bbl}", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    bad = sorted({m.group(0).lower() for m in BANNED.finditer(text)})
    if bad:
        sys.exit(f"build_arxiv: banned strings left in main.tex: {bad}")
    return text


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, text=True, errors="replace")
    return r.returncode, r.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--supp", action="store_true",
                    help="include the appendices")
    args = ap.parse_args()

    text = build_main(args.supp)
    figs = sorted(set(re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", text)))

    # 1. Generate main.bbl with the full bibliography in a scratch directory.
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        bibtext = text.replace(
            "\\input{main.bbl}",
            "\\bibliographystyle{abbrvnat}\n\\bibliography{refer}")
        (tmp / "main.tex").write_text(bibtext, encoding="utf-8")
        shutil.copy(SRC / "tools" / "refer.bib", tmp / "refer.bib")
        for f in figs:
            (tmp / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(SRC / f, tmp / f)
        run(["pdflatex", "-interaction=nonstopmode", "main.tex"], tmp)
        code, log = run(["bibtex", "main"], tmp)
        if code != 0 or not (tmp / "main.bbl").exists():
            sys.exit("build_arxiv: bibtex failed\n" + log[-2000:])
        bbl = (tmp / "main.bbl").read_text(encoding="utf-8")

    # 2. Write the package.
    if PKG.exists():
        shutil.rmtree(PKG)
    PKG.mkdir(parents=True)
    (PKG / "main.tex").write_text(text, encoding="utf-8")
    (PKG / "main.bbl").write_text(bbl, encoding="utf-8")
    for f in figs:
        (PKG / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(SRC / f, PKG / f)

    files = sorted(p for p in PKG.rglob("*") if p.is_file())
    with tarfile.open(TARBALL, "w:gz") as tar:
        for p in files:
            tar.add(p, arcname=str(p.relative_to(PKG)))

    # 3. Check: unpack into a clean directory and compile without bibtex.
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        with tarfile.open(TARBALL) as tar:
            tar.extractall(tmp)
        for _ in range(3):
            code, log = run(["pdflatex", "-interaction=nonstopmode", "main.tex"], tmp)
        problems = [l for l in log.split("\n")
                    if l.startswith("!") or "undefined" in l.lower()]
        pages = re.search(r"Output written on main\.pdf \((\d+) pages", log)
        shutil.copy(tmp / "main.pdf", OUT / "preview.pdf")

    print(f"package : {TARBALL.relative_to(ROOT)} "
          f"({TARBALL.stat().st_size / 1e6:.1f} MB)")
    for p in files:
        print(f"  {p.relative_to(PKG)}")
    print(f"compile : exit {code}, {pages.group(1) if pages else '?'} pages, "
          f"preview at arxiv/preview.pdf")
    if problems:
        print("problems:")
        for l in problems[:20]:
            print("  " + l)
        sys.exit(1)


if __name__ == "__main__":
    main()
