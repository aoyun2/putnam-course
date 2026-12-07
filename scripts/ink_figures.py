#!/usr/bin/env python3
"""Compile LaTeX handouts/solutions/exams through the layered Style B (Fountain Pen) ink pipeline."""

import argparse
import os
import pathlib
import re
import shutil
import subprocess
import tempfile
import time
import numpy as np
import cv2
import pymupdf
from scipy import ndimage
from PIL import Image

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATES_DIR = REPO_ROOT / "templates"

DPI = 600
PX_PER_PT = DPI / 72.0

# Calibrated Style B (Fountain Pen) parameters
STYLE_B = {
    "warp_macro_pt": 0.28,
    "warp_micro_pt": 0.07,
    "nib_var_pt": 0.065,
    "amp_med_pt": 0.045,
    "amp_fine_pt": 0.055,
    "edge_soft_pt": 0.080,
    "pool_spread_pt": 0.038,
    "rim_boost": 0.20,
    "corner_boost": 0.12,
    "tooth_amp": 0.06,
}

INK_PALETTE = [
    ("blue", np.array([0.082, 0.345, 0.640], dtype=np.float32)),
    ("red", np.array([0.745, 0.165, 0.145], dtype=np.float32)),
    ("green", np.array([0.095, 0.455, 0.295], dtype=np.float32)),
    ("amber", np.array([0.710, 0.425, 0.075], dtype=np.float32)),
    ("purple", np.array([0.355, 0.220, 0.440], dtype=np.float32)),
    ("slate", np.array([0.400, 0.440, 0.490], dtype=np.float32)),
    ("neutral", np.array([0.075, 0.072, 0.068], dtype=np.float32)),
]


def strip_comments_line(line: str) -> str:
    """Return portion of LaTeX line before an unescaped % comment."""
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == "\\":
            i += 2
            continue
        if ch == "%":
            return line[:i]
        i += 1
    return line


def split_tex_document(tex_src: str) -> tuple[str, str]:
    idx = tex_src.find(r"\begin{document}")
    if idx == -1:
        raise ValueError("Missing \\begin{document}")
    end_idx = tex_src.rfind(r"\end{document}")
    if end_idx == -1:
        end_idx = len(tex_src)
    preamble = tex_src[:idx]
    body = tex_src[idx + len(r"\begin{document}") : end_idx]
    return preamble, body


def extract_tikzpicture_blocks(body: str) -> list[str]:
    """Extract top-level \\begin{tikzpicture}...\\end{tikzpicture} blocks, ignoring % comments."""
    # Strip commented-out segments while preserving exact character spans for active code
    cleaned_chars = []
    for line in body.splitlines(keepends=True):
        code = strip_comments_line(line)
        cleaned_chars.append(code + ("\n" if line.endswith("\n") and not code.endswith("\n") else ""))
    cleaned = "".join(cleaned_chars)

    token_re = re.compile(r"\\(begin|end)\{tikzpicture\}")
    blocks = []
    depth = 0
    start_pos = None
    last_tdplot = None
    tdplot_re = re.compile(r"\\tdplotsetmaincoords\{[^{}]*\}\{[^{}]*\}")
    last_scan = 0
    for m in token_re.finditer(cleaned):
        kind = m.group(1)
        if kind == "begin":
            if depth == 0:
                td_matches = list(tdplot_re.finditer(cleaned[last_scan : m.start()]))
                if td_matches:
                    last_tdplot = td_matches[-1].group(0)
                start_pos = m.start()
            depth += 1
        else:
            if depth > 0:
                depth -= 1
                if depth == 0 and start_pos is not None:
                    blk = cleaned[start_pos : m.end()]
                    if last_tdplot and "tdplot_main_coords" in blk:
                        blk = last_tdplot + "\n" + blk
                    blocks.append(blk)
                    last_scan = m.end()
                    start_pos = None
    return blocks


