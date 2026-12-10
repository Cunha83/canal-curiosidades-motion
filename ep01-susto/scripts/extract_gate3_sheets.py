#!/usr/bin/env python3
"""Extract Gate 3 24-frame sheet and 4-frame-per-seam strip directly from out_master.mp4."""
from pathlib import Path
import cv2
from PIL import Image, ImageDraw, ImageFont


def get_font(size=18):
    for p in [r"C:\Windows\Fonts\courbd.ttf", r"C:\Windows\Fonts\consolab.ttf"]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def read_frame_rgb(cap, idx0: int):
    cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, idx0))
    ok, fr = cap.read()
    if not ok:
        return None
    return cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)


def main():
    root = Path(__file__).resolve().parent.parent
    vid = root / "out_master.mp4"
    cap = cv2.VideoCapture(str(vid))
    if not cap.isOpened():
        raise FileNotFoundError(f"Cannot open {vid}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fnt = get_font(17)

    # 1. 24-frame Gate 3 sheet
    stamps = [
        0.26, 0.50, 2.28, 2.64, 3.00, 4.10,
        5.55, 6.10, 6.80, 7.25, 7.90, 8.82,
        9.45, 10.68, 11.15, 12.30, 12.68, 13.45,
        14.80, 15.40, 17.50, 18.30, 19.86, 20.80,
    ]
    tw, th, pad_top = 270, 480, 34
    cols, rows = 6, 4
    s24 = Image.new("RGB", (cols * tw, rows * (th + pad_top)), (16, 16, 18))
    d24 = ImageDraw.Draw(s24)
    for i, t in enumerate(stamps):
        idx = min(total - 1, int(round(t * fps)))
        rgb = read_frame_rgb(cap, idx)
        if rgb is None:
            continue
        r, c = divmod(i, cols)
        x, y = c * tw, r * (th + pad_top)
        im = Image.fromarray(rgb).resize((tw - 6, th - 6), Image.Resampling.LANCZOS)
        s24.paste(im, (x + 3, y + pad_top))
        d24.text((x + 8, y + 6), f"#{i + 1:02d} t={t:.2f}s (F{idx + 1})", font=fnt, fill=(242, 238, 224))
    out24 = root / "audit" / "gate3_sheet.png"
    s24.save(out24, quality=92)

    # 2. 4-frame-per-seam strip (aligned to active 10fps ticks: step = 3 frames)
    seams = [
        ("s01->s02 Zoom Dive", 2.40),
        ("s03->s04 Z-Rot Sweep", 6.90),
        ("s04->s05 Torn-Paper Rip", 8.70),
        ("s06->s07 Hollow Portal", 12.60),
        ("s08->s09 Zoom Dive", 16.80),
    ]
    sw, sh, spad = 260, 462, 36
    sseam = Image.new("RGB", (4 * sw, len(seams) * (sh + spad)), (14, 14, 16))
    dseam = ImageDraw.Draw(sseam)
    for row_i, (label, cut_t) in enumerate(seams):
        cut_idx = int(round(cut_t * fps))
        # Snap to nearest active phase idx % 3 == 2
        rem = cut_idx % 3
        active_cut = cut_idx + ((2 - rem) % 3)
        offsets = [-4, -1, 0, 3]  # before, cut-1, cut+0 (new scene tick), next active tick
        # Actually use active ticks: active_cut-6, active_cut-3, active_cut, active_cut+3
        ticks = [active_cut - 6, active_cut - 3, active_cut, active_cut + 3]
        y0 = row_i * (sh + spad)
        dseam.text((10, y0 + 6), f"{label} (cut @ {cut_t:.2f}s)", font=fnt, fill=(245, 225, 110))
        for ci, fi in enumerate(ticks):
            fi = max(0, min(total - 1, fi))
            rgb = read_frame_rgb(cap, fi)
            if rgb is None:
                continue
            im = Image.fromarray(rgb).resize((sw - 6, sh - 6), Image.Resampling.LANCZOS)
            sseam.paste(im, (ci * sw + 3, y0 + spad))
            dseam.text((ci * sw + 10, y0 + spad + 6), f"F{fi + 1} ({fi / fps:.2f}s)", font=fnt, fill=(255, 255, 255))

    out_seams = root / "audit" / "gate3_seams.png"
    sseam.save(out_seams, quality=92)
    cap.release()
    print(f"[extract_gate3] Saved {out24} and {out_seams}")


if __name__ == "__main__":
    main()
