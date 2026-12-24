#!/usr/bin/env python3
"""Layout checks for built handouts (standard: "Page-by-page visual review").

Usage: python3 scripts/check_handout.py PATH [PATH ...]
  PATH is a .tex file, a .pdf file, or a folder (every .tex and .pdf in it, recursively).
Prints one line per finding: file:page-or-line  kind  text.  Exit status 1 if anything is found.

PDF checks (the rendered page):
  heading-at-bottom   the last line of a page is a run-in heading (all bold, or ends with ':')
  idea-at-top         a page starts with an idea box, so its statement is on the previous page
  operator-at-end     a text line ends with =, +, -, <, >, so a formula was split across lines
  tall-inline         a line of running text is 21pt or taller (normal is 10-15pt; a 2x2 small
                      matrix, or a sum or integral with limits, gives 18-20pt, which is acceptable): a matrix or
                      a stack of fractions written inline (it belongs in a display)
  long-idea-box       an idea box taller than a quarter of a page. Idea boxes cannot break and stay
                      with the statement above them, so a long one leaves a blank area; keep the
                      idea in the box and move the plan of the proof or a large figure out of it
  qed-at-top          the end-of-proof box is alone at the top of a page
  line-after-display  a page starts with the one-line end of a paragraph whose display ended
                      the previous page
  blank-space         more than a third of the page is empty above the footer, and the next
                      page does not start a new section (look at it)
  label-on-line       a character is drawn on top of a stroked line or curve (a figure label
                      touching an axis, grid line, curve or edge), unless a white fill between
                      them hides the line. Radical signs are skipped (the sign meets its bar).
  short-arrow-shaft   an inked arrowhead has a missing or stubby shaft (<7pt), usually because a
                      hardcoded box width ate the gap between nodes or shorten <=/>= + tip ate it.
TeX checks (the source):
  inline-computation  an inline formula with two or more relation signs and more than about 32
                      rendered characters, or with two or more of \\frac, \\sum, \\int, \\prod
  figure-removed      the handout's folder has fewer figures than in its last committed version
                      (a rebuild must not drop a figure without a replacement)
  inline-matrix       inside $...$: a full-size matrix, an augmented matrix (\\aug), or a small
                      matrix with 3 or more rows
  inline-dfrac        \\dfrac inside $...$ (a full-size fraction in running text)
  vague-reference     a result cited so that the reader cannot find it: "the theorem above",
                      "(call this the ... rule)", "part (b) of the splitting result", or a nickname
                      such as "the restriction rule" that no box title or bold lead-in defines.
                      Cite a numbered result by its number and an unnumbered one by the exact name
                      in its box title (scripts/link_refs.py links both).
  slogan-title, question-title, label-and-gloss-title
                      a title, heading, box title or shortcut label that is a slogan, a question, or a
                      topic followed by a colon and an explanation. Name the object, result or method.
The visual review is still required; these checks find the common defects automatically.
"""
import glob, math, os, re, subprocess, sys
import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import link_refs
except ImportError:
    link_refs = None

BOLD = ("CMBX", "CMSSBX", "Bold", "BX")
TEXT_FONT = re.compile(r"(?:CM(?:R|BX|TI|SS)10|LM(?:Roman|RomanSlant|Sans)10-)")  # 10pt text, Computer or Latin Modern


def mono_font(font):
    return any(k in font for k in ("Inconsolata", "zi4", "CMTT", "LMMono", "Courier"))


def text_font(span):
    return span.get("size", 10) < 12 and bool(TEXT_FONT.match(span["font"]))


OPERATORS = "=+−-<>≤≥·×"
PAGE_W, PAGE_H = 612, 792
# The text block, measured from each PDF by set_geometry(): the header rule spans the
# text width, and the page number sits below the last line. These values are fallbacks.
LEFT, RIGHT, TOP, BOTTOM = 63, 549, 45, 755


def set_geometry(doc):
    """Read the text block of this PDF, so the layout checks follow the page evan.sty sets."""
    global LEFT, RIGHT, TOP, BOTTOM
    for page in list(doc)[1:] or list(doc):
        rules = [d["rect"] for d in page.get_drawings()
                 if d["rect"].height < 1 and d["rect"].width > 200 and d["rect"].y0 < 150]
        numbers = [s["bbox"][1] for b in page.get_text("dict")["blocks"] for l in b.get("lines", [])
                   for s in l["spans"] if s["text"].strip().isdigit() and s["bbox"][1] > PAGE_H - 100]
        if rules and numbers:
            rule = min(rules, key=lambda r: r.y0)
            # the page number is the lowest text on the page; digits in the last lines of text sit above it
            LEFT, RIGHT, TOP, BOTTOM = rule.x0, rule.x1, rule.y0 + 1, max(numbers) - 2
            return
    LEFT, RIGHT, TOP, BOTTOM = 63, 549, 45, 755


def rows(page):
    """Visual rows of a page: spans merged when their vertical ranges overlap."""
    spans = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                if s["text"].strip() and TOP < s["bbox"][1] and s["bbox"][3] < BOTTOM:
                    spans.append(s)
    spans.sort(key=lambda s: s["bbox"][1])
    out = []
    for s in spans:
        y0, y1 = s["bbox"][1], s["bbox"][3]
        if out and y0 < out[-1]["y1"] - 3:
            r = out[-1]
            r["spans"].append(s); r["y0"] = min(r["y0"], y0); r["y1"] = max(r["y1"], y1)
        else:
            out.append({"spans": [s], "y0": y0, "y1": y1})
    for r in out:
        r["spans"].sort(key=lambda s: s["bbox"][0])
        r["text"] = "".join(s["text"] for s in r["spans"]).strip()
        r["x1"] = max(s["bbox"][2] for s in r["spans"])
    return out


def content_bottom(page):
    ys = [r["y1"] for r in rows(page)]
    for d in page.get_drawings():
        if d["rect"].y1 < BOTTOM and d["rect"].y0 > TOP:
            ys.append(d["rect"].y1)
    return max(ys, default=TOP)


def is_heading(row):
    text = row["text"]
    # a line of code (bold keywords in a listing) is not a heading (Aaron, 2026-12-09)
    if all(mono_font(s["font"]) for s in row["spans"] if s["text"].strip()):
        return False
    if text.startswith("§") or text.endswith(":"):
        return True
    words = [s for s in row["spans"] if re.search(r"[A-Za-z]{2}", s["text"])]
    # drop a leading list label such as (T6), 1., (a)
    if words and re.fullmatch(r"\(?[A-Za-z]?\d*[a-z]?[.)]?", words[0]["text"].strip()):
        words = words[1:]
    return bool(words) and all(any(b in s["font"] for b in BOLD) for s in words) and len(text) < 70


def one_line(row):
    """True if the row's running-text spans share one baseline. A row whose text sits on
    two baselines is two text lines merged beside a display or a figure, not a tall line."""
    bases = sorted({round(s["origin"][1]) for s in row["spans"] if text_font(s)})
    return bool(bases) and bases[-1] - bases[0] <= 3


def continues_paragraph(prev, row):
    """True if row is a continuation line: the previous row reached the right margin and
    sits directly above it (no paragraph or list spacing in between)."""
    return prev is not None and prev["x1"] > RIGHT - 17 and row["y0"] - prev["y1"] < 3


MATH_WORDS = {"cos", "sin", "tan", "sec", "exp", "log", "det", "dim", "rank", "Span", "Nul", "Col",
              "Row", "proj", "diag", "max", "min", "lim", "for", "and", "with", "text"}


def running_text(row):
    """At least five ordinary words in the text fonts (operator names such as cos, det do not count)."""
    words = re.findall(r"[A-Za-z]{3,}", " ".join(s["text"] for s in row["spans"] if text_font(s)))
    return len([w for w in words if w not in MATH_WORDS]) >= 5


def is_display(row, page_rows):
    """A centered row (both ends well inside the text block): a displayed formula."""
    left = min(s["bbox"][0] for r in page_rows for s in r["spans"])
    x0 = row["spans"][0]["bbox"][0]
    return x0 > left + 40 and row["x1"] < RIGHT - 40


def ends_paragraph(rs):
    """The first row of a page is running text that stops short of the right margin and is
    followed by paragraph spacing (or nothing): the last line of a paragraph."""
    first = rs[0]
    if not any(text_font(s) for s in first["spans"]) or first["x1"] > RIGHT - 17:
        return False
    if not (len(rs) == 1 or rs[1]["y0"] - first["y1"] > 5):
        return False
    return not is_heading(first) and not any(b in first["spans"][0]["font"] for b in BOLD)


def continues_sentence(display, first):
    """The display does not end its sentence, or the next line starts in lower case."""
    return not display["text"].rstrip().endswith(".") or first["text"][:1].islower()


def _bezier(p0, p1, p2, p3, n):
    for i in range(n + 1):
        t = i / n; u = 1 - t
        yield (u**3 * p0.x + 3 * u * u * t * p1.x + 3 * u * t * t * p2.x + t**3 * p3.x,
               u**3 * p0.y + 3 * u * u * t * p1.y + 3 * u * t * t * p2.y + t**3 * p3.y)


def _samples(item, step=0.5):
    """Points every `step` pt along a line ('l') or cubic curve ('c') of a drawing."""
    if item[0] == "l":
        a, b = item[1], item[2]
        n = max(1, int(abs(b - a) / step))
        for i in range(n + 1):
            yield (a.x + (b.x - a.x) * i / n, a.y + (b.y - a.y) * i / n)
    elif item[0] == "c":
        a, b, c, d = item[1:5]
        yield from _bezier(a, b, c, d, max(2, int((abs(b - a) + abs(c - b) + abs(d - c)) / step)))