def smooth_noise(shape, sigma_pt: float, rng: np.random.Generator) -> np.ndarray:
    raw = rng.standard_normal(shape, dtype=np.float32)
    sigma_px = max(0.5, sigma_pt * PX_PER_PT)
    sm = ndimage.gaussian_filter(raw, sigma=sigma_px, mode="reflect")
    std = float(np.std(sm))
    if std > 1e-6:
        sm /= std
    return sm


def smoothstep(edge0: float, edge1: float, x: np.ndarray) -> np.ndarray:
    t = np.clip((x - edge0) / (edge1 - edge0), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def make_warp_maps(h: int, w: int, macro_pt: float, micro_pt: float, seed: int):
    rng = np.random.default_rng(seed)
    dx = (
        macro_pt * PX_PER_PT * smooth_noise((h, w), 14.0, rng)
        + micro_pt * PX_PER_PT * smooth_noise((h, w), 4.2, rng)
    ).astype(np.float32)
    dy = (
        macro_pt * PX_PER_PT * smooth_noise((h, w), 14.0, rng)
        + micro_pt * PX_PER_PT * smooth_noise((h, w), 4.2, rng)
    ).astype(np.float32)
    dx -= float(np.mean(dx))
    dy -= float(np.mean(dy))
    grid_x, grid_y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    return (grid_x + dx).astype(np.float32), (grid_y + dy).astype(np.float32)


def separate_ink_layers(strokes_rgb: np.ndarray):
    """Separate clean rendered vector strokes into distinct ink pigment classes."""
    f = strokes_rgb.astype(np.float32) / 255.0
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    min_c = np.minimum(np.minimum(r, g), b)
    active = min_c < 0.985

    b_mask = active & ((b - r) > 0.14) & ((b - g) > 0.06) & (b >= r)
    a_mask = active & (~b_mask) & ((r - b) > 0.12) & ((g - b) > 0.05) & ((g - b) > 0.25 * (r - b))
    r_mask = active & (~b_mask) & (~a_mask) & ((r - b) > 0.14) & ((r - g) > 0.10)
    g_mask = active & (~b_mask) & (~a_mask) & (~r_mask) & ((g - r) > 0.10) & ((g - b) > 0.04)
    p_mask = active & (~b_mask) & (~a_mask) & (~r_mask) & (~g_mask) & ((b - g) > 0.08) & ((r - g) > 0.04)
    s_mask = active & (~b_mask) & (~a_mask) & (~r_mask) & (~g_mask) & (~p_mask) & ((b - r) > 0.025)
    n_mask = active & (~b_mask) & (~a_mask) & (~r_mask) & (~g_mask) & (~p_mask) & (~s_mask)

    mask_map = {
        "blue": b_mask,
        "red": r_mask,
        "green": g_mask,
        "amber": a_mask,
        "purple": p_mask,
        "slate": s_mask,
        "neutral": n_mask,
    }

    dist_from_white = np.linalg.norm(1.0 - f, axis=2)
    layers = []
    for name, c_ref in INK_PALETTE:
        mask = mask_map[name]
        if not np.any(mask):
            continue
        ref_dist = float(np.linalg.norm(1.0 - c_ref))
        raw_strength = np.where(mask, np.clip(dist_from_white / max(ref_dist, 1e-4), 0.0, 1.0), 0.0)
        local_peak = ndimage.maximum_filter(raw_strength, size=11)
        valid_peak = np.maximum(local_peak, 0.12)
        norm_cov = np.where(local_peak >= 0.05, np.clip(raw_strength / valid_peak, 0.0, 1.0), 0.0)
        tonal_weight = np.where(local_peak >= 0.05, np.clip(local_peak, 0.0, 1.0), 0.0)
        layers.append((name, norm_cov.astype(np.float32), tonal_weight.astype(np.float32), c_ref))
    return layers


def process_ink_layer(norm_cov: np.ndarray, tonal_weight: np.ndarray, params: dict, seed: int) -> np.ndarray:
    h, w = norm_cov.shape
    rng = np.random.default_rng(seed)

    core = norm_cov >= 0.50
    dist_in = ndimage.distance_transform_edt(core).astype(np.float32)
    dist_out = ndimage.distance_transform_edt(~core).astype(np.float32)
    sdf_px = np.where(core, dist_in - 0.5 + (norm_cov - 0.5), -(dist_out - 0.5 + (0.5 - norm_cov)))
    sdf_pt = sdf_px / PX_PER_PT

    n_nib = smooth_noise((h, w), 7.5, rng)
    n_med = smooth_noise((h, w), 0.78, rng)
    n_fine = smooth_noise((h, w), 0.24, rng)
    n_tooth = smooth_noise((h, w), 0.42, rng)

    mass = ndimage.gaussian_filter(norm_cov, sigma=1.6 * PX_PER_PT, mode="constant", cval=0.0)
    pool_val = smoothstep(0.16, 0.42, mass)

    # Asymmetric capillary wicking outward along paper fibers + solid centerline guard
    n_med_asym = np.where(n_med >= 0, n_med * 1.15, n_med * 0.45)
    n_fine_asym = np.where(n_fine >= 0, n_fine * 1.25, n_fine * 0.35)
    nib_delta = np.where(
        n_nib >= 0,
        params["nib_var_pt"] * n_nib,
        np.maximum(params["nib_var_pt"] * n_nib, -0.35 * np.maximum(sdf_pt, 0.05)),
    )

    sdf_eff = (
        sdf_pt
        + nib_delta
        + params["amp_med_pt"] * n_med_asym
        + params["amp_fine_pt"] * n_fine_asym
        + params["pool_spread_pt"] * pool_val
    )
    sdf_eff = np.where(sdf_pt > 0.08, np.maximum(sdf_eff, params["edge_soft_pt"] * 0.85), sdf_eff)

    ink_alpha = smoothstep(-params["edge_soft_pt"], params["edge_soft_pt"], sdf_eff)
    rim = np.exp(-(((sdf_eff - 0.08) / 0.11) ** 2)) * ink_alpha
    tooth = 1.0 - params["tooth_amp"] * (0.5 + 0.5 * n_tooth)
    density = tonal_weight * ink_alpha * np.clip(
        tooth + params["rim_boost"] * rim + params["corner_boost"] * pool_val,
        0.0,
        1.12,
    )
    return density.astype(np.float32)


def composite_figure_rgba(fills_rgba: np.ndarray, strokes_rgb: np.ndarray, fig_index: int) -> np.ndarray:
    h, w, _ = strokes_rgb.shape
    map_x, map_y = make_warp_maps(h, w, STYLE_B["warp_macro_pt"], STYLE_B["warp_micro_pt"], seed=1965 + fig_index * 31)

    fills_warped = cv2.remap(fills_rgba, map_x, map_y, interpolation=cv2.INTER_CUBIC, borderValue=(0, 0, 0, 0))
    strokes_warped = cv2.remap(strokes_rgb, map_x, map_y, interpolation=cv2.INTER_CUBIC, borderValue=(255, 255, 255))

    # Premultiplied RGBA canvas initialized from fills layer
    dst_pre = fills_warped[..., :3].astype(np.float32) / 255.0
    dst_a = fills_warped[..., 3:4].astype(np.float32) / 255.0

    ink_layers = separate_ink_layers(strokes_warped)
    for idx, (_name, norm_cov, tonal_w, c_ref) in enumerate(ink_layers):
        density = process_ink_layer(norm_cov, tonal_w, STYLE_B, seed=2100 + fig_index * 131 + idx * 43)
        a_k = np.clip(density, 0.0, 1.0)[..., None]
        rim_deepen = 0.12 * np.maximum(density - 0.92, 0.0)[..., None]
        ink_c = np.clip(c_ref[None, None, :] - rim_deepen, 0.0, 1.0)

        # Exact Porter-Duff + subtractive dye multiply across transparent, opaque, and partial pixels
        dst_pre = dst_pre * (1.0 - a_k) + ink_c * a_k * (1.0 - dst_a) + (dst_pre * ink_c) * a_k
        dst_a = 1.0 - (1.0 - dst_a) * (1.0 - a_k)

    # Convert back to straight RGBA PNG
    rgb_straight = np.where(dst_a > 1e-5, dst_pre / np.maximum(dst_a, 1e-5), 0.0)
    rgba = np.concatenate([rgb_straight, dst_a], axis=2)
    return np.clip(rgba * 255.0 + 0.5, 0, 255).astype(np.uint8)


def run_pdflatex(args: list[str], cwd: pathlib.Path, extra_texinputs: list[pathlib.Path]) -> str:
    env = os.environ.copy()
    ti_parts = [str(p) for p in extra_texinputs]
    if env.get("TEXINPUTS"):
        ti_parts.append(env["TEXINPUTS"])
    env["TEXINPUTS"] = os.pathsep.join(ti_parts) + os.pathsep
    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", *args],
        cwd=str(cwd),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if res.returncode != 0:
        raise RuntimeError(f"pdflatex failed ({' '.join(args)}):\n{res.stdout[-2500:]}\n{res.stderr[-1000:]}")
    return res.stdout


def copy_pdf_with_retry(src_pdf: pathlib.Path, dst_pdf: pathlib.Path, retries: int = 12) -> None:
    for attempt in range(retries):
        try:
            shutil.copy2(src_pdf, dst_pdf)
            return
        except PermissionError:
            if attempt == retries - 1:
                raise
            time.sleep(0.5)


def build_tex_file(tex_path: pathlib.Path) -> None:
    tex_path = tex_path.resolve()
    tex_dir = tex_path.parent
    src = tex_path.read_text(encoding="utf-8")
    preamble, body = split_tex_document(src)
    blocks = extract_tikzpicture_blocks(body)
    jobname = tex_path.stem

    if not blocks or r"\usepackage{figure-ink}" not in preamble:
        with tempfile.TemporaryDirectory(prefix="ink_plain_", ignore_cleanup_errors=True) as tmp:
            tmp_dir = pathlib.Path(tmp)
            out_posix = tmp_dir.as_posix()
            run_pdflatex([f"-output-directory={out_posix}", f"-jobname={jobname}", tex_path.as_posix()], tex_dir, [tex_dir, TEMPLATES_DIR])
            run_pdflatex([f"-output-directory={out_posix}", f"-jobname={jobname}", tex_path.as_posix()], tex_dir, [tex_dir, TEMPLATES_DIR])
            copy_pdf_with_retry(tmp_dir / f"{jobname}.pdf", tex_dir / f"{jobname}.pdf")
        print(f"{tex_path.relative_to(REPO_ROOT)}: {len(blocks)} figures (plain 2-pass compile)")
        return

    with tempfile.TemporaryDirectory(prefix="ink_build_", ignore_cleanup_errors=True) as tmp:
        tmp_dir = pathlib.Path(tmp)
        asset_dir_posix = tmp_dir.as_posix()

        # Strip \title/\subtitle/\maketitle-only metadata safely? Not needed with active preview, just preview package
        preview_body = "\n".join(f"\\begin{{preview}}\n{blk}\n\\end{{preview}}" for blk in blocks)
        driver_tex = (
            preamble
            + "\n\\usepackage[active,tightpage]{preview}\n\\PreviewBorder=4pt\n"
            + "\\begin{document}\n"
            + preview_body
            + "\n\\end{document}\n"
        )
        driver_path = tmp_dir / "fig_driver.tex"
        driver_path.write_text(driver_tex, encoding="utf-8")

        run_pdflatex(
            [f"-output-directory={asset_dir_posix}", "-jobname=fig_fills", f"\\def\\InkPipelineMode{{fills}}\\input{{{driver_path.as_posix()}}}"],
            tex_dir,
            [TEMPLATES_DIR, tex_dir],
        )
        run_pdflatex(
            [f"-output-directory={asset_dir_posix}", "-jobname=fig_strokes", f"\\def\\InkPipelineMode{{strokes}}\\input{{{driver_path.as_posix()}}}"],
            tex_dir,
            [TEMPLATES_DIR, tex_dir],
        )

        fills_doc = pymupdf.open(str(tmp_dir / "fig_fills.pdf"))
        strokes_doc = pymupdf.open(str(tmp_dir / "fig_strokes.pdf"))
        try:
            k_count = len(blocks)
            if len(fills_doc) != k_count or len(strokes_doc) != k_count:
                raise RuntimeError(
                    f"Preview page mismatch in {tex_path}: extracted={k_count}, fills={len(fills_doc)}, strokes={len(strokes_doc)}"
                )

            for i in range(k_count):
                fp = fills_doc[i]
                sp = strokes_doc[i]
                if abs(fp.rect.width - sp.rect.width) > 0.5 or abs(fp.rect.height - sp.rect.height) > 0.5:
                    raise RuntimeError(
                        f"Page {i+1} MediaBox mismatch in {tex_path}: fills={fp.rect}, strokes={sp.rect}"
                    )
                pix_f = fp.get_pixmap(dpi=DPI, alpha=True)
                pix_s = sp.get_pixmap(dpi=DPI, alpha=False)
                arr_f = np.frombuffer(pix_f.samples, dtype=np.uint8).reshape(pix_f.height, pix_f.width, 4).copy()
                arr_s = np.frombuffer(pix_s.samples, dtype=np.uint8).reshape(pix_s.height, pix_s.width, 3).copy()
                if arr_f.shape[:2] != arr_s.shape[:2]:
                    arr_s = cv2.resize(arr_s, (arr_f.shape[1], arr_f.shape[0]), interpolation=cv2.INTER_CUBIC)
                out_rgba = composite_figure_rgba(arr_f, arr_s, i + 1)
                Image.fromarray(out_rgba, mode="RGBA").save(
                    tmp_dir / f"fig-{i + 1}.png", format="PNG", dpi=(DPI, DPI), compress_level=6
                )
        finally:
            fills_doc.close()
            strokes_doc.close()

        # 2 passes inside temp directory so OneDrive never locks the output PDF mid-build
        final_cmd = f"\\def\\InkPipelineMode{{final}}\\def\\InkAssetDir{{{asset_dir_posix}}}\\input{{{tex_path.as_posix()}}}"
        run_pdflatex([f"-output-directory={asset_dir_posix}", f"-jobname={jobname}", final_cmd], tex_dir, [tex_dir, TEMPLATES_DIR])
        out2 = run_pdflatex([f"-output-directory={asset_dir_posix}", f"-jobname={jobname}", final_cmd], tex_dir, [tex_dir, TEMPLATES_DIR])

        seen_ids = [int(x) for x in re.findall(r"INKFIG=(\d+)", out2)]
        if len(seen_ids) != k_count or seen_ids != list(range(1, k_count + 1)):
            raise RuntimeError(
                f"INKFIG mismatch in {tex_path}: expected 1..{k_count}, got {seen_ids}"
            )
        copy_pdf_with_retry(tmp_dir / f"{jobname}.pdf", tex_dir / f"{jobname}.pdf")
        pdf_kb = (tex_dir / f"{jobname}.pdf").stat().st_size / 1024.0
        print(f"{tex_path.relative_to(REPO_ROOT)}: {k_count} inked figures synced ({pdf_kb:.0f} KB)")


def main():
    parser = argparse.ArgumentParser(description="Build TeX PDFs with Style B physical ink figures.")
    parser.add_argument("tex_files", nargs="+", type=pathlib.Path, help="Paths to .tex files to build")
    args = parser.parse_args()
    for tf in args.tex_files:
        build_tex_file(tf)


if __name__ == "__main__":
    main()
