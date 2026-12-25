#!/usr/bin/env python3
"""Unified quality gate for all Putnam course handouts, psets, quizzes, and solutions."""

import argparse
import os
import pathlib
import re
import subprocess
import sys
import tempfile

import pymupdf

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import check_handout as ch  # noqa: E402
import check_ink as ci  # noqa: E402

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def strip_comments(src: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", src)


def expected_pdf(tex_path: pathlib.Path) -> pathlib.Path | None:
    rel = tex_path.relative_to(REPO_ROOT)
    if tex_path.name == "submission-template.tex":
        return None
    src = strip_comments(tex_path.read_text(encoding="utf-8"))
    if r"\documentclass" not in src:
        return None
    if tex_path.name == "syllabus.tex":
        return REPO_ROOT / "syllabus.pdf"
    if len(rel.parts) == 3 and rel.parts[0] == "src":
        # src/week01/notes.tex -> week01/notes.pdf
        return REPO_ROOT / rel.parts[1] / tex_path.with_suffix(".pdf").name
    return tex_path.with_suffix(".pdf")


def count_figures_and_ink_dpi(tex_path: pathlib.Path, pdf_path: pathlib.Path) -> tuple[int, int]:
    src = strip_comments(tex_path.read_text(encoding="utf-8"))
    uses_ink = r"\usepackage{figure-ink}" in src
    figs = len(re.findall(r"\\begin\{tikzpicture\}", src))
    if not pdf_path.exists():
        return figs, 0
    max_dpi = 0
    with pymupdf.open(pdf_path) as doc:
        for pg in doc:
            for img in pg.get_images(full=True):
                xref, iw, ih = img[0], img[2], img[3]
                for r in pg.get_image_rects(xref):
                    if r.width > 1 and r.height > 1:
                        dpi = int(round(min(iw / (r.width / 72.0), ih / (r.height / 72.0))))
                        if dpi > max_dpi:
                            max_dpi = dpi
    if uses_ink and figs > 0 and max_dpi == 0:
        return figs, -1
    return figs, max_dpi


def check_tex_file(tex_path: pathlib.Path) -> list[tuple]:
    p = str(tex_path)
    res = (
        ch.check_tex(p)
        + ch.check_references(p)
        + ch.check_banned(p)
        + ch.check_ink(p)
        + ch.check_unlinked_weeks(p)
        + ch.check_colon_tics(p)
        + ch.check_notation_and_captions(p)
        + ch.check_titles(p)
        + ch.check_figure_sources(p)
        + ch.check_local_styles(p)
        + ch.check_bold_math(p)
        + ch.check_links(p)
    )
    return res


def check_packet(tex_path: pathlib.Path, staged_set: set[pathlib.Path] | None = None) -> dict:
    rel = tex_path.relative_to(REPO_ROOT).as_posix()
    findings: list[tuple] = []
    for where, kind, msg in check_tex_file(tex_path):
        findings.append((rel, where, kind, msg))

    # Forbid stray PDFs inside src/weekNN/
    stray = tex_path.with_suffix(".pdf")
    if "src" in tex_path.parts and stray.exists():
        findings.append((stray.relative_to(REPO_ROOT).as_posix(), 0, "stray-src-pdf",
                         "Delete built PDF under src/ after copying to weekNN/"))

    pdf_path = expected_pdf(tex_path)
    pages = 0
    figs = 0
    ink_dpi = 0
    if pdf_path is not None:
        if not pdf_path.exists():
            findings.append((rel, 0, "missing-pdf", f"Expected built PDF {pdf_path.relative_to(REPO_ROOT).as_posix()} does not exist"))
        else:
            with pymupdf.open(pdf_path) as doc:
                pages = len(doc)
            figs, ink_dpi = count_figures_and_ink_dpi(tex_path, pdf_path)
            if ink_dpi == -1:
                findings.append((pdf_path.relative_to(REPO_ROOT).as_posix(), 0, "uninked-pdf",
                                 "Uses figure-ink + tikzpicture but PDF has no embedded inked raster image (rebuild with scripts/ink_figures.py)"))
            elif figs > 0 and ink_dpi < 550 and r"\usepackage{figure-ink}" in strip_comments(tex_path.read_text(encoding="utf-8")):
                findings.append((pdf_path.relative_to(REPO_ROOT).as_posix(), 0, "low-ink-dpi",
                                 f"Embedded ink DPI is {ink_dpi} (< 550); rebuild with scripts/ink_figures.py"))
            for where, kind, msg in ch.check_pdf(str(pdf_path)):
                findings.append((pdf_path.relative_to(REPO_ROOT).as_posix(), where, kind, msg))
            if staged_set is not None and tex_path.resolve() in staged_set:
                if pdf_path.stat().st_mtime < tex_path.stat().st_mtime - 2.0:
                    findings.append((rel, 0, "stale-pdf", f"{pdf_path.name} is older than {tex_path.name}; rebuild before committing"))
                if pdf_path.resolve() not in staged_set:
                    findings.append((rel, 0, "unstaged-pdf", f"{tex_path.name} is staged without staging updated {pdf_path.relative_to(REPO_ROOT).as_posix()}"))

    return {"rel": rel, "pages": pages, "figs": figs, "ink_dpi": max(ink_dpi, 0), "findings": findings}


def staged_paths() -> list[pathlib.Path]:
    out = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
        cwd=str(REPO_ROOT), text=True
    ).splitlines()
    return [(REPO_ROOT / line.strip()).resolve() for line in out if line.strip()]


