#!/usr/bin/env python3
"""Procedural EEG REM blueprint, dark doorway portal arch, and neural grid for EP08."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_grid(w, h, base_rgb, grid_rgb, major_rgb, step=24, major_every=5, seed=808):
    rng = np.random.default_rng(seed)
    arr = np.zeros((h, w, 3), dtype=np.float32)
    arr[:, :] = base_rgb
    arr += rng.normal(0, 3.2, (h, w, 1)).astype(np.float32)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    for idx, x in enumerate(range(0, w, step)):
        d.line((x, 0, x, h), fill=major_rgb if idx % major_every == 0 else grid_rgb, width=1)
    for idx, y in enumerate(range(0, h, step)):
        d.line((0, y, w, y), fill=major_rgb if idx % major_every == 0 else grid_rgb, width=1)
    return img


def main():
    root = Path(__file__).resolve().parent.parent
    assets = root / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    f_mono = font([r"C:\Windows\Fonts\courbd.ttf"], 17)
    f_sub = font([r"C:\Windows\Fonts\consolab.ttf"], 15)
    f_head = font([r"C:\Windows\Fonts\georgiab.ttf"], 22)

    # 1. Dark CRT grid
    make_grid(720, 1280, (10, 11, 13), (20, 22, 26), (34, 38, 46), step=30, major_every=4, seed=800).save(assets / "bg_grid.jpg", quality=92)

    # 2. Dark EEG paper for s02 Hand-Follow-Path
    eeg = make_grid(720, 1280, (12, 17, 22), (22, 34, 44), (38, 60, 78), step=24, major_every=5, seed=802)
    de = ImageDraw.Draw(eeg)
    de.rectangle((48, 300, 672, 920), outline=(82, 134, 166), width=2)
    de.text((360, 338), "POLISSONOGRAFIA · BLOQUEIO REM", font=f_sub, fill=(182, 218, 236), anchor="mm")
    de.line((76, 364, 644, 364), fill=(62, 102, 126), width=1)
    de.text((360, 398), "ATONIA MUSCULAR INSTANTÂNEA", font=f_head, fill=(244, 240, 228), anchor="mm")
    # Axis + subtle calibration tick marks (uV & time seconds)
    de.line((88, 468, 88, 812), fill=(82, 134, 166), width=2)
    de.line((88, 640, 632, 640), fill=(95, 138, 166), width=2)
    for ty, lbl in [(480, "+40µV"), (640, "0µV"), (800, "-40µV")]:
        de.line((80, ty, 96, ty), fill=(130, 178, 206), width=2)
        de.text((104, ty), lbl, font=f_sub, fill=(130, 178, 206), anchor="lm")
    for tx, lbl in [(200, "0.5s"), (340, "1.0s"), (480, "1.5s"), (600, "2.0s")]:
        de.line((tx, 632, tx, 648), fill=(130, 178, 206), width=2)
        de.text((tx, 662), lbl, font=f_sub, fill=(110, 154, 182), anchor="mm")
    de.text((360, 968), "ELETROMIOGRAFIA: TÔNUS ZERO · MÚSCULOS DESLIGADOS", font=f_sub, fill=(164, 200, 222), anchor="mm")
    eeg.save(assets / "eeg_chart_bg.jpg", quality=92)

    # 3. Architectural dark doorway arch (centered frame for 1:1 Hollow Portal s04 -> s05)
    dr = make_grid(720, 1280, (24, 24, 26), (28, 28, 32), (34, 34, 38), step=32, major_every=4, seed=804)
    dd = ImageDraw.Draw(dr)
    # Wall panel moldings & dark doorway jamb around (360, 640)
    dd.rectangle((140, 340, 580, 1040), fill=(12, 12, 14), outline=(188, 182, 170), width=6)
    dd.rectangle((164, 364, 556, 1016), outline=(110, 106, 98), width=2)
    # Subtle doorframe light spill sliver
    dd.polygon([(164, 364), (240, 410), (240, 970), (164, 1016)], fill=(36, 36, 40))
    dd.text((360, 304), "QUARTO NOTURNO · TRAVA BIOLÓGICA", font=f_sub, fill=(200, 194, 182), anchor="mm")
    dr.save(assets / "door_portal_bg.jpg", quality=92)

    print("[make_ep08_charts] Generated bg_grid, eeg_chart_bg, door_portal_bg.")


if __name__ == "__main__":
    main()