def label_on_line(page):
    """Characters drawn over a stroked line or curve that no white fill hides."""
    draws = page.get_drawings()
    strokes = [d for d in draws if d.get("color") is not None and d["type"] in ("s", "fs")
               and any(it[0] in ("l", "c") for it in d["items"])]
    if not strokes:
        return []
    whites = [(d["seqno"], d["rect"]) for d in draws
              if d.get("fill") is not None and all(c > 0.98 for c in d["fill"][:3])]
    chars = []
    for sp in page.get_texttrace():
        for ch in sp["chars"]:
            c = chr(ch[0])
            if c.isspace() or c == "\u221a":
                continue
            x0, y0, x1, y1 = ch[3]; w, h = x1 - x0, y1 - y0
            # the glyph box includes ascender and descender space: test its middle only
            r = (x0 + 0.2 * w, y0 + 0.3 * h, x1 - 0.2 * w, y1 - 0.3 * h)
            if r[2] > r[0] and r[3] > r[1]:
                chars.append((r, sp["seqno"], c))
    found = {}
    for d in strokes:
        R = d["rect"]
        near = [c for c in chars if c[1] > d["seqno"] and c[0][2] >= R.x0 - 1 and c[0][0] <= R.x1 + 1
                and c[0][3] >= R.y0 - 1 and c[0][1] <= R.y1 + 1]
        if not near:
            continue
        cover = [wr for ws, wr in whites if ws > d["seqno"]]
        for it in d["items"]:
            for x, y in _samples(it):
                for r, _, c in near:
                    if r[0] <= x <= r[2] and r[1] <= y <= r[3] and not any(
                            w.x0 <= x <= w.x1 and w.y0 <= y <= w.y1 for w in cover):
                        found.setdefault((round(x / 25), round(y / 10)), f"'{c}' at ({x:.0f},{y:.0f})")
    return list(found.values())


def _stroke_path_len(d):
    total = 0.0
    for it in d["items"]:
        op = it[0]
        if op == "l":
            total += math.hypot(it[2].x - it[1].x, it[2].y - it[1].y)
        elif op == "c":
            p0, p1, p2, p3 = it[1], it[2], it[3], it[4]
            chord = math.hypot(p3.x - p0.x, p3.y - p0.y)
            poly = (math.hypot(p1.x - p0.x, p1.y - p0.y)
                    + math.hypot(p2.x - p1.x, p2.y - p1.y)
                    + math.hypot(p3.x - p2.x, p3.y - p2.y))
            total += 0.5 * (chord + poly)
    return total


def _rect_overlaps(a, b, pad=0.0):
    return not (a.x1 < b.x0 - pad or a.x0 > b.x1 + pad or a.y1 < b.y0 - pad or a.y0 > b.y1 + pad)


def _pix_dark_mask(doc, xref, smask):
    """Return (w, h, dark_mask_bool_2d) for an image XObject (numpy-accelerated when available)."""
    pix_rgb = pymupdf.Pixmap(doc, xref)
    if pix_rgb.colorspace is None or pix_rgb.colorspace.n != 3 or pix_rgb.alpha:
        pix_rgb = pymupdf.Pixmap(pymupdf.csRGB, pix_rgb)
    pix_a = pymupdf.Pixmap(doc, smask) if smask else None
    pw, ph = pix_rgb.width, pix_rgb.height
    try:
        import numpy as np
        arr_rgb = np.frombuffer(pix_rgb.samples, dtype=np.uint8).reshape(ph, pix_rgb.stride)[:, : pw * 3].reshape(ph, pw, 3).astype(np.uint16)
        if pix_a is not None:
            a = np.frombuffer(pix_a.samples, dtype=np.uint8).reshape(pix_a.height, pix_a.stride)[:, : pw * pix_a.n : pix_a.n].astype(np.uint16)
            mn_rgb = arr_rgb.min(axis=2)
            comp_min = (255 * (255 - a) + mn_rgb * a) // 255
            mask = (a >= 70) & (comp_min < 175)
        else:
            mask = arr_rgb.min(axis=2) < 175
        return pw, ph, mask
    except ImportError:
        return pw, ph, (pix_rgb, pix_a)


def label_on_ink(page, doc):
    """Characters drawn directly on top of dark ink pixels in an embedded inked figure raster."""
    imgs = page.get_images(full=True)
    if not imgs:
        return []
    rasters = []
    for img in imgs:
        xref, smask = img[0], img[1]
        rects = [r for r in page.get_image_rects(xref) if r.width > 50 and r.height > 35]
        if not rects:
            continue
        try:
            rasters.append((rects, _pix_dark_mask(doc, xref, smask)))
        except Exception:
            continue
    if not rasters:
        return []
    found = {}
    d = page.get_text("dict")
    for b in d.get("blocks", []):
        for ln in b.get("lines", []):
            txt = "".join(s["text"] for s in ln.get("spans", [])).strip()
            if not txt:
                continue
            r = pymupdf.Rect(ln["bbox"])
            if r.height <= 0 or r.width <= 0:
                continue
            cx0 = r.x0 + min(1.0, 0.15 * r.width)
            cx1 = r.x1 - min(1.0, 0.15 * r.width)
            cy0 = r.y0 + 0.25 * r.height
            cy1 = r.y1 - 0.25 * r.height
            if cx1 <= cx0 or cy1 <= cy0:
                continue
            for rects, (pw, ph, mask_or_pix) in rasters:
                for ir in rects:
                    if not (cx0 >= ir.x0 and cx1 <= ir.x1 and cy0 >= ir.y0 and cy1 <= ir.y1):
                        continue
                    px0 = max(0, int((cx0 - ir.x0) / ir.width * pw))
                    px1 = min(pw - 1, int((cx1 - ir.x0) / ir.width * pw))
                    py0 = max(0, int((cy0 - ir.y0) / ir.height * ph))
                    py1 = min(ph - 1, int((cy1 - ir.y0) / ir.height * ph))
                    bw, bh = px1 - px0 + 1, py1 - py0 + 1
                    if bw < 3 or bh < 3:
                        continue
                    if not isinstance(mask_or_pix, tuple):
                        sub = mask_or_pix[py0 : py1 + 1, px0 : px1 + 1]
                        vert_hit = int(sub.sum(axis=0).max()) >= 0.70 * bh
                        frac_hit = int(sub.sum()) > 0.18 * (bw * bh)
                        horiz_need = max(12, int(0.50 * bw))
                        horiz_hit = False
                        if not (vert_hit or frac_hit):
                            for row in sub:
                                if int(row.sum()) >= horiz_need:
                                    # check longest contiguous run in this candidate row
                                    hr = 0
                                    for v in row:
                                        hr = hr + 1 if v else 0
                                        if hr >= horiz_need:
                                            horiz_hit = True
                                            break
                                    if horiz_hit:
                                        break
                    else:
                        pix_rgb, pix_a = mask_or_pix
                        mv_rgb = memoryview(pix_rgb.samples)
                        mv_a = memoryview(pix_a.samples) if pix_a is not None else None
                        col_dark = [0] * bw
                        max_hrun = 0
                        total_dark = 0
                        for y in range(py0, py1 + 1):
                            off_rgb = y * pix_rgb.stride
                            off_a = y * pix_a.stride if pix_a is not None else 0
                            hrun = 0
                            best_row_run = 0
                            for ix, x in enumerate(range(px0, px1 + 1)):
                                idx = off_rgb + x * 3
                                a = mv_a[off_a + x * pix_a.n] if mv_a is not None else 255
                                if a < 70:
                                    dark = False
                                else:
                                    r_c = (255 * (255 - a) + mv_rgb[idx] * a) // 255
                                    g_c = (255 * (255 - a) + mv_rgb[idx + 1] * a) // 255
                                    b_c = (255 * (255 - a) + mv_rgb[idx + 2] * a) // 255
                                    dark = min(r_c, g_c, b_c) < 175
                                if dark:
                                    col_dark[ix] += 1
                                    total_dark += 1
                                    hrun += 1
                                    if hrun > best_row_run:
                                        best_row_run = hrun
                                else:
                                    hrun = 0
                            if best_row_run > max_hrun:
                                max_hrun = best_row_run
                        vert_hit = max(col_dark) >= 0.70 * bh
                        horiz_hit = max_hrun >= max(12, int(0.50 * bw))
                        frac_hit = total_dark > 0.18 * (bw * bh)
                    if vert_hit or horiz_hit or frac_hit:
                        found.setdefault((round(r.x0 / 15), round(r.y0 / 10)), f"'{txt[:45]}' at ({r.x0:.0f},{r.y0:.0f})")
    return list(found.values())


def short_arrow_shafts(page, min_pt=7.0):
    """Flag inked arrowheads whose attached shaft stroke is missing or stubby (< min_pt)."""
    ds = page.get_drawings()
    found = []
    for idx, d in enumerate(ds):
        if not (d["type"] == "fs" and 15 <= len(d["items"]) <= 22
                and d["fill"] is not None and d["fill"] == d["color"]):
            continue
        rc = d["rect"]
        if not (1.2 < max(rc.width, rc.height) < 12.0):
            continue
        shaft_d = None
        if idx >= 1 and ds[idx - 1]["type"] == "s" and ds[idx - 1]["color"] == d["color"]:
            if _rect_overlaps(ds[idx - 1]["rect"], rc, pad=2.5):
                shaft_d = ds[idx - 1]
        if (shaft_d is None and idx >= 4 and ds[idx - 3]["type"] == "fs"
                and 15 <= len(ds[idx - 3]["items"]) <= 22
                and ds[idx - 4]["type"] == "s" and ds[idx - 4]["color"] == d["color"]
                and _rect_overlaps(ds[idx - 4]["rect"], rc, pad=2.5)):
            shaft_d = ds[idx - 4]
        if (shaft_d is None and idx >= 2 and ds[idx - 1]["type"] == "s"
                and _stroke_path_len(ds[idx - 1]) < 6.0
                and not _rect_overlaps(ds[idx - 1]["rect"], rc, pad=2.5)
                and ds[idx - 2]["type"] == "s" and ds[idx - 2]["color"] == d["color"]
                and _rect_overlaps(ds[idx - 2]["rect"], rc, pad=2.5)):
            shaft_d = ds[idx - 2]
        slen = _stroke_path_len(shaft_d) if shaft_d is not None else 0.0
        if slen >= min_pt:
            continue
        # Skip ink guide arrow (~2.8-3.0pt stub accompanied by >=3 circular dots of the same color).
        if slen < 3.5:
            dc = sum(
                1 for dk in ds[max(0, idx - 120):min(len(ds), idx + 120)]
                if dk["type"] == "s" and dk["color"] == d["color"]
                and 0.001 < _stroke_path_len(dk) < 0.05
                and _rect_overlaps(dk["rect"], rc, pad=30.0)
            )
            if dc >= 3:
                continue
        # Skip intentional mid-curve directional arrowheads sitting on >=20pt trajectories.
        cx, cy = (rc.x0 + rc.x1) / 2.0, (rc.y0 + rc.y1) / 2.0
        on_curve = False
        for k, dk in enumerate(ds):
            if k == idx or dk is shaft_d:
                continue
            if dk["type"] == "s" and dk["color"] is not None and not any(it[0] == "re" for it in dk["items"]):
                if _rect_overlaps(dk["rect"], rc, pad=2.0) and _stroke_path_len(dk) >= 20.0:
                    for it in dk["items"]:
                        if it[0] == "l":
                            x1, y1, x2, y2 = it[1].x, it[1].y, it[2].x, it[2].y
                            dx, dy = x2 - x1, y2 - y1
                            l2 = dx * dx + dy * dy
                            t = max(0.0, min(1.0, ((cx - x1) * dx + (cy - y1) * dy) / l2)) if l2 > 0 else 0.0
                            if math.hypot(cx - (x1 + t * dx), cy - (y1 + t * dy)) < 2.2:
                                on_curve = True
                                break
                        elif it[0] == "c":
                            p0, p1, p2, p3 = it[1], it[2], it[3], it[4]
                            for m in range(11):
                                u = m / 10.0
                                v = 1.0 - u
                                bx = v**3 * p0.x + 3 * v**2 * u * p1.x + 3 * v * u**2 * p2.x + u**3 * p3.x
                                by = v**3 * p0.y + 3 * v**2 * u * p1.y + 3 * v * u**2 * p2.y + u**3 * p3.y
                                if math.hypot(cx - bx, cy - by) < 2.2:
                                    on_curve = True
                                    break
                    if on_curve:
                        break
        if not on_curve:
            found.append(f"{slen:.1f}pt shaft at ({rc.x0:.0f},{rc.y0:.0f})")
    return found


