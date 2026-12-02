#!/usr/bin/env python3
"""Report figure elements that are not inked (handout standard, Figures). Usage: check_ink.py FILE.{tex,pdf}|DIR ..."""
import glob, math, os, re, sys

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


def check_pdf_arrows(path, min_pt=7.0):
    """Flag inked arrowheads whose attached shaft stroke is missing or stubby (< min_pt)."""
    import pymupdf
    doc = pymupdf.open(path)
    found = []
    for pno, page in enumerate(doc, 1):
        ds = page.get_drawings()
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
            slen = _stroke_path_len(shaft_d) if shaft_d is not None else 0.0
            if slen >= min_pt:
                continue
            if slen < 3.5:
                dc = sum(
                    1 for dk in ds[max(0, idx - 120):min(len(ds), idx + 120)]
                    if dk["type"] == "s" and dk["color"] == d["color"]
                    and 0.001 < _stroke_path_len(dk) < 0.05
                    and _rect_overlaps(dk["rect"], rc, pad=30.0)
                )
                if dc >= 3:
                    continue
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
                found.append((f"p.{pno}", "short-arrow-shaft", f"{slen:.1f}pt shaft at ({rc.x0:.0f},{rc.y0:.0f})"))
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
        results = check_pdf_arrows(f) if f.lower().endswith(".pdf") else check_ink(f)
        for where, kind, text in results:
            print(f"{f}:{where}  {kind}  {text}")
            total += 1
    print(f"{total} findings")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
