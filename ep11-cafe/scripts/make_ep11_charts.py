#!/usr/bin/env python3
"""Procedural adenosine accumulation chart, portal bezel, and receptor ledger for EP11."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_grid(w, h, base_rgb, grid_rgb, major_rgb, step=28, major_every=5, seed=1100):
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

    make_grid(720, 1280, (12, 11, 10), (22, 20, 18), (36, 33, 29), step=30, major_every=4, seed=1101).save(assets / "bg_grid.jpg", quality=92)

    # 2. Dark Adenosine/Caffeine Chart (s02 Hand-Follow-Path)
    ch2 = make_grid(720 * S, 1280 * S, (16, 15, 14), (28, 25, 22), (46, 40, 34), step=24 * S, major_every=5, seed=1102)
    dc = ImageDraw.Draw(ch2)
    dc.rectangle((56*S, 320*S, 664*S, 920*S), outline=(142, 118, 86), width=2*S)
    dc.text((360*S, 356*S), "ACÚMULO DIÁRIO DE ADENOSINA NO CÉREBRO", font=f_sub2, fill=(216, 198, 168), anchor="mm")
    dc.line((80*S, 382*S, 640*S, 382*S), fill=(96, 80, 60), width=1*S)
    dc.text((360*S, 416*S), "CANSAÇO REAL SOBE — ALERTA FALSO CAI", font=f_head2, fill=(244, 240, 228), anchor="mm")
    dc.line((124*S, 480*S, 124*S, 820*S), fill=(158, 134, 102), width=2*S)
    dc.line((124*S, 820*S, 620*S, 820*S), fill=(158, 134, 102), width=2*S)
    for val, lbl in [(10.0, "100%"), (5.0, "50%"), (2.0, "20%")]:
        ty = int((820 - (val / 10.0) * 320) * S)
        dc.line((116*S, ty, 132*S, ty), fill=(192, 166, 132), width=2*S)
        dc.text((106*S, ty), lbl, font=f_lbl2, fill=(210, 186, 152), anchor="rm")
    for tx, lbl in [(144*S, "08h"), (292*S, "12h"), (440*S, "16h"), (588*S, "20h")]:
        dc.line((tx, 812*S, tx, 828*S), fill=(192, 166, 132), width=2*S)
        dc.text((tx, 846*S), lbl, font=f_sub2, fill=(182, 158, 128), anchor="mm")
    dc.text((360*S, 968*S), "RECEPTORES TAMPADOS · DÉBITO ACUMULADO", font=f_sub2, fill=(208, 184, 152), anchor="mm")
    ch2.resize((720, 1280), Image.Resampling.LANCZOS).save(assets / "chart_bg.jpg", quality=92)

    # 3. Circular Espresso/Receptor Portal Window (s04 -> s05 center 360,690, r=236)
    pt2 = make_grid(720 * S, 1280 * S, (16, 14, 12), (24, 21, 18), (38, 34, 29), step=32 * S, major_every=4, seed=1104)
    dp = ImageDraw.Draw(pt2)
    cx, cy, r_in, r_out = 360 * S, 690 * S, 236 * S, 276 * S
    dp.ellipse((cx - r_out, cy - r_out, cx + r_out, cy + r_out), fill=(26, 22, 18), outline=(210, 178, 124), width=4 * S)
    for k in range(16):
        ang = k * (2 * np.pi / 16)
        x1, y1 = cx + int((r_in + 8 * S) * np.cos(ang)), cy + int((r_in + 8 * S) * np.sin(ang))
        x2, y2 = cx + int((r_out - 10 * S) * np.cos(ang)), cy + int((r_out - 10 * S) * np.sin(ang))
        dp.line((x1, y1, x2, y2), fill=(198, 162, 108), width=2 * S)
    dp.ellipse((cx - r_in, cy - r_in, cx + r_in, cy + r_in), fill=(10, 10, 10), outline=(210, 178, 124), width=3 * S)
    dp.text((360 * S, 336 * S), "RECEPTOR A1 · BLOQUEIO TEMPORÁRIO", font=f_sub2, fill=(214, 194, 164), anchor="mm")
    pt2.resize((720, 1280), Image.Resampling.LANCZOS).save(assets / "portal_bg.jpg", quality=92)

    # 4. Warm Archival Receptor Ledger (for s05 + s04 portal interior)
    lg2 = make_grid(720 * S, 1280 * S, (220, 212, 196), (202, 194, 178), (174, 166, 150), step=28 * S, major_every=5, seed=1105)
    dl = ImageDraw.Draw(lg2)
    dl.rectangle((48*S, 356*S, 672*S, 980*S), outline=(72, 66, 56), width=2*S)
    dl.text((360*S, 392*S), "LAUDO SINÁPTICO · CONTA DE ADENOSINA", font=f_sub2, fill=(48, 44, 38), anchor="mm")
    dl.line((72*S, 418*S, 648*S, 418*S), fill=(120, 110, 96), width=1*S)
    rows = [
        ("09:00 · 1ª XÍCARA", "SENSOR TAMPADO"),
        ("12:00 · ADENOSINA", "+180% OCULTA"),
        ("15:00 · 2ª XÍCARA", "MÁSCARA QUÍMICA"),
        ("18:00 · ATP REAL", "EM QUEDA"),
        ("21:00 · MEIA-VIDA", "RETORNO BRUSCO"),
        ("SALDO FINAL", "EXAUSTÃO + JUROS"),
    ]
    for r, (lbl, val) in enumerate(rows):
        ry = (470 + r * 72) * S
        dl.line((88*S, ry, 632*S, ry), fill=(160, 152, 138), width=1*S)
        dl.text((96*S, ry - 20*S), lbl, font=f_sub2, fill=(78, 70, 58))
        dl.text((624*S, ry - 20*S), val, font=f_sub2, fill=(148, 36, 28), anchor="ra")
    dl.text((360*S, 938*S), "ENERGIA EMPRESTADA SEM RECARGA REAL", font=f_sub2, fill=(58, 48, 38), anchor="mm")
    lg2.resize((720, 1280), Image.Resampling.LANCZOS).save(assets / "ledger_bg.jpg", quality=92)
    print("[make_ep11_charts] Done.")


if __name__ == "__main__":
    main()