def check_pdf(path):
    found = []
    doc = pymupdf.open(path)
    set_geometry(doc)
    pages = [rows(p) for p in doc]
    for i, rs in enumerate(pages):
        n = i + 1
        if not rs:
            continue
        last, first = rs[-1], rs[0]
        prev = rs[-2] if len(rs) > 1 else None
        if i < len(pages) - 1:
            if last["text"].endswith(":") and not last["text"].endswith(("http:", "https:")):
                found.append((n, "trailing-colon-at-bottom", last["text"]))
            elif is_heading(last) and not continues_paragraph(prev, last):
                found.append((n, "heading-at-bottom", last["text"]))
        if i > 0 and first["text"] in ("\u25a1", "\u220e", "\u25a0"):
            found.append((n, "qed-at-top", "end-of-proof box alone at the top of the page"))
        # an idea box may start a page, unless its statement was left on the previous page
        if i > 0 and pages[i - 1] and ends_paragraph(rs) and is_display(pages[i - 1][-1], pages[i - 1]) \
                and continues_sentence(pages[i - 1][-1], first):
            found.append((n, "line-after-display", first["text"][:60]))
        statement_before = i > 0 and any(
            re.match(r"(Theorem|Proposition|Lemma|Corollary)", r["text"].replace(" ", ""))
            for r in pages[i - 1][-4:])
        if statement_before and first["text"].replace(" ", "").startswith("Theidea"):
            found.append((n, "idea-at-top", first["text"]))
        # Split property list / short proof steps leaving (a)/(1.) near bottom of previous page (skip exam question papers)
        if i > 0 and pages[i - 1] and os.path.basename(path) != "exam.pdf" and not any("Problemset" in r["text"].replace(" ", "") or "Hints" in r["text"] for r in pages[i - 1][-12:]):
            prev_tail = [r["text"].strip() for r in pages[i - 1][-8:]]
            ftxt = first["text"].strip()
            if re.match(r"^\([b-z]\)", ftxt) and any(re.match(r"^\(a\)", t) for t in prev_tail):
                found.append((i, "split-list", f"lettered list split across p.{i}->{n}: {ftxt[:60]}"))
            elif re.match(r"^2\.(?![0-9])", ftxt) and any(re.match(r"^(?:1\.(?![0-9])|Proof\.)", t) for t in prev_tail[-4:]):
                found.append((i, "split-list", f"numbered steps split across p.{i}->{n}: {ftxt[:60]}"))
        for r in rs:
            hyphenated = re.search(r"[A-Za-z]-$", r["text"])
            if running_text(r) and r["text"][-1:] in OPERATORS and not hyphenated and r["x1"] > RIGHT - 17:
                found.append((n, "operator-at-end", r["text"][-60:]))
            if running_text(r) and one_line(r) and r["y1"] - r["y0"] > 20.5:
                found.append((n, "tall-inline", r["text"][:70]))
        # Dense prose wall: >= 7 running-text lines of one paragraph with < 5.5pt vertical gap
        is_problem_page = (os.path.basename(path) == "exam.pdf"
                           or any("Problemset" in r["text"].replace(" ", "") or "Hints" in r["text"]
                                  for r in rs[:12]))
        if not is_problem_page:
            run_len, run_start = 0, None
            for idx_w, r in enumerate(rs):
                has_wide_gap = any(b["bbox"][0] - a["bbox"][2] > 28 for a, b in zip(r["spans"], r["spans"][1:]))
                is_prose_row = (running_text(r) and one_line(r) and not has_wide_gap
                                and (r["x1"] - r["spans"][0]["bbox"][0]) > 220)
                if is_prose_row:
                    if run_len == 0:
                        run_len, run_start = 1, r
                    else:
                        prev_r = rs[idx_w - 1]
                        shift = r["spans"][0]["bbox"][0] - prev_r["spans"][0]["bbox"][0]
                        # evan.sty marks a new paragraph by indenting it, or (\noindent) by a bold run-in
                        # heading after a short last line, instead of by vertical space
                        run_in = (any(b in r["spans"][0]["font"] for b in BOLD) and prev_r["x1"] < RIGHT - 17)
                        new_paragraph = 5 <= shift <= 20 or run_in
                        if (r["y0"] - prev_r["y1"]) < 5.5 and abs(shift) <= 36 and not new_paragraph:
                            run_len += 1
                        else:
                            if run_len >= 7:
                                found.append((n, "dense-prose-wall", f"{run_len} dense lines: {run_start['text'][:60]}"))
                            run_len, run_start = 1, r
                else:
                    if run_len >= 7:
                        found.append((n, "dense-prose-wall", f"{run_len} dense lines: {run_start['text'][:60]}"))
                    run_len, run_start = 0, None
            if run_len >= 7:
                found.append((n, "dense-prose-wall", f"{run_len} dense lines: {run_start['text'][:60]}"))
        for d in doc[i].get_drawings():
            rect = d["rect"]
            if d.get("fill") and rect.width > (RIGHT - LEFT) / 2 and rect.height > (BOTTOM - TOP) / 4:
                head = doc[i].get_textbox(pymupdf.Rect(rect.x0, rect.y0, rect.x1, rect.y0 + 16)).replace(" ", "")
                if head.startswith("Theidea"):
                    found.append((n, "long-idea-box", f"{rect.height:.0f}pt tall"))
        for where in label_on_line(doc[i]):
            found.append((n, "label-on-line", where))
        for where in label_on_ink(doc[i], doc):
            found.append((n, "label-on-ink", where))
        for where in short_arrow_shafts(doc[i]):
            found.append((n, "short-arrow-shaft", where))
        for idx_r in range(len(rs) - 1):
            r1, r2 = rs[idx_r], rs[idx_r + 1]
            if r2["y0"] - r1["y1"] > 5:
                continue
            s_end, s_start = r1["spans"][-1], r2["spans"][0]
            # Must be in the same column (skip multicols / multi-column table rows)
            def _has_col_gap(row):
                return any(b["bbox"][0] - a["bbox"][2] > 20 for a, b in zip(row["spans"], row["spans"][1:]))
            if abs(s_start["bbox"][0] - r1["spans"][0]["bbox"][0]) > 80 or _has_col_gap(r1) or _has_col_gap(r2):
                continue
            mono = mono_font
            if mono(s_end["font"]) and mono(s_start["font"]):
                has_prose = any(not mono(s["font"]) and re.search(r"[A-Za-z]{2}", s["text"]) for s in r1["spans"] + r2["spans"])
                if has_prose:
                    et, st = s_end["text"].rstrip(), s_start["text"].lstrip()
                    if (et.count("(") > et.count(")") or et.count("[") > et.count("]")
                            or et.endswith(("(", "[", "{", "=", "==", "!=", "|>", "->"))
                            or st.startswith((")", "]", "}"))):
                        found.append((n, "broken-inline-code", f"{et[-30:]} // {st[:25]}"))
        if i < len(pages) - 1:
            gap = BOTTOM - content_bottom(doc[i])
            nxt = pages[i + 1][0]["text"] if pages[i + 1] else ""
            if gap > (BOTTOM - TOP) / 3 and not nxt.startswith("§"):
                found.append((n, "blank-space", f"{gap:.0f}pt empty; next page starts: {nxt[:40]}"))
        # Undefined cross-references ('??' in rendered PDF text)
        page_txt = doc[i].get_text("text")
        for m in re.finditer(r"(?<![?!])\?\?(?![?!])", page_txt):
            ctx = page_txt[max(0, m.start() - 20):m.end() + 20].replace("\n", " ")
            found.append((n, "undefined-ref", ctx))
        # Text past either edge of the text block (an overfull line or a figure wider than the page), and \figcap 1-2 word widow lines
        for b in doc[i].get_text("dict")["blocks"]:
            blines = b.get("lines", [])
            for bl in blines:
                for s in bl["spans"]:
                    t = s["text"].strip()
                    if t and TOP < s["bbox"][1] and s["bbox"][3] < BOTTOM:
                        if s["bbox"][2] > RIGHT + 3:
                            found.append((n, "right-margin-overflow", f"{s['bbox'][2] - RIGHT:.1f}pt past: {t[:50]}"))
                        elif s["bbox"][0] < LEFT - 3:
                            found.append((n, "left-margin-overflow", f"{LEFT - s['bbox'][0]:.1f}pt past: {t[:50]}"))
            if len(blines) >= 2:
                sizes = [s["size"] for bl in blines for s in bl["spans"] if s["text"].strip()]
                if sizes and max(sizes) <= 9.2 and max(sizes) >= 8.7:
                    x0_prev = blines[-2]["bbox"][0]
                    w_prev = blines[-2]["bbox"][2] - blines[-2]["bbox"][0]
                    w_last = blines[-1]["bbox"][2] - blines[-1]["bbox"][0]
                    last_txt = "".join(s["text"] for s in blines[-1]["spans"]).strip()
                    if abs(x0_prev - (LEFT + 0.05 * (RIGHT - LEFT))) < 6 and w_prev > 0.85 * (RIGHT - LEFT) and 0 < w_last < 65 and len(last_txt.split()) <= 2 and last_txt[-1:] in ".)!?":
                        found.append((n, "figcap-widow", f"{w_last:.1f}pt: {last_txt}"))
    # Figure-drought check on weekly handouts (4+ consecutive interior exposition pages without a figure)
    low = path.lower()
    is_weekly = (os.path.basename(path) in ("handout.pdf", "notes.pdf")) and not any(
        k in low for k in ("finals", "final-review", "review-", "cheat-sheet"))
    if is_weekly and len(doc) >= 6:
        consec = 0
        in_tail = False
        for i in range(1, len(doc)):
            ptxt = doc[i].get_text("text")
            if any(k in ptxt for k in ("Shortcuts", "Problem set", "Exercises", "Extra practice", "Hints", "HW1 ", "HW2 ", "HW3 ", "HW4 ", "HW5 ", "HW6 ", "HW7 ", "HW8 ", "HW9 ", "HW10 ", "HW11 ", "HW12 ", "HW13 ", "HW14 ")):
                in_tail = True
            if in_tail:
                break
            non_rect = sum(1 for d in doc[i].get_drawings()
                           if any(it[0] in ("l", "c") for it in d["items"]) and TOP < d["rect"].y0 and d["rect"].y1 < BOTTOM)
            if non_rect >= 8:
                consec = 0
            else:
                consec += 1
                if consec == 4:
                    found.append((i + 1, "figure-drought", f"4+ consecutive exposition pages without a figure (ending p.{i+1})"))
    return found


