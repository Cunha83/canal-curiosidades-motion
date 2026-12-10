#!/usr/bin/env python3
"""Procedural maritime charts, bathyal portal window, and submarine fiber cross-section for EP09."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_grid(w, h, base_rgb, grid_rgb, major_rgb, step=28, major_every=5, seed=909):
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

    f_sub = font([r"C:\Windows\Fonts\consolab.ttf"], 15)
    f_lbl = font([r"C:\Windows\Fonts\courbd.ttf"], 16)
    f_head = font([r"C:\Windows\Fonts\georgiab.ttf"], 22)
    f_big = font([r"C:\Windows\Fonts\georgiab.ttf"], 26)

    # 1. Dark CRT archival grid
    make_grid(720, 1280, (10, 13, 18), (18, 24, 34), (32, 42, 58), step=30, major_every=4, seed=901).save(assets / "bg_grid.jpg", quality=92)

    # 2. Bathyal Portal Frame (s04 -> s05 exact inner aperture 164, 364, 392x652)
    pt = make_grid(720, 1280, (14, 18, 24), (20, 26, 36), (34, 46, 62), step=32, major_every=4, seed=904)
    dp = ImageDraw.Draw(pt)
    dp.rectangle((140, 340, 580, 1040), fill=(10, 12, 16), outline=(196, 190, 178), width=5)
    dp.rectangle((164, 364, 556, 1016), outline=(112, 124, 138), width=2)
    dp.text((360, 304), "PROFUNDEZAS DO ATLÂNTICO · 4.000 M", font=f_sub, fill=(196, 206, 218), anchor="mm")
    pt.save(assets / "ocean_portal_bg.jpg", quality=92)

    # 3. Transatlantic Nautical Chart at 2x AA (warm archival parchment [216, 208, 192] = #d8d0c0 for s05 Hand-Follow-Path)
    S = 2
    f_sub2 = font([r"C:\Windows\Fonts\consolab.ttf"], 15 * S)
    f_lbl2 = font([r"C:\Windows\Fonts\courbd.ttf"], 16 * S)
    nc2 = make_grid(720 * S, 1280 * S, (216, 208, 192), (198, 190, 174), (170, 162, 146), step=30 * S, major_every=4, seed=905)
    dn = ImageDraw.Draw(nc2)
    americas = [(0, 420*S), (156*S, 460*S), (210*S, 540*S), (168*S, 630*S), (225*S, 720*S), (190*S, 860*S), (120*S, 960*S), (0, 980*S)]
    eur_afr = [(720*S, 410*S), (540*S, 440*S), (495*S, 535*S), (530*S, 620*S), (490*S, 740*S), (555*S, 890*S), (640*S, 975*S), (720*S, 980*S)]
    dn.polygon(americas, fill=(184, 172, 150))
    dn.line(americas + [americas[0]], fill=(88, 78, 64), width=2*S, joint="curve")
    dn.polygon(eur_afr, fill=(184, 172, 150))
    dn.line(eur_afr + [eur_afr[0]], fill=(88, 78, 64), width=2*S, joint="curve")
    dn.rectangle((48*S, 368*S, 672*S, 990*S), outline=(72, 66, 56), width=2*S)
    dn.text((360*S, 396*S), "CARTA BATIMÉTRICA · ROTA SUBMARINA", font=f_sub2, fill=(48, 44, 38), anchor="mm")
    dn.line((72*S, 422*S, 648*S, 422*S), fill=(120, 110, 96), width=1*S)
    dn.text((108*S, 565*S), "AMÉRICA", font=f_lbl2, fill=(58, 48, 38), anchor="mm")
    dn.text((612*S, 520*S), "EUROPA", font=f_lbl2, fill=(58, 48, 38), anchor="mm")
    dn.text((360*S, 945*S), "PROFUNDIDADE MÉDIA: 4.200 M · 6.200 KM", font=f_sub2, fill=(58, 48, 38), anchor="mm")
    for gx in range(210, 510, 28):
        dn.ellipse(((gx - 2)*S, 660*S, (gx + 2)*S, 664*S), fill=(138, 126, 108))
    nc = nc2.resize((720, 1280), Image.Resampling.LANCZOS)
    nc.save(assets / "nautical_chart_bg.jpg", quality=92)

    # 4. Undersea Fiber-Optic Cross-Section Diagram at 2x AA (for s06 + clean Polaroid crop)
    fb2 = make_grid(720 * S, 1280 * S, (14, 16, 20), (22, 26, 34), (36, 44, 56), step=28 * S, major_every=5, seed=906)
    df = ImageDraw.Draw(fb2)
    cx, cy = 360 * S, 650 * S
    rings = [
        (210*S, (38, 42, 48), (195, 190, 178), 4*S),
        (168*S, (64, 58, 52), (170, 164, 152), 2*S),
        (124*S, (132, 92, 54), (218, 178, 126), 2*S),
        (78*S,  (46, 86, 118), (162, 210, 236), 2*S),
        (26*S,  (236, 244, 248), (224, 60, 49), 3*S),
    ]
    for r, fill_c, out_c, w in rings:
        df.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill_c, outline=out_c, width=w)
    for k in range(16):
        ang = k * (2 * np.pi / 16)
        sx = cx + int(146 * S * np.cos(ang))
        sy = cy + int(146 * S * np.sin(ang))
        df.ellipse((sx - 12*S, sy - 12*S, sx + 12*S, sy + 12*S), fill=(138, 144, 152), outline=(220, 224, 230), width=1*S)
    df.line((cx + 26*S, cy, cx + 245*S, cy - 110*S), fill=(224, 60, 49), width=3*S)
    df.text((360*S, 388*S), "SEÇÃO TRANSVERSAL · CABO SUBMARINO (20 MM)", font=f_sub2, fill=(214, 208, 196), anchor="mm")
    df.text((360*S, 922*S), "NÚCLEO DE VIDRO: 0,125 MM · CAPACIDADE: 100+ Tbps", font=f_sub2, fill=(224, 180, 120), anchor="mm")
    fb = fb2.resize((720, 1280), Image.Resampling.LANCZOS)
    fb.save(assets / "fiber_section_bg.jpg", quality=92)
    # Crop with generous margin around caption & rings so Polaroid inner frame breathes nicely
    fb.crop((70, 360, 650, 960)).save(assets / "fiber_macro.jpg", quality=92)

    print("[make_ep09_charts] Generated bg_grid, ocean_portal_bg, nautical_chart_bg, fiber_section_bg, fiber_macro.")


if __name__ == "__main__":
    main()
