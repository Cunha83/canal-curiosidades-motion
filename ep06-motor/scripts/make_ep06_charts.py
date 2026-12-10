#!/usr/bin/env python3
"""Procedural engine telemetry charts, dark grid, and aged 9:16 piston plate for EP06."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_grid(w, h, base_rgb, grid_rgb, major_rgb, step=24, major_every=5, seed=606):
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
    raw = root / "raw_assets"
    assets.mkdir(parents=True, exist_ok=True)

    f_mono = font([r"C:\Windows\Fonts\courbd.ttf"], 17)
    f_sub = font([r"C:\Windows\Fonts\consolab.ttf"], 15)
    f_head = font([r"C:\Windows\Fonts\georgiab.ttf"], 22)

    # 1. Dark CRT grid
    bg_g = make_grid(720, 1280, (11, 12, 14), (22, 24, 28), (38, 42, 50), step=30, major_every=4, seed=600)
    bg_g.save(assets / "bg_grid.jpg", quality=92)

    # 2. Combustion thermal pressure curve paper (s04 portal -> s05 Hand-Follow-Path)
    ch = make_grid(720, 1280, (16, 14, 15), (30, 24, 24), (54, 42, 40), step=24, major_every=5, seed=602)
    dc = ImageDraw.Draw(ch)
    dc.rectangle((48, 300, 672, 920), outline=(142, 68, 56), width=2)
    dc.text((360, 336), "CURVA TÉRMICA · CICLO OTTO 4 TEMPOS", font=f_sub, fill=(235, 196, 178), anchor="mm")
    dc.line((76, 360, 644, 360), fill=(112, 54, 46), width=1)
    dc.text((360, 394), "PICO DE IGNIÇÃO A 6.000 RPM", font=f_head, fill=(244, 240, 228), anchor="mm")
    dc.line((88, 760, 632, 760), fill=(140, 126, 114), width=2)
    dc.line((100, 440, 100, 770), fill=(140, 126, 114), width=2)
    dc.text((92, 884), "PRESSÃO INTERNA: 75 BAR · 2.200 °C", font=f_mono, fill=(214, 152, 134))
    ch.save(assets / "combustion_chart_bg.jpg", quality=92)

    # 3. 9:16 Piston lithograph centered on archival sepia paper with dark top zone
    ps = raw / "piston_portal_bg.jpg"
    if ps.exists():
        lith = Image.open(ps).convert("L")
        lw, lh = lith.size
        # Fit lithograph into 540x820 lower frame centered horizontally
        scale = min(560 / lw, 840 / lh)
        nw, nh = int(round(lw * scale)), int(round(lh * scale))
        lith_r = lith.resize((nw, nh), Image.Resampling.LANCZOS)
        canvas = make_grid(720, 1280, (226, 218, 200), (218, 210, 192), (206, 198, 180), step=32, major_every=4, seed=609)
        px = (720 - nw) // 2
        py = 330
        # Multiply white-ground lithograph cleanly onto archival paper
        arr_c = np.array(canvas, dtype=np.float32)
        arr_l = np.array(lith_r, dtype=np.float32)[:, :, None] / 255.0
        sub = arr_c[py:py + nh, px:px + nw]
        arr_c[py:py + nh, px:px + nw] = sub * (0.18 + 0.82 * arr_l)
        out_img = Image.fromarray(np.clip(arr_c, 0, 255).astype(np.uint8))
        out_img.save(assets / "piston_portal_bg.jpg", quality=94)

    print("[make_ep06_charts] Generated bg_grid, combustion_chart_bg, piston_portal_bg.")


if __name__ == "__main__":
    main()