INLINE = re.compile(r"(?<![\\$])\$([^$]+)\$(?!\$)")
RELATION = re.compile(r"=|\\le\b|\\ge\b|\\leq|\\geq|<|>|\\ne\b|\\iff|\\implies")
MATRIX = re.compile(r"(?:\\begin\{[bpvBV]?matrix\*?\}|\\begin\{array\}|\\aug\b)(?:(?!\\end).)*?\\\\", re.S)
SMALL3 = re.compile(r"\\begin\{[bpvBV]?smallmatrix\}(?:(?!\\end).)*?\\\\(?:(?!\\end).)*?\\\\", re.S)


def inline_matrix(t):
    """A full-size or augmented matrix with 2 or more rows, or a small matrix with 3 or more
    rows. (A one-row matrix reads as an ordinary list.)"""
    return bool(MATRIX.search(t) or SMALL3.search(t))


# Tall pieces: a fraction that is not two numbers, and a sum, integral or product with an upper
# limit. \\frac12 and \\sum_i a_i are normal in running text and are not counted.
TALL = re.compile(r"\\d?frac(?!\s*(?:\d|\{\d+\})\s*(?:\d|\{\d+\}))|\\(?:sum|int|prod)\s*(?:_(?:\{[^{}]*\}|\\?\w+)\s*)?\^")


def computation(t):
    """An inline formula that belongs in a display: a chain of two or more relations longer
    than 40 characters (a 2x2 small matrix counts as one symbol), or two or more tall
    pieces (sums, integrals, products, fractions that are not two numbers)."""
    short = re.sub(r"\\begin\{[bpvBV]?smallmatrix\}.*?\\end\{[bpvBV]?smallmatrix\}", "M", t, flags=re.S)
    return (len(RELATION.findall(short)) >= 2 and rendered_length(short) > 32) or len(TALL.findall(t)) >= 2


def rendered_length(t):
    """Rough number of characters the formula occupies on the page: a command such as
    \\vv, \\mathsf or \\left counts as nothing, a symbol command (\\lambda, \\cdot) as one."""
    t = re.sub(r"\\(?:vv|mathbf|mathsf|mathrm|operatorname|left|right|bigl|bigr|Bigl|Bigr|,|;|!|quad|qquad|tfrac|dfrac|frac|sqrt)(?![A-Za-z])", "", t)
    t = re.sub(r"\\[A-Za-z]+", "x", t)
    return len(re.sub(r"[{}\s^_]", "", t))


def check_tex(path):
    found = []
    src = open(path).read()
    # blank out displays, comments and verbatim-like code so only inline math is tested
    masked = re.sub(r"(?<!\\)%.*", lambda m: " " * len(m.group()), src)
    masked = re.sub(r"(?<!\\)\\\[.*?(?<!\\)\\\]|\\begin\{(align|equation|gather|multline)\*?\}.*?\\end\{\1\*?\}",
                    lambda m: re.sub(r"[^\n]", " ", m.group()), masked, flags=re.S)
    masked = re.sub(r"\\begin\{(py|rcode|plain|lstlisting)\}.*?\\end\{\1\}",
                    lambda m: re.sub(r"[^\n]", " ", m.group()), masked, flags=re.S)
    # a table of matrices, a figure, or a figure label is a place where an inline matrix belongs
    masked = re.sub(r"\\begin\{(tabular|tikzpicture|fig)\}.*?\\end\{\1\}",
                    lambda m: re.sub(r"[^\n]", " ", m.group()), masked, flags=re.S)
    for m in INLINE.finditer(masked):
        t = m.group(1)
        line = masked.count("\n", 0, m.start()) + 1
        if inline_matrix(t):
            found.append((line, "inline-matrix", t[:70]))
        # inline-computation retired with the old prose rules (writing-core.md; Aaron approved 2026-12-12).
        # Tall or line-breaking inline math is still caught by the tall-inline and broken-inline checks.
        if "\\dfrac" in t:
            found.append((line, "inline-dfrac", t[:70]))
    return found


VAGUE = [re.compile(p) for p in (
    r"\bthe (theorem|proposition|lemma|corollary|result|definition) (above|below|earlier)\b",
    r"\b[Cc]all (this|it) the\b",
    r"\bthe (paragraph|text) (above|below)\b",
    r"\b(first|second|third|fourth|last) consequence\b",
    r"\bthe (first|second|third|last) (item|bullet|paragraph|line) of\b",
    r"\bpart \([a-z]\) of the (\w+ )?(result|rule|lemma|theorem|proposition|formula)\b",
)]
# "the same rule", "the first formula", "the additive identity" refer to the text next to them
NICKNAME = re.compile(r"\bthe (?!(?:same|given|stated|first|second|third|last|following|previous|other|additive|multiplicative)\b)"
                      r"((?:[A-Za-z'-]+ ){1,2})(rule|formula|criterion|test|result|trick|identity)\b(?!\s*\()")
# standard names from other courses that need no box of their own
COMMON = {"product rule", "chain rule", "quotient rule", "sum rule", "power rule", "quadratic formula",
          "cubic formula", "binomial formula", "ratio test", "root test", "integral test", "comparison test",
          "second derivative test", "first derivative test", "triangle inequality", "midpoint rule",
          "parallelogram identity", "parallelogram law", "polarization identity"}


def check_references(path):
    """Disabled: do not police natural prose references."""
    return []


FIGURE = re.compile(r"\\begin\{tikzpicture\}|\\includegraphics")


def figures_in(texts):
    return sum(len(FIGURE.findall(t)) for t in texts)


def check_figures(path):
    """Disabled: comparing figure counts against HEAD blocks approved course-scope trims."""
    return []


# Objective course-policy hygiene checks only (calendar leakage, instructor names, starter files).
BANNED = [(re.compile(p, re.I), kind) for p, kind in (
    (r"\b(?:Optional after the exam|After the final cutoff|after the exam cutoff|Not on Midterm|Not on the Final)\b", "calendar-leakage"),
    (r"\\(?:sub)?section\*?\{[^}]*(?:DeNero|Hammond|Ohm|Massari)[^}]*\}", "instructor-hype-heading: name the technique directly"),
    (r"\bLectures?\s+\d+", "meta-commentary: name the subject, not a lecture"),
    (r"\bProject\s+\d+\b", "meta-commentary: name the program, not a course project"),
    (r"\b(?:Prof\.|Professor)\s", "meta-commentary: do not name an instructor"),
    (r"\b(?:Hammond|DeNero|Hilfinger|Massari)\b", "meta-commentary: do not name an instructor"),
    (r"\bstarter files?\b", "meta-commentary: do not name a starter file"),
    (r"(?<=[.!?:)}] )(?:But |And |So )?(?:What (?:goes|went|can go) wrong|Which ones?|Why so many|Is (?:this|that) (?:a contradiction|a failure|enough|allowed)|"
     r"What made this work|Do we need a new idea|Is it correct|How can that happen|When is that so|What can we use|What is it, then|"
     r"Where do we begin|How do we go on|What should we expect|Is there (?:one|a difference|a faster way))\?", "clipped-question: name the object that is asked about, or state the fact"),
    (r"\b(?:in|of|to) this (?:handout|packet)\b|\bin this (?:sub)?section,? (?:I|we)\b|\blet me tell you\b|\b(?:look at|read) it first\b|\bnow we(?:'re| are) ready\b|\b(?:see|prove|write) (?:it|this)[^.]{0,30} later\b", "meta-commentary: write about the mathematics, not about the handout"),
)]

def _published_exam(path):
    """A transcribed published exam keeps that exam's own sentences."""
    return re.search(r"finals[/\\](?:fa|sp)\d{2}-final[/\\]", path.replace("\\", "/"))


