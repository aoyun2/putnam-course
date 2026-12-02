#!/usr/bin/env python3
"""Report figure elements that are not inked (handout standard, Figures). Usage: check_ink.py FILE.tex|DIR ..."""
import glob, os, re, sys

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


def main():
    files = []
    for p in sys.argv[1:]:
        files += sorted(glob.glob(os.path.join(p, "**", "*.tex"), recursive=True)) if os.path.isdir(p) else [p]
    total = 0
    for f in files:
        for where, kind, text in check_ink(f):
            print(f"{f}:{where}  {kind}  {text}")
            total += 1
    print(f"{total} findings")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
