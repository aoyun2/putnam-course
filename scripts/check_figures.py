#!/usr/bin/env python3
"""Check the labels of every inked figure in a built PDF.

    python -B scripts/check_figures.py handout.pdf [more.pdf]
    python -B scripts/check_figures.py --sheet out.png handout.pdf

An inked figure is one RGBA image (strokes and grain) under selectable text.
The image is split into strokes (long connected ink) and shading (grain dots),
the text is rendered without the image, and three things are measured for
every label:

  label-on-stroke       a line, curve, border or arrow runs through letters
  label-on-region-edge  shading ends inside a label or a matrix
  labels-collide        two labels overlap or nearly touch

`--sheet` writes every figure of the PDFs at reading size on numbered sheets,
for the inspection that the handout standard requires.
"""
import re
import sys

import cv2
import numpy as np
import pymupdf

DPI = 300
PX = DPI / 72.0
RING = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(1.05 * PX) + 1,) * 2)
SKIP = ":.,(\u221a\u00af\u02c6^\u02dc~\u2032\u2322"  # accents and radicals sit on their letters
TOUCH = 0.35  # square points of ink within 1.05pt of the letters


def _figure_layers(doc, xref, smask, w, h):
    """Stroke mask and shading mask of an ink image, resampled to w x h pixels."""
    rgb = pymupdf.Pixmap(doc, xref)
    if rgb.colorspace is None or rgb.colorspace.n != 3 or rgb.alpha:
        rgb = pymupdf.Pixmap(pymupdf.csRGB, rgb)
    a = np.frombuffer(rgb.samples, np.uint8).reshape(rgb.height, rgb.stride)[:, : rgb.width * 3].reshape(rgb.height, rgb.width, 3)
    darkness = 255.0 - a.min(axis=2)
    if smask:
        pa = pymupdf.Pixmap(doc, smask)
        al = np.frombuffer(pa.samples, np.uint8).reshape(pa.height, pa.stride)[:, : pa.width * pa.n : pa.n]
        darkness = darkness * (al / 255.0)
    ink = cv2.resize(darkness.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)
    dark = (ink > 95).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(dark, connectivity=8)
    long_ = np.hypot(stats[:, cv2.CC_STAT_WIDTH], stats[:, cv2.CC_STAT_HEIGHT]) > 7.0 * PX
    long_[0] = False
    strokes = long_[lab]
    # grain: light ink that remains when the strokes and their soft edge are taken away
    near = cv2.dilate(strokes.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    grain = np.where(near, 0.0, ink)
    weight = np.where(near, 0.0, 1.0).astype(np.float32)
    k = (int(2.6 * PX) | 1,) * 2
    mean = cv2.blur(grain.astype(np.float32), k) / np.maximum(cv2.blur(weight, k), 0.05)
    # dotted guides are grain too; a region is at least 4pt wide
    region = cv2.morphologyEx((mean > 7.0).astype(np.uint8), cv2.MORPH_OPEN, np.ones((int(4 * PX),) * 2, np.uint8))
    return strokes, region > 0


def _text_mask(page, clip, w, h, image_xrefs):
    """Letters only: render a copy of the page from which the images are gone."""
    tmp = pymupdf.open()
    tmp.insert_pdf(page.parent, from_page=page.number, to_page=page.number, links=False, annots=False)
    p = tmp[0]
    for im in p.get_images(full=True):
        p.delete_image(im[0])
    pm = p.get_pixmap(matrix=pymupdf.Matrix(PX, PX), clip=clip, alpha=False)
    arr = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, : pm.width * 3].reshape(pm.height, pm.width, 3)
    arr = cv2.resize(arr, (w, h), interpolation=cv2.INTER_AREA)
    tmp.close()
    return arr.min(axis=2) < 150