def check_banned(path):
    raw = open(path, encoding="utf-8").read()
    text = re.sub(r"(?<!\\)%.*", lambda m: " " * len(m.group()), raw)
    text = re.sub(r"\\begin\{(py|rcode|sql|plain|lstlisting|gleam|tikzpicture|tikzcd)\}.*?\\end\{\1\}",
                  lambda m: re.sub(r"[^\n]", " ", m.group()), text, flags=re.S)
    found = []
    published = _published_exam(path)
    text = re.sub(r"\\(?:sub)?title\{[^\n]*", lambda m: " " * len(m.group()), text)
    for rx, kind in BANNED:
        if published and ("do not address the reader" in kind or "do not name an instructor" in kind):
            continue
        for m in rx.finditer(text):
            found.append((text.count("\n", 0, m.start()) + 1, kind, m.group(0)))
    for m in re.finditer(r"\\(?:cd|pycd|sqlcd|gleamcd|rcd)\{([^{}]*)\}", text):
        body = m.group(1)
        if re.search(r"\b(?:SELECT|INSERT|UPDATE|DELETE|CREATE|WITH)\b", body) and ";" in body and len(body) >= 18:
            found.append((text.count("\n", 0, m.start()) + 1,
                          "inline-statement: display a full statement in a code block", body[:70]))
    return found


# Titles and labels (Aaron, 2026-12-23: titles read like slogans in every course). A title names the object,
# result or method the way a textbook index does.
TITLE_WORDS = re.compile(
    r"\b(?:at a glance|in disguise|under the hood|big picture|behind the scenes|traps?|gotchas?|pitfalls?|modular|skeletons?|toolkit|toolbox|"
    r"time-savers?|playbook|roadmap|router|recipes?|anatomy|secrets?|magic|tricks?|core|canonical move|instant|fastest|smart|powerful|crucial|"
    r"peel(?:s|ing)?|surviv\w+|kills?|hidden|forces|decides|settles?|matters?|work together|drops?|dropping|undoing|"
    r"one \w+ at a time|source of truth|get(?:ting)? rid of|what we did|the whole (?:story|point)|meets)\b", re.I)
TITLE_CMD = re.compile(r"\\(subtitle|section|subsection|subsubsection)\*?\{")
TITLE_BOX = re.compile(r"\\begin\{(?:theorem|proposition|lemma|corollary|definition|example|longexample|timesaver)\*?\}\[")
TITLE_LABEL = re.compile(r"\\ii\s*(?:\\target\{[^}]*\})?\s*\\textbf\{|\\begin\{howto\}\{")


def _group(s, i):
    close = {"{": "}", "[": "]"}[s[i]]
    depth = brace = 0
    for j in range(i, len(s)):
        if close == "]":
            brace += (s[j] == "{") - (s[j] == "}")
        if s[j] == s[i] and brace == 0:
            depth += 1
        elif s[j] == close and brace == 0:
            depth -= 1
            if depth == 0:
                return s[i + 1:j]
    return ""


def check_titles(path):
    # titles of the instructor's own practice final and review sheet stay as the instructor wrote them
    if _published_exam(path) or re.search(r"math110[/\\]finals[/\\](?:practice-final|review-questions)", path):
        return []
    text = re.sub(r"(?<!\\)%.*", "", open(path, encoding="utf-8").read())
    found = []
    for rx, heading in ((TITLE_CMD, True), (TITLE_BOX, False), (TITLE_LABEL, False)):
        for m in rx.finditer(text):
            title = " ".join(_group(text, m.end() - 1).split())
            words = re.sub(r"\\(?:cd|pycd|sqlcd|gleamcd|rcd)\{[^{}]*\}|\$[^$]*\$|\\[ix]link\{[^{}]*\}(?:\{[^{}]*\})*", " ", title)
            line = text.count("\n", 0, m.start()) + 1
            if re.match(r"R\d+\.", title):
                continue
            hit = TITLE_WORDS.search(words)
            if hit:
                found.append((line, "slogan-title: name the object, result or method", f"{hit.group(0)!r} in {title[:80]}"))
            elif heading and "?" in words:
                found.append((line, "question-title: name the topic", title[:80]))
            elif heading and m.group(1) != "subtitle" and re.search(r"[a-z)]: +[a-z`]", words) and len(words.split()) > 4:
                found.append((line, "label-and-gloss-title: name the topic without an explanation after a colon", title[:80]))
    return found


# Every figure element is inked (standard, Figures: "Every element inked" and "Every label readable on its own").
PICTURE = re.compile(r"\\begin\{(tikzpicture|tikzcd|axis)\}.*?\\end\{\1\}", re.S)
INKED = re.compile(r"\bink[ ]|\bink\b|fig(?:axis|vec|vecsub|box|panel|guide|dot)\b|InkStroke")
OPTS = r"(\[(?:[^\[\]]|\[[^\]]*\])*\])?"
INK_RULES = [
    (re.compile(r"\\node\s*" + OPTS), "label-box"),
    (re.compile(r"\\(?:fill|filldraw)\b[^;]*?\bcircle\b"), "raw-dot: use plot[only marks,mark=inkdot]"),
    (re.compile(r"mark\s*=\s*(?:\*|o|x|\+|square\*?|triangle\*?|diamond\*?|pentagon\*?|otimes\*?|oplus\*?|asterisk|star|\|)\s*[,\]}]"),
     "raw-mark: use mark=inkdot or mark=inkring"),
    (re.compile(r"(?<!ink )\b(?:densely |loosely )?(?:dashed|dotted)\b(?! dots)"), "dash: use ink guide or ink dotted"),
    (re.compile(r"-latex\b|\blatex-|>=\s*latex|>=\s*stealth|\{Latex\b|\bTriangle\b|-\{?To\b|>=\s*\{?To\b|\bstealth-|-stealth\b|Straight Barb"),
     "foreign-arrow-tip: use the inked Stealth"),
    (re.compile(r"text\s*=\s*(?:gray|lightgray|black!(?:[0-7]?\d)\b)|\\textcolor\{(?:gray|lightgray|black!(?:[0-7]?\d))\}|\\color\{(?:gray|lightgray|black!(?:[0-7]?\d))\}"),
     "pale-label: label text must be full strength"),
    (re.compile(r"\\(?:draw|addplot\+?)\s*" + OPTS + r"[^;]*;", re.S), "plain-stroke"),
    (re.compile(r"\\path\s*" + OPTS + r"[^;]*;", re.S), "plain-path"),
]
# Styles that draw (node shapes, edges) must carry an ink style; checked over the whole file.
STYLE = re.compile(r"([\w ]+)/\.(?:append )?style\s*=\s*\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}")


def check_ink(path):
    text = re.sub(r"(?<!\\)%.*", "", open(path, encoding="utf-8").read())
    found = []
    for pic in PICTURE.finditer(text):
        seg, base = pic.group(0), pic.start()
        for rx, kind in INK_RULES:
            for m in rx.finditer(seg):
                opt = m.group(1) if rx.groups else ""
                opt = opt or ""
                if kind == "label-box":
                    # A filled node is a label on a white (or coloured) patch unless it is an outlined box or a dot.
                    if not re.search(r"\bfill\s*=\s*(?!none)", opt) or re.search(
                            r"\bdraw\b(?!\s*=\s*none)|figbox|figpanel|ink v3 stroke|figdot|\bcircle\b|minimum size", opt):
                        continue
                    kind_out = "label-box: put the label on a \\InkLabel halo, not a filled rectangle"
                elif kind == "plain-path":
                    whole = m.group(0)
                    if not (re.search(r"->|<-|\bdraw\b(?!\s*=\s*none)", opt) or re.search(r"\bedge\b", whole)) or INKED.search(opt):
                        continue
                    if re.search(r"\bedge\b", whole) and not re.search(r"->|<-|\bdraw\b", opt) and not re.search(r"edge\s*\[[^\]]*(->|<-|draw)", whole):
                        continue
                    kind_out = "plain-path: drawn path or edge without an ink style"
                elif kind == "plain-stroke":
                    whole = m.group(0)
                    if INKED.search(opt) or re.search(r"only marks", whole) and re.search(r"mark\s*=\s*ink", whole):
                        continue
                    if re.search(r"draw\s*=\s*none", opt) and not re.search(r"\\draw", whole[:6]):
                        continue
                    kind_out = "plain-stroke: use \\InkStroke, ink plot, ink arrow or another ink style"
                else:
                    kind_out = kind
                found.append((text.count("\n", 0, base + m.start()) + 1, kind_out, m.group(0)[:80].replace("\n", " ")))
    for m in STYLE.finditer(text):
        body = m.group(2)
        if re.search(r"\bdraw\b(?!\s*=\s*none)", body) and not INKED.search(body) and not INKED.search(m.group(1)):
            found.append((text.count("\n", 0, m.start()) + 1, "plain-style: a style that draws needs an ink style",
                          m.group(0)[:80]))
    found += check_box_arrows(text)
    return found


FRAMES = re.compile(r"figbox|figpanel|\bdraw\b(?!\s*=\s*none)")