def render_pdf(pdf_path: pathlib.Path, dpi: int = 120) -> pathlib.Path:
    out_dir = pathlib.Path(tempfile.mkdtemp(prefix="verify_render_"))
    with pymupdf.open(pdf_path) as doc:
        for i, pg in enumerate(doc, 1):
            pix = pg.get_pixmap(dpi=dpi)
            pix.save(str(out_dir / f"page_{i:02d}.png"))
    print(f"Rendered {len(doc)} pages to {out_dir}")
    return out_dir


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify all Putnam packets, PDFs, ink sync, and layout rules.")
    parser.add_argument("paths", nargs="*", help="Files or directories to check (default: src)")
    parser.add_argument("--staged", action="store_true", help="Check only git-staged packets (+ freshness)")
    parser.add_argument("--report", action="store_true", help="Print full scorecard summary table")
    parser.add_argument("--render", type=pathlib.Path, help="Render all pages of a PDF for visual inspection")
    parser.add_argument("--dpi", type=int, default=120, help="Render DPI for --render")
    args = parser.parse_args()

    if args.render:
        render_pdf(args.render, dpi=args.dpi)
        return 0

    staged_set: set[pathlib.Path] | None = None
    tex_files: list[pathlib.Path] = []
    if args.staged:
        staged = staged_paths()
        staged_set = set(staged)
        seen = set()
        for p in staged:
            if p.suffix == ".tex" and "src" in p.parts:
                seen.add(p)
            elif p.suffix == ".pdf" and len(p.relative_to(REPO_ROOT).parts) >= 2:
                rel = p.relative_to(REPO_ROOT)
                cand = REPO_ROOT / "src" / rel.parts[0] / p.with_suffix(".tex").name
                if cand.exists():
                    seen.add(cand.resolve())
        tex_files = sorted(seen)
        if not tex_files:
            print("verify_all: no staged src .tex/.pdf changes.")
            return 0
    else:
        targets = args.paths or [str(REPO_ROOT / "src")]
        for t in targets:
            tp = (REPO_ROOT / t).resolve() if not pathlib.Path(t).is_absolute() else pathlib.Path(t).resolve()
            if tp.is_dir():
                tex_files.extend(sorted(tp.rglob("*.tex")))
            elif tp.suffix == ".tex":
                tex_files.append(tp)

    tex_files = [p for p in dict.fromkeys(tex_files) if p.name != "submission-template.tex"]
    results = [check_packet(p, staged_set=staged_set) for p in tex_files]
    all_findings = [f for r in results for f in r["findings"]]

    # Also run check_ink.py on src/ and samples/ when checking the full repo
    ink_err = None
    if not args.staged and not args.paths:
        res = subprocess.run([sys.executable, "-B", str(REPO_ROOT / "scripts" / "check_ink.py"), "src", "samples"],
                             cwd=str(REPO_ROOT), capture_output=True, text=True)
        if res.returncode != 0:
            ink_err = (res.stdout + "\n" + res.stderr).strip()

    if args.report:
        print(f"\n{'Packet':52s} {'Pg':>3s} {'Fig':>3s} {'InkDPI':>6s} {'Err':>4s}  Status")
        print("-" * 80)
        for r in results:
            nerr = len(r["findings"])
            dpi_s = f"{r['ink_dpi']}" if r["figs"] > 0 else "-"
            st = "PASS" if nerr == 0 else "FAIL"
            print(f"{r['rel']:52s} {r['pages']:3d} {r['figs']:3d} {dpi_s:>6s} {nerr:4d}  {st}")
        print("-" * 80)

    for rel, where, kind, msg in all_findings:
        print(f"{rel}:{where}  {kind}  {msg}")
    if ink_err:
        print(f"check_ink.py FAILED:\n{ink_err}")

    total = len(all_findings) + (1 if ink_err else 0)
    print(f"verify_all: {len(results)} packets checked, {total} findings")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