def _labels(page, rect):
    """Lines of text inside a figure: (text, tight box, characters, horizontal?).

    An \\InkLabel is printed nine times, eight of them in white around the ninth,
    and MuPDF may keep any of the copies, so copies of a character within 1.6pt count once.
    """
    out, kept = [], {}
    for b in page.get_text("rawdict")["blocks"]:
        for ln in b.get("lines", []):
            chars = []
            for s in ln["spans"]:
                for c in s["chars"]:
                    if c["c"].isspace():
                        continue
                    ox, oy = c["origin"]
                    if any(abs(ox - u) < 1.6 and abs(oy - v) < 1.6 for u, v in kept.get(c["c"], ())):
                        continue
                    kept.setdefault(c["c"], []).append((ox, oy))
                    x0, _, x1, _ = c["bbox"]
                    ext = "CMEX" in s["font"] or "cmex" in s["font"].lower()
                    top, bot = (c["bbox"][1], c["bbox"][3]) if ext else (oy - 0.70 * s["size"], oy + 0.05 * s["size"])
                    chars.append((c["c"], pymupdf.Rect(x0, top, x1, bot), s["size"], ext))
            if not chars:
                continue
            box = pymupdf.Rect(chars[0][1])
            for c in chars:
                box |= c[1]
            if rect.contains(pymupdf.Point((box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2)):
                txt = "".join(c[0] for c in chars)
                out.append((txt, box, chars, abs(ln["dir"][0]) > 0.95))
    return out


def figures(doc):
    for page in doc:
        seen = set()
        for img in page.get_images(full=True):
            for r in page.get_image_rects(img[0]):
                key = (img[0], round(r.x0), round(r.y0))
                if r.width > 50 and r.height > 35 and key not in seen:
                    seen.add(key)
                    yield page, r, img[0], img[1]


def check_figure(page, rect, xref, smask):
    doc = page.parent
    w, h = int(rect.width * PX), int(rect.height * PX)
    strokes, shade = _figure_layers(doc, xref, smask, w, h)
    text = _text_mask(page, rect, w, h, None)
    labels = _labels(page, rect)
    found = []

    def px(box, pad=0.0):
        x0 = max(0, int((box.x0 - rect.x0 - pad) * PX)); x1 = min(w, int((box.x1 - rect.x0 + pad) * PX) + 1)
        y0 = max(0, int((box.y0 - rect.y0 - pad) * PX)); y1 = min(h, int((box.y1 - rect.y0 + pad) * PX) + 1)
        return slice(y0, y1), slice(x0, x1)

    for txt, box, chars, horizontal in labels:
        where = f"'{txt[:40]}' at ({box.x0:.0f},{box.y0:.0f})"
        # 1. a stroke that touches the letters. The white halo of \InkLabel cuts
        #    the ink 0.65pt away from a letter, so a line that runs into a label
        #    is ink that stops at the edge of the halo.
        sl = px(box, 1.6)
        letters = text[sl].astype(np.uint8)
        if letters.any():
            ring = cv2.dilate(letters, RING) > 0
            touch = float((ring & strokes[sl]).sum()) / PX / PX
            if touch > TOUCH:
                found.append(("label-on-stroke", f"{where}: a line runs into it ({touch:.1f} square pt of ink at the letters)"))
                continue
        # 2. shading that ends inside the label
        sl = px(box, 0.3)
        s = shade[sl]
        if s.size:
            frac = float(s.mean())
            if 0.10 < frac < 0.90:
                found.append(("label-on-region-edge", f"{where}: shading covers {100 * frac:.0f}% of it"))
    # 3. two labels that touch
    for i in range(len(labels)):
        for j in range(i + 1, len(labels)):
            (ta, a, ca, ha), (tb, b, cb, hb) = labels[i], labels[j]
            if not (ha and hb) or len(ta) < 2 and len(tb) < 2:
                continue
            if min(a.x1, b.x1) - max(a.x0, b.x0) <= 0 or min(a.y1, b.y1) - max(a.y0, b.y0) <= 0:
                continue
            worst, pairs = 0.0, 0
            for ca_, ra, _, ea in ca:
                for cb_, rb, _, eb in cb:
                    if ea or eb or ca_ in SKIP or cb_ in SKIP:
                        continue
                    ox = min(ra.x1, rb.x1) - max(ra.x0, rb.x0)
                    oy = min(ra.y1, rb.y1) - max(ra.y0, rb.y0)
                    if ox > 0 and oy > 0:
                        part = ox * oy / min(ra.get_area(), rb.get_area())
                        worst, pairs = max(worst, part), pairs + (part > 0.08)
            if worst > 0.25 or pairs >= 3:
                found.append(("labels-collide", f"'{ta[:25]}' and '{tb[:25]}' at ({a.x0:.0f},{a.y0:.0f})"))
    return found


def check(path):
    doc = pymupdf.open(path)
    out = []
    for page, rect, xref, smask in figures(doc):
        for kind, msg in check_figure(page, rect, xref, smask):
            out.append((page.number + 1, kind, msg))
    doc.close()
    return out


def sheet(target, paths, scale=2.0, width=1800, height=2200):
    crops = []
    for path in paths:
        doc = pymupdf.open(path)
        for page, r, _, _ in figures(doc):
            clip = pymupdf.Rect(r.x0 - 6, r.y0 - 6, r.x1 + 6, r.y1 + 6) & page.rect
            pm = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale), clip=clip, alpha=False)
            a = np.frombuffer(pm.samples, np.uint8).reshape(pm.height, pm.stride)[:, : pm.width * 3].reshape(pm.height, pm.width, 3)
            crops.append((f"p{page.number + 1}", a[:, :, ::-1].copy()))
        doc.close()
    pages, cur, x, y, row = [], np.full((height, width, 3), 255, np.uint8), 0, 0, 0
    for name, a in crops:
        a = a[: height - 30, :width]
        hh, ww = a.shape[0] + 26, a.shape[1]
        if x + ww > width:
            x, y, row = 0, y + row + 10, 0
        if y + hh > height:
            pages.append(cur); cur = np.full((height, width, 3), 255, np.uint8); x = y = row = 0
        cv2.putText(cur, name, (x + 4, y + 18), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (120, 0, 200), 1, cv2.LINE_AA)
        cur[y + 24 : y + 24 + a.shape[0], x : x + ww] = a
        x += ww + 10; row = max(row, hh)
    pages.append(cur)
    stem = re.sub(r"\.png$", "", target)
    names = [f"{stem}-{i + 1}.png" if len(pages) > 1 else f"{stem}.png" for i in range(len(pages))]
    for n, p in zip(names, pages):
        cv2.imwrite(n, p)
    return names


def main():
    args = sys.argv[1:]
    if args[:1] == ["--sheet"]:
        print("\n".join(sheet(args[1], args[2:])))
        return 0
    total = 0
    for path in args:
        for page, kind, msg in check(path):
            print(f"{path}: page {page}: {kind}: {msg}")
            total += 1
    print(f"{len(args)} files, {total} figure findings")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