def check_box_arrows(text):
    """Arrows that start or end on a framed node need shorten <= / shorten >= clearance (standard: box-to-box arrows)."""
    found = []
    for pic in re.finditer(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", text, re.S):
        seg = pic.group(0)
        framed_styles = {m.group(1).strip() for m in STYLE.finditer(seg) if FRAMES.search(m.group(2))}
        boxes = set()
        for m in re.finditer(r"\\node\s*" + OPTS + r"\s*\((\w+)\)", seg):
            o = m.group(1) or ""
            if FRAMES.search(o) or any(re.search(r"(^|[\[,])\s*" + re.escape(s) + r"\s*[,\]]", o) for s in framed_styles):
                boxes.add(m.group(2))
        if not boxes:
            continue
        for m in re.finditer(r"\\(?:draw|InkStroke|PacketInkPath|path)\s*" + OPTS + r"\s*\{?([^;]*?)(?:\}\s*$|;|\}\s*\n)", seg, re.M):
            o, body = m.group(1) or "", m.group(2)
            if not re.search(r"->|<-|arrow|Stealth|figvec", o):
                continue
            start = re.match(r"\s*\((?:\[[^\]]*\])?(\w+)(?:\.[\w ]+)?\)", body)
            end = re.findall(r"\((?:\[[^\]]*\])?(\w+)(?:\.[\w ]+)?\)\s*$", body.strip().rstrip("}").strip())
            where = text.count("\n", 0, pic.start() + m.start()) + 1
            if end and end[-1] in boxes and not re.search(r"shorten\s*>", o):
                found.append((where, "arrow-touches-box: add shorten >=3pt", body.strip()[:80]))
            if start and start.group(1) in boxes and not re.search(r"shorten\s*<", o):
                found.append((where, "arrow-leaves-box-border: add shorten <=3pt", body.strip()[:80]))
    return found


_COURSE_WEEKS_CACHE = {}


def _course_weeks(tex_path):
    """Map week number -> folder name for the course owning tex_path (if it has a handouts/ tree)."""
    norm = os.path.abspath(tex_path).replace("\\", "/")
    m = re.search(r"(.+?/semesters/[^/]+/[^/]+)/", norm)
    if not m:
        return {}, None
    course_dir = m.group(1)
    if course_dir not in _COURSE_WEEKS_CACHE:
        wm = {}
        for h in sorted(glob.glob(os.path.join(course_dir, "handouts", "*", "handout.tex"))):
            folder = os.path.basename(os.path.dirname(h))
            try:
                head = open(h, encoding="utf-8").read(2000)
            except OSError:
                continue
            tm = re.search(r"\\title\{[^}]*Week(?:~|\s+)(\d+)", head)
            if tm:
                wm[int(tm.group(1))] = folder
        _COURSE_WEEKS_CACHE[course_dir] = wm
    wm = _COURSE_WEEKS_CACHE[course_dir]
    folder = os.path.basename(os.path.dirname(norm))
    this_week = next((n for n, f in wm.items() if f == folder), None)
    return wm, this_week


_LINK_STRIP = re.compile(
    r"\\(?:xlink\{[^}]*\}\{[^}]*\}\{[^}]*\}\{[^}]*\}|xweek\{[^}]*\}\{[^}]*\}\{[^}]*\}|href\{[^}]*\}\{[^}]*\}|ilink\{[^}]*\}\{[^}]*\})"
)
_WEEK_REF = re.compile(r"\bWeeks?(?:~| )(\d+)(?:\s*[-–—]+\s*(\d+))?\b")


def check_unlinked_weeks(path):
    """Flag bare Week N references in prose when a handout folder for that week exists in the course."""
    wm, this_week = _course_weeks(path)
    if not wm:
        return []
    found = []
    for i, line in enumerate(open(path, encoding="utf-8"), 1):
        s = line.split("%")[0]
        if any(tok in s for tok in (r"\title{", r"\subtitle{", r"\section", r"\subsection", r"\subsubsection", r"\cardhead", r"\sheetbar")):
            continue
        if "covering Weeks~1--15" in s or "Weeks~1--7" in s:
            continue
        cleaned = _LINK_STRIP.sub("", s)
        for m in _WEEK_REF.finditer(cleaned):
            w1 = int(m.group(1))
            w2 = int(m.group(2)) if m.group(2) else None
            if w1 == this_week and w2 is None:
                continue
            if w1 in wm or (w2 is not None and w2 in wm):
                found.append((i, "unlinked-week-ref", f"{m.group(0)}: {s.strip()[:60]}"))
    return found


_CHOPPY_COLON = re.compile(
    r"(?:^|[.?!]\s+|\\ii\s+|\\noindent\s+)(?:\\(?:textbf|emph)\{)?\s*"
    r"(?:Test it|Try it|By hand(?:,\s*[^:.?!]{1,25})?|Check(?: it| directly)?|Sanity check|Quick check|Direct check|Edge inputs?|Edge cases?|Result|Reason|Why|Takeaway|Bottom line)\s*:(?:\})?",
    re.I,
)


def check_colon_tics(path):
    """Disabled: do not police natural human colons."""
    return []


def _extract_braced_args(text, cmd):
    """Yield (start_pos, inner_text) for \\cmd{...} handling nested braces."""
    pat = re.compile(r"\\" + re.escape(cmd) + r"\s*\{")
    for m in pat.finditer(text):
        i = m.end()
        depth = 1
        while i < len(text) and depth > 0:
            ch = text[i]
            if ch == "\\" and i + 1 < len(text):
                i += 2
                continue
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            i += 1
        if depth == 0:
            yield m.start(), text[m.end() : i - 1]


def _visible_caption_text(raw):
    s = raw
    for _ in range(3):
        s = re.sub(r"\\(?:xlink)\{[^{}]*\}\{[^{}]*\}\{[^{}]*\}\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\(?:ilink|xweek|href|hyperlink)\{[^{}]*\}(?:\{[^{}]*\})?\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\hyperref\[[^\]]*\]\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\(?:textbf|emph|cd|vocab|texttt|mathrm)\{([^{}]*)\}", r"\1", s)
    return " ".join(s.split())


EXTERNAL_TERMS = [
    ("level set", re.compile(r"\blevel\s+sets?\b", re.I)),
    ("level line", re.compile(r"\blevel\s+lines?\b", re.I)),
    ("involution", re.compile(r"\binvolutions?\b", re.I)),
    ("hyperbola", re.compile(r"\bhyperbolas?\b", re.I)),
    ("parabola", re.compile(r"\bparabolas?\b", re.I)),
    ("asymptote", re.compile(r"\basymptotes?\b", re.I)),
    ("linear predictor", re.compile(r"\blinear\s+predictors?\b", re.I)),
    ("Frobenius norm", re.compile(r"\bFrobenius\s+norm\b", re.I)),
    ("C3 linearization", re.compile(r"\bC3\s+linearization\b", re.I)),
    ("Rayleigh", re.compile(r"\bRayleigh\b", re.I)),
    ("Intermediate Value Theorem", re.compile(r"\bIntermediate\s+Value\s+Theorem\b", re.I)),
    ("Extreme Value Theorem", re.compile(r"\bExtreme\s+Value\s+Theorem\b", re.I)),
    ("Mean Value Theorem", re.compile(r"\bMean\s+Value\s+Theorem\b", re.I)),
    ("Rolle's theorem", re.compile(r"\bRolle(?:'s)?\s+theorem\b", re.I)),
    ("Cauchy sequence", re.compile(r"\bCauchy\s+sequences?\b", re.I)),
    ("uniformly continuous", re.compile(r"\buniform(?:ly)?\s+continu(?:ous|ity)\b", re.I)),
    ("Bolzano-Weierstrass", re.compile(r"\bBolzano\b|\bWeierstrass\b", re.I)),
    ("Gramian", re.compile(r"\bGramians?\b", re.I)),
    ("Hermitian", re.compile(r"\bHermitian\b", re.I)),
    ("Hilbert space", re.compile(r"\bHilbert\s+spaces?\b", re.I)),
    ("Banach space", re.compile(r"\bBanach\s+spaces?\b", re.I)),
    ("homeomorphism", re.compile(r"\bhomeomorphi(?:c|sms?)\b", re.I)),
    ("diffeomorphism", re.compile(r"\bdiffeomorphi(?:c|sms?)\b", re.I)),
    ("Sylvester", re.compile(r"\bSylvester\b", re.I)),
    ("Cholesky", re.compile(r"\bCholesky\b", re.I)),
    ("Courant-Fischer", re.compile(r"\bCourant\b", re.I)),
    ("Weyl", re.compile(r"\bWeyl\b", re.I)),
    ("Bezout", re.compile(r"\bB(?:e|é)zout\b", re.I)),
    ("Chinese Remainder Theorem", re.compile(r"\bChinese\s+Remainder\b", re.I)),
    ("Euler's totient", re.compile(r"\bEuler(?:'s)?\s+totient\b", re.I)),
    ("Fermat's little theorem", re.compile(r"\bFermat(?:'s)?\s+little\b", re.I)),
    ("Dirichlet", re.compile(r"\bDirichlet\b", re.I)),
    ("Mantel's theorem", re.compile(r"\bMantel\b", re.I)),
    ("Turan's theorem", re.compile(r"\bTur(?:a|á)n\b", re.I)),
    ("bipartite", re.compile(r"\bbipartite\b", re.I)),
    ("Gibbs phenomenon", re.compile(r"\bGibbs\b", re.I)),
    ("hypergeometric", re.compile(r"\bhypergeometric\b", re.I)),
    ("Lipschitz", re.compile(r"\bLipschitz\b", re.I)),
    ("Picard", re.compile(r"\bPicard\b", re.I)),
    ("Wronskian", re.compile(r"\bWronskian\b", re.I)),
    ("blocked randomization", re.compile(r"\bblocked\s+randomization\b", re.I)),
    ("breadth-first search", re.compile(r"\bbreadth-first\s+search\b", re.I)),
    ("piecewise smooth", re.compile(r"\bpiecewise\s+smooth\b", re.I)),
    ("causal consistency", re.compile(r"\bcausal\s+consistency\b", re.I)),
    ("falsy/truthy", re.compile(r"\b(?:falsy|truthy)\b", re.I)),
    ("heat equation", re.compile(r"\bheat\s+equations?\b", re.I)),
    ("wave equation", re.compile(r"\bwave\s+equations?\b", re.I)),
    ("Laplace's equation", re.compile(r"\bLaplace(?:'s)?\s+equation\b", re.I)),
    ("separation of variables", re.compile(r"\bseparat(?:e|ing|ion\s+of)\s+variables\b", re.I)),
    ("partial differential equation", re.compile(r"\b(?:PDEs?|partial\s+differential\s+equations?)\b")),
    ("eigenfunction", re.compile(r"\beigenfunctions?\b", re.I)),
    ("boundary condition", re.compile(r"\bboundary\s+conditions?\b", re.I)),
    ("Laplace transform", re.compile(r"\bLaplace\s+transforms?\b", re.I)),
    ("Fourier transform", re.compile(r"\bFourier\s+transforms?\b", re.I)),
    ("Dirac delta", re.compile(r"\bDirac\s+delta\b", re.I)),
    ("convolution", re.compile(r"\bconvolutions?\b", re.I)),
    ("Markov chain", re.compile(r"\bMarkov\s+chains?\b", re.I)),
]


_AI_SLOP_RX = re.compile(
    r"\b(?:delve|delves|delved|delving|tapestry|tapestries|seamlessly|crucially|"
    r"paramount|testament|beacon|unleash\w*|unlock(?:s|ing)|illuminat\w+|"
    r"underscor\w+|elevate[sd]?|harness\w+|merely|silently|quietly|"
    r"straightforward|nuanced|intricate|foster|leverage|utilize|facilitate|"
    r"empower|streamline|multifaceted|meticulous|transformative|embark|"
    r"supercharge|ever-evolving|cutting-edge|paradigm)\b"
    r"|\b(?:the\s+punchline\s+is|worth\s+naming|at\s+its\s+core|here'?s\s+the\s+thing|"
    r"let'?s\s+dive|let me be clear|the key point is|this distinction matters|"
    r"in other words|in conclusion|plays a vital role|pivotal moment|"
    r"going forward|when it comes to|in today'?s world|the reality is|the truth is|"
    r"as you can see|breaking down every|"
    r"the\s+actual\s+question|the\s+part\s+that\s+matters)\b"
    r"|\bnot\s+just\b|\bdoes\s+not\s+just\b|\bdoesn't\s+just\b",
    re.I,
)
_AI_AGENCY_RX = re.compile(
    r"\b(?:knocks?\s+[^.\n]{1,35}\s+off|collapses?\s+to|pins?\s+down|"
    r"locks?\s+(?:the|each|every)|forbids?\s+mixing|swallows?\s+|"
    r"sees\s+derivatives|misses\s+the\s+jump|misses\s+jumps)\b",
    re.I,
)
_QBOX_AGENCY_RX = re.compile(r"\b(?:sees|hides|forgets|knocks|pins\s+down|locks|collapses|forbids|swallows)\b", re.I)
_QBOX_PART_RX = re.compile(r",\s*(?:giving|yielding|forcing|leaving|hiding)\b")
_WHY_PROMPT_RX = re.compile(r"^(?:Why|How)\b", re.I)
_QBOX_METHOD_LEAP_RX = re.compile(
    r"\b(?:what|which)\s+"
    r"(?:(?!(?:extensions?|trial\s+forms?|constructions?|procedures?|techniques?|methods?|ansatz|substitutions?)\b)"
    r"(?:\\[a-zA-Z]+|\$[^$]*\$|[A-Za-z-]+)\s+){0,8}"
    r"(?:extensions?|trial\s+forms?|constructions?|procedures?|techniques?|methods?|ansatz|substitutions?)\b"
    r"[^?]{0,90}\b(?:produces?|fixes|resolves|yields|gives|solves)\b",
    re.I,
)
_UNMOTIVATED_REMEDY_RX = re.compile(
    r"^(?:Extending|Applying|Using)\b(?:(?!\b(?:because|since|so that)\b).){0,220}\b(?:resolves|fixes|answers)\b",
    re.I,
)
_QBOX_JARGON_RX = re.compile(
    r"\b[Ww]hat\s+(?:principled|systematic|mechanical|structured|canonical|coordinate-free|"
    r"broader|exact|single|two|three|algebraic)\s+"
    r"(?:strategy|workflow|correspondence|construct|pattern|patterns|check|critique|"
    r"mechanism|pipeline|test|condition|construction|practices?|staircase\s+form|procedure)\b"
    r"|\b(?:local\s+polynomial\s+probe|single-point\s+probe|infinite\s+coupled\s+system|"
    r"skewed\s+generators?|coordinate\s+extractor|pre-group\s+row\s+filtering|"
    r"matrix-driven\s+geometric\s+maps|minimal\s+generating\s+set|"
    r"raises\s+the\s+question\s+whether|single\s+matrix\s+framework)\b",
    re.I,
)


def check_notation_and_captions(path):
    """Flag noncanonical Math 110 notation, technical TikZ figure defects, and draft leaks."""
    raw = open(path, encoding="utf-8").read()
    no_comments = re.sub(r"(?<!\\)%.*", lambda m: " " * len(m.group()), raw)
    lines = no_comments.splitlines()
    found = []
    norm = os.path.abspath(path).replace("\\", "/").lower()

    # 1. Canonical Math 110 notation (\nul and \range instead of \ker and \im, unless \im is imaginary part).
    if "/math110/" in norm:
        has_im_imag = bool(re.search(r"\\DeclareMathOperator\*?\{\\im\}\{Im\}", no_comments))
        for i, ln in enumerate(lines, 1):
            if re.search(r"\\ker\b", ln):
                found.append((i, "noncanonical-notation: use \\nul instead of \\ker in Math 110", ln.strip()[:80]))
            if not has_im_imag and re.search(r"\\im\b", ln):
                found.append((i, "noncanonical-notation: use \\range instead of \\im in Math 110", ln.strip()[:80]))

    # 2. Objective TikZ technical geometry checks.
    swatch_rx = re.compile(
        r"\\InkStroke(?:\[[^\]]*\])?\{\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\)\s*--\s*\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\)\}"
        r"\s*\n\s*\\node\[[^\]]*\banchor\s*=\s*west\b[^\]]*\]\s*at\s*\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\)",
        re.M,
    )
    for tm in re.finditer(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", no_comments, re.S):
        tbody = tm.group(0)
        for nm in re.finditer(r"\\node(?:\s*\[([^\]]*)\])?(?:\s*\([^)]*\))?(?:\s*at\s*\([^)]*\))?\s*\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}\s*;", tbody, re.S):
            nbody = nm.group(2).strip()
            clean_unwrapped = re.sub(r"\\InkLabel(?:\[[^\]]*\])?\{((?:[^{}]|\{[^{}]*\})*)\}", r"\1", nbody)
            vis_n = _visible_caption_text(clean_unwrapped)
            nln = no_comments.count("\n", 0, tm.start() + nm.start()) + 1
            if not any(k in nbody for k in ("matrix}", "tabular}", "cases}")):
                parts = [pt.strip() for pt in re.split(r"\\\\(?:\[[^\]]*\])?", clean_unwrapped)]
                if len(parts) >= 2 and (any(re.match(r"^\$?\s*[=+\-<>\u2264\u2265]", pt) for pt in parts[1:]) or any(re.search(r"[=+\-]\s*\$?$", pt) for pt in parts[:-1])):
                    found.append((nln, "tikz-split-eq: do not split an equation across \\\\ in a figure label", vis_n[:80]))
            if re.match(r"^\([a-d]\)\s+", vis_n):
                clean_math = re.sub(r"\\begin\{[bpvBV]?(?:small)?matrix\}.*?\\end\{[bpvBV]?(?:small)?matrix\}", "", nbody, flags=re.S)
                if r"\\" in clean_math or len(vis_n) > 55:
                    found.append((nln, f"cramped-panel-label ({len(vis_n)}ch)", vis_n[:80]))
        tln = no_comments.count("\n", 0, tm.start()) + 1
        if re.search(r"ybar interval", tbody) and not re.search(r"x tick label as interval\s*=\s*false", tbody):
            found.append((tln, "ybar-interval-ticks: add 'x tick label as interval=false' so ticks sit on bin edges", ""))
        for mm in re.finditer(r"\\node\s*\[[^\]]*pattern\s*=\s*inkgrain", tbody):
            found.append((no_comments.count("\n", 0, tm.start() + mm.start()) + 1, "grain-on-node: pattern=inkgrain on a \\node is hidden by the stroke style; shade with \\path[pattern=inkgrain] on the node rectangle", mm.group(0)[:80]))
        for mm in re.finditer(r"\\addplot\s*\[([^\]]*)\]", tbody):
            opts = mm.group(1)
            if re.search(r"pattern\s*=\s*inkgrain", opts) and re.search(r"\\?ink line|draw\s*=\s*none", opts):
                found.append((no_comments.count("\n", 0, tm.start() + mm.start()) + 1, "grain-on-area: ink line/draw=none plus pattern=inkgrain fills nothing; use \\path[pattern=inkgrain] plot ... -- cycle", mm.group(0)[:80]))
        bare_tags = list(re.finditer(r"\{\\InkLabel\{\([a-d]\)\}\}", tbody))
        if bare_tags:
            for tn in re.finditer(r"\\node\[[^\]]*anchor\s*=\s*south\b[^\]]*\][^;]*?\{\\InkLabel(?:\[[^\]]*\])?\{(.*?)\}\}\s*;", tbody):
                txt = re.sub(r"\$[^$]*\$", "", tn.group(1))
                if re.search(r"[A-Za-z]{4,}", txt):
                    bln = no_comments.count("\n", 0, tm.start() + bare_tags[0].start()) + 1
                    found.append((bln, "split-panel-title: one '(a) Title' line under each panel, not a title above plus a bare (a)", tn.group(1)[:80]))
                    break
        for sm in swatch_rx.finditer(tbody):
            x1, y1, x2, y2, nx, ny = (float(g) for g in sm.groups())
            if abs(y1 - y2) < 1e-6 and 0.12 <= abs(x2 - x1) <= 0.70 and abs(ny - y1) <= 0.08 and 0 <= nx - max(x1, x2) <= 0.35:
                sln = no_comments.count("\n", 0, tm.start() + sm.start()) + 1
                found.append((sln, "redundant-legend-swatch: use colored \\InkLabel beside curves instead", sm.group(0).splitlines()[0][:80]))

    # 3. Scratch-pad / repository-meta / answer-key leaks outside code blocks.
    prose = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", lambda m: "\n" * m.group().count("\n"), no_comments, flags=re.S)
    nocode = re.sub(r"\\begin\{(py|rcode|sql|plain|lstlisting|gleam)\}.*?\\end\{\1\}",
                    lambda m: "\n" * m.group().count("\n"), prose, flags=re.S)
    leak_rx = re.compile(r"\?\s*Wait:|included in the repository|past-due review material|\(true\)\.")
    for i, ln in enumerate(nocode.splitlines(), 1):
        if leak_rx.search(ln):
            found.append((i, "draft-or-repo-leak", ln.strip()[:80]))
    return found


def check_local_styles(path):
    """Flag page and box styling in a packet: evan.sty and templates/handout.sty own both (handout standard, Section 5)."""
    raw = open(path, encoding="utf-8").read()
    if not re.search(r"\\usepackage(\[[^]]*\])?\{handout\}", raw):
        return []
    text = re.sub(r"(?<!\\)%.*", "", raw)
    preamble = text.split("\\begin{document}")[0]
    found = []
    msg = "local-box-style: use a box from templates/handout.sty (evan.sty palette); a packet defines no box or page style"
    for m in re.finditer(r"\\(?:mdfdefinestyle|newtcolorbox|tcbset)\b|\\(?:re)?newenvironment\{[^}]*\}[^\n]*\b(?:mdframed|tcolorbox)\b", text):
        found.append((text.count("\n", 0, m.start()) + 1, msg, m.group(0)[:60]))
    for m in re.finditer(r"\\(?:usepackage(?:\[[^]]*\])?\{geometry\}|geometry\{|linespread\{|hypersetup\{|setlength\{\\par(?:skip|indent)\})", preamble):
        found.append((preamble.count("\n", 0, m.start()) + 1, msg, m.group(0)[:60]))
    return found


def check_bold_math(path):
    """Flag \\mathbf around a whole expression: it sets variables upright and breaks accents such as \\widetilde. Bold an answer with \\boldsymbol."""
    text = re.sub(r"(?<!\\)%.*", "", open(path, encoding="utf-8").read())
    found = []
    for m in re.finditer(r"\\mathbf\{", text):
        i, depth = m.end(), 1
        while depth and i < len(text):
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        inner = text[m.end():i - 1]
        if len(inner) > 3 and not re.fullmatch(r"[A-Za-z0-9]+", inner):
            found.append((text.count("\n", 0, m.start()) + 1,
                          "bold-math: \\mathbf on an expression sets it upright and breaks accents; use \\boldsymbol",
                          inner[:60]))
    return found


# Student-facing Stat 20 R may use only calls from the Fall 2026 notes.
# Hidden graders (tests.R, browser CHECKS) and the browser prelude are exempt.
_STAT20_BANNED_R = (
    (re.compile(r"\bunname\s*\("), "unname"),
    (re.compile(r"\bas\.integer\s*\("), "as.integer"),
    (re.compile(r"\bas\.numeric\s*\("), "as.numeric"),
    (re.compile(r"\bwhich\.min\s*\("), "which.min"),
    (re.compile(r"\bwhich\.max\s*\("), "which.max"),
    (re.compile(r"\bseq_len\s*\("), "seq_len"),
    (re.compile(r"\bseq_along\s*\("), "seq_along"),
    (re.compile(r"\banti_join\s*\("), "anti_join"),
    (re.compile(r"\brow_number\s*\("), "row_number"),
    (re.compile(r"\bmatch\s*\("), "match"),
    (re.compile(r"(?<![\w.])I\s*\("), "I"),
    (re.compile(r"\bfor\s*\("), "for"),
)


def _stat20_hits(code):
    hits = []
    for rx, name in _STAT20_BANNED_R:
        for m in rx.finditer(code):
            hits.append((code.count("\n", 0, m.start()) + 1, name, m.group(0)))
    return hits


def _js_string_at(text, key, start_at):
    needle = f'"{key}": "'
    j = text.find(needle, start_at)
    if j < 0:
        return None
    start = j + len(needle)
    k = start
    while k < len(text):
        if text[k] == "\\":
            k += 2
            continue
        if text[k] == '"':
            break
        k += 1
    return j, start, k


def check_stat20_course_r(root):
    """Flag student-facing Stat 20 R that the Fall 2026 notes do not use."""
    import html as html_lib
    import json
    from pathlib import Path

    root = Path(root)
    stat = root / "semesters" / "2026-fall" / "stat20"
    if not stat.is_dir():
        return []
    found = []

    def add(path, line, name):
        rel = path.relative_to(root).as_posix()
        found.append((rel, line, "stat20-course-r",
                      f"{name} is not a Fall 2026 Stat 20 call; use the notes' pipeline"))

    for path in stat.rglob("*.R"):
        if path.name == "tests.R" or "__pycache__" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for line, name, _ in _stat20_hits(text):
            add(path, line, name)

    for path in stat.rglob("*.html"):
        raw = path.read_text(encoding="utf-8")
        for m in re.finditer(r'<code class="language-r">(.*?)</code>', raw, re.S):
            code = html_lib.unescape(m.group(1))
            base = raw.count("\n", 0, m.start())
            for line, name, _ in _stat20_hits(code):
                add(path, base + line, name)
        for key in ("starter", "solution"):
            pos = 0
            while True:
                hit = _js_string_at(raw, key, pos)
                if hit is None:
                    break
                _j, start, end = hit
                code = json.loads('"' + raw[start:end] + '"')
                base = raw.count("\n", 0, start)
                for line, name, _ in _stat20_hits(code):
                    add(path, base + line, name)
                pos = end + 1

    for path in stat.rglob("*.tex"):
        raw = path.read_text(encoding="utf-8")
        for m in re.finditer(r"\\begin\{rcode\}(.*?)\\end\{rcode\}", raw, re.S):
            base = raw.count("\n", 0, m.start())
            for line, name, _ in _stat20_hits(m.group(1)):
                add(path, base + line, name)
        for m in re.finditer(r"\\(?:rcd@((?:[^@]|@@)*)@|cd\{([^{}]*)\})", raw):
            body = m.group(1) if m.group(1) is not None else m.group(2)
            body = body.replace("@@", "@")
            line = raw.count("\n", 0, m.start()) + 1
            for _ln, name, _ in _stat20_hits(body):
                add(path, line, name)

    return found


_DEST_CACHE = {}


def _destinations(tex_path):
    """Named destinations a packet defines (\\target, \\hypertarget, \\label), or None if the file is missing."""
    if tex_path not in _DEST_CACHE:
        try:
            s = open(tex_path, encoding="utf-8").read()
        except FileNotFoundError:
            _DEST_CACHE[tex_path] = None
        else:
            _DEST_CACHE[tex_path] = {
                a or b for a, b in re.findall(r"\\(?:hyper)?target\{([^}]*)\}|\\label\{([^}]*)\}", s)
            }
    return _DEST_CACHE[tex_path]


def check_links(path):
    """Flag links that cannot land on what they cite (handout standard, Section 2: name and link every cited result).

    broken-link: an \\xlink destination missing from the linked week's handout, or an \\ilink/\\hyperref/\\hyperlink
    destination missing from this file. prereq-week-link: a Prerequisites item that links only to the first page of a
    week (\\xweek) instead of to the result it restates."""
    raw = open(path, encoding="utf-8").read()
    if not re.search(r"\\usepackage(\[[^]]*\])?\{handout\}", raw):
        return []
    text = re.sub(r"(?<!\\)%.*", "", raw)
    line = lambda pos: text.count("\n", 0, pos) + 1
    found = []
    norm = path.replace("\\", "/")
    k = norm.find("semesters/")
    sem_root = None
    if k >= 0:
        parts = norm[k:].split("/")
        if len(parts) > 2:
            sem_root = norm[: k] + "/".join(parts[:2])
    if sem_root:
        for m in re.finditer(r"\\xlink\{([^}#]*)\}\{([^}#]*)\}\{([^}#]*)\}", text):
            course, week, dest = m.groups()
            dests = None
            for kind in ("handouts", "finals"):
                d = _destinations(os.path.join(sem_root, course, kind, week, "handout.tex"))
                if d is not None:
                    dests = d
                    break
            if dests is None or dest not in dests:
                found.append((line(m.start()), "broken-link: the linked handout has no destination with this name", f"{week}#{dest}"))
    else:
        k_src = norm.find("/src/")
        if k_src >= 0:
            src_root = norm[:k_src] + "/src"
            for m in re.finditer(r"\\xlink\{([^}#]*)\}\{([^}#]*)\}\{([^}#]*)\}", text):
                week, dest, _vis = m.groups()
                dests = _destinations(os.path.join(src_root, week, "notes.tex"))
                if dests is None or dest not in dests:
                    found.append((line(m.start()), "broken-link: the linked notes file has no destination with this name", f"{week}#{dest}"))
    own = _destinations(path) or set()
    for m in re.finditer(r"\\(?:ilink|hyperlink)\{([^}]*)\}|\\hyperref\[([^\]]*)\]", text):
        dest = m.group(1) or m.group(2)
        if "\\" in dest or "#" in dest:
            continue
        if dest not in own:
            found.append((line(m.start()), "broken-link: no destination with this name in this file", dest))
    sec = re.search(r"\\section\*?\{Prerequisites[^}]*\}", text)
    if sec:
        nxt = re.search(r"\n\\section", text[sec.end():])
        end = sec.end() + (nxt.start() if nxt else len(text) - sec.end())
        for m in re.finditer(r"\\xweek\{[^}]*\}\{([^}]*)\}\{", text[sec.end():end]):
            found.append((line(sec.end() + m.start()), "prereq-week-link: link the restated result with \\xlink, not the week's first page", m.group(1)))
    return found


def main():
    files = []
    for p in sys.argv[1:]:
        if os.path.isdir(p):
            files += sorted(glob.glob(os.path.join(p, "**", "*.tex"), recursive=True))
            files += sorted(glob.glob(os.path.join(p, "**", "*.pdf"), recursive=True))
        else:
            files.append(p)
    total = 0
    for f in files:
        if "/exercises/" in f or "/solutions/" in f and f.endswith(".py"):
            continue
        res = (
            check_pdf(f)
            if f.endswith(".pdf")
            else check_tex(f)
            + check_references(f)
            + check_banned(f)
            + check_titles(f)
            + check_ink(f)
            + check_unlinked_weeks(f)
            + check_colon_tics(f)
            + check_notation_and_captions(f)
            + check_local_styles(f)
            + check_bold_math(f)
            + check_links(f)
            if f.endswith(".tex")
            else []
        )
        for where, kind, text in res:
            print(f"{f}:{where}  {kind}  {text}")
        total += len(res)
    if any("stat20" in f.replace("\\", "/") for f in files):
        for rel, line, kind, text in check_stat20_course_r(os.path.join(os.path.dirname(__file__), "..")):
            print(f"{rel}:{line}  {kind}  {text}")
            total += 1
    print(f"{total} findings")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
