#!/usr/bin/env python3
"""Procedural logarithmic time-perception chart, portal frame, and memory grid for EP10."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_grid(w, h, base_rgb, grid_rgb, major_rgb, step=28, major_every=5, seed=1010):
    rng = np.random.default_rng(seed)
    arr = np.zeros((h, w, 3), dtype=np.float32)
    arr[:, :] = base_rgb
    arr += rng.normal(0, 3.0, (h, w, 1)).astype(np.float32)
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
    S = 2
    f_sub2 = font([r"C:\Windows\Fonts\consolab.ttf"], 15 * S)
    f_lbl2 = font([r"C:\Windows\Fonts\courbd.ttf"], 16 * S)
    f_head2 = font([r"C:\Windows\Fonts\georgiab.ttf"], 22 * S)

    # 1. Dark CRT grid
    make_grid(720, 1280, (11, 12, 16), (20, 22, 30), (34, 38, 50), step=30, major_every=4, seed=1001).save(assets / "bg_grid.jpg", quality=92)

    # 2. Logarithmic Time Perception Chart (dark archival blueprint [14, 18, 24] for s02 Hand-Follow-Path)
    pc2 = make_grid(720 * S, 1280 * S, (14, 18, 24), (24, 32, 44), (40, 54, 72), step=24 * S, major_every=5, seed=1002)
    dp = ImageDraw.Draw(pc2)
    dp.rectangle((56*S, 320*S, 664*S, 920*S), fill=None, outline=(90, 130, 162), width=2*S)
    dp.text((360*S, 356*S), "FRAÇÃO DE UM ÚNICO ANO NA MEMÓRIA", font=f_sub2, fill=(192, 220, 238), anchor="mm")
    dp.line((80*S, 382*S, 640*S, 382*S), fill=(68, 100, 128), width=1*S)
    dp.text((360*S, 416*S), "10% AOS 10 ANOS — 2% AOS 40 ANOS", font=f_head2, fill=(244, 240, 228), anchor="mm")
    # Axes inside graph zone (y: 480..820, exact linear 0..10% scale)
    dp.line((124*S, 480*S, 124*S, 820*S), fill=(116, 158, 188), width=2*S)
    dp.line((124*S, 820*S, 620*S, 820*S), fill=(116, 158, 188), width=2*S)
    for val, lbl in [(10.0, "10%"), (5.0, "5%"), (2.0, "2%")]:
        ty = int((820 - (val / 10.0) * 320) * S)
        dp.line((116*S, ty, 132*S, ty), fill=(150, 192, 218), width=2*S)
        dp.text((104*S, ty), lbl, font=f_lbl2, fill=(166, 206, 232), anchor="rm")
    for tx, lbl in [(144*S, "10a"), (310*S, "20a"), (450*S, "30a"), (590*S, "40a")]:
        dp.line((tx, 812*S, tx, 828*S), fill=(150, 192, 218), width=2*S)
        dp.text((tx, 846*S), lbl, font=f_sub2, fill=(140, 178, 204), anchor="mm")
    # Footer well below hand sweep (y=968 outside box)
    dp.text((360*S, 968*S), "PERCEPÇÃO PROPORCIONAL · DENSIDADE DE NOVOS MARCOS", font=f_sub2, fill=(168, 200, 222), anchor="mm")
    pc2.resize((720, 1280), Image.Resampling.LANCZOS).save(assets / "perception_chart_bg.jpg", quality=92)

    # 3. Circular Vintage Brass Clock Portal Frame (s04 -> s05 center 360,690, radius 236px)
    cp2 = make_grid(720 * S, 1280 * S, (14, 15, 19), (22, 24, 30), (34, 38, 48), step=32 * S, major_every=4, seed=1004)
    dc = ImageDraw.Draw(cp2)
    cx, cy, r_in, r_out = 360 * S, 690 * S, 236 * S, 276 * S
    dc.ellipse((cx - r_out, cy - r_out, cx + r_out, cy + r_out), fill=(26, 24, 20), outline=(212, 186, 128), width=4 * S)
    for k in range(12):
        ang = k * (2 * np.pi / 12) - np.pi / 2
        x1, y1 = cx + int((r_in + 8 * S) * np.cos(ang)), cy + int((r_in + 8 * S) * np.sin(ang))
        x2, y2 = cx + int((r_out - 10 * S) * np.cos(ang)), cy + int((r_out - 10 * S) * np.sin(ang))
        dc.line((x1, y1, x2, y2), fill=(212, 186, 128), width=3 * S)
    dc.ellipse((cx - r_in, cy - r_in, cx + r_in, cy + r_in), fill=(10, 10, 12), outline=(212, 186, 128), width=3 * S)
    dc.text((360 * S, 336 * S), "CÉREBRO AUTOMÁTICO · ROTINA IDÊNTICA", font=f_sub2, fill=(212, 198, 170), anchor="mm")
    cp2.resize((720, 1280), Image.Resampling.LANCZOS).save(assets / "clock_portal_bg.jpg", quality=92)

    # 4. Millimeter Memory Spiral Sheet (warm archival parchment [220, 212, 196] = #dcd4c4 for s05)
    ms2 = make_grid(720 * S, 1280 * S, (220, 212, 196), (202, 194, 178), (174, 166, 150), step=28 * S, major_every=5, seed=1005)
    dm = ImageDraw.Draw(ms2)
    dm.rectangle((48*S, 356*S, 672*S, 980*S), outline=(72, 66, 56), width=2*S)
    dm.text((360*S, 392*S), "ARQUIVO DE MEMÓRIA · GRAVAÇÃO CORTICAL", font=f_sub2, fill=(48, 44, 38), anchor="mm")
    dm.line((72*S, 418*S, 648*S, 418*S), fill=(120, 110, 96), width=1*S)
    # Minimalist repeating routine bars
    for r in range(7):
        ry = (456 + r * 62) * S
        dm.line((88*S, ry, 632*S, ry), fill=(160, 152, 138), width=1*S)
        dm.text((96*S, ry - 18*S), f"SEMANA 0{r+1} · ROTINA IDÊNTICA", font=f_sub2, fill=(104, 96, 84))
        dm.text((624*S, ry - 18*S), "DESCARTADA", font=f_sub2, fill=(140, 48, 40), anchor="ra")
    dm.text((360*S, 938*S), "DIAS REPETIDOS NÃO GERAM NOVOS REGISTROS", font=f_sub2, fill=(58, 48, 38), anchor="mm")
    ms2.resize((720, 1280), Image.Resampling.LANCZOS).save(assets / "memory_ledger_bg.jpg", quality=92)

    print("[make_ep10_charts] Generated bg_grid, perception_chart_bg, clock_portal_bg, memory_ledger_bg.")


if __name__ == "__main__":
    main()
