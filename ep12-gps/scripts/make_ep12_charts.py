#!/usr/bin/env python3
"""Procedural GPS time-drift chart, orbital bezel portal, and atomic clock ledger for EP12."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_grid(w, h, base_rgb, grid_rgb, major_rgb, step=28, major_every=5, seed=1200):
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

    make_grid(720, 1280, (10, 13, 18), (18, 24, 34), (32, 42, 58), step=30, major_every=4, seed=1201).save(assets / "bg_grid.jpg", quality=92)

    # 2. GPS Relativistic Error Accumulation Chart (linear 0..12 km over 0h..24h)
    ch2 = make_grid(720 * S, 1280 * S, (12, 16, 24), (22, 30, 44), (36, 52, 74), step=24 * S, major_every=5, seed=1202)
    dc = ImageDraw.Draw(ch2)
    dc.rectangle((56*S, 320*S, 664*S, 920*S), outline=(96, 138, 174), width=2*S)
    dc.text((360*S, 356*S), "DESVIO SEM RELATIVIDADE DE EINSTEIN", font=f_sub2, fill=(186, 218, 240), anchor="mm")
    dc.line((80*S, 382*S, 640*S, 382*S), fill=(68, 100, 128), width=1*S)
    dc.text((360*S, 416*S), "+38 MICROSSEGUNDOS — +11 KM / DIA", font=f_head2, fill=(244, 240, 228), anchor="mm")
    dc.line((124*S, 480*S, 124*S, 820*S), fill=(116, 158, 188), width=2*S)
    dc.line((124*S, 820*S, 620*S, 820*S), fill=(116, 158, 188), width=2*S)
    for val, lbl in [(11.0, "11 km"), (6.0, "6 km"), (2.0, "2 km")]:
        ty = int((820 - (val / 12.0) * 320) * S)
        dc.line((116*S, ty, 132*S, ty), fill=(150, 192, 218), width=2*S)
        dc.text((106*S, ty), lbl, font=f_lbl2, fill=(166, 206, 232), anchor="rm")
    for tx, lbl in [(144*S, "0h"), (292*S, "8h"), (440*S, "16h"), (588*S, "24h")]:
        dc.line((tx, 812*S, tx, 828*S), fill=(150, 192, 218), width=2*S)
        dc.text((tx, 846*S), lbl, font=f_sub2, fill=(140, 178, 204), anchor="mm")
    dc.text((360*S, 968*S), "ÓRBITA A 20.200 KM · ERRO ACUMULADO POR HORA", font=f_sub2, fill=(168, 200, 222), anchor="mm")
    ch2.resize((720, 1280), Image.Resampling.LANCZOS).save(assets / "chart_bg.jpg", quality=92)

    # 3. Circular Orbital Radar Portal (center 360,690, r=236)
    pt2 = make_grid(720 * S, 1280 * S, (12, 15, 20), (20, 26, 36), (34, 44, 60), step=32 * S, major_every=4, seed=1204)
    dp = ImageDraw.Draw(pt2)
    cx, cy, r_in, r_out = 360 * S, 690 * S, 236 * S, 276 * S
    dp.ellipse((cx - r_out, cy - r_out, cx + r_out, cy + r_out), fill=(18, 22, 28), outline=(196, 186, 156), width=4 * S)
    for k in range(24):
        ang = k * (2 * np.pi / 24)
        x1, y1 = cx + int((r_in + 8 * S) * np.cos(ang)), cy + int((r_in + 8 * S) * np.sin(ang))
        x2, y2 = cx + int((r_out - 10 * S) * np.cos(ang)), cy + int((r_out - 10 * S) * np.sin(ang))
        dp.line((x1, y1, x2, y2), fill=(178, 170, 146), width=2 * S)
    dp.ellipse((cx - r_in, cy - r_in, cx + r_in, cy + r_in), fill=(10, 10, 12), outline=(196, 186, 156), width=3 * S)
    dp.text((360 * S, 336 * S), "SINCRONIA ORBITAL · RELATIVIDADE GERAL", font=f_sub2, fill=(202, 210, 222), anchor="mm")
    pt2.resize((720, 1280), Image.Resampling.LANCZOS).save(assets / "portal_bg.jpg", quality=92)

    # 4. Warm Archival Clock Correction Ledger
    lg2 = make_grid(720 * S, 1280 * S, (220, 212, 196), (202, 194, 178), (174, 166, 150), step=28 * S, major_every=5, seed=1205)
    dl = ImageDraw.Draw(lg2)
    dl.rectangle((48*S, 356*S, 672*S, 980*S), outline=(72, 66, 56), width=2*S)
    dl.text((360*S, 392*S), "CORREÇÃO RELATIVÍSTICA · CONSTELAÇÃO GPS", font=f_sub2, fill=(48, 44, 38), anchor="mm")
    dl.line((72*S, 418*S, 648*S, 418*S), fill=(120, 110, 96), width=1*S)
    rows = [
        ("01 · Altitude Órbita", "20.200 KM"),
        ("02 · Gravidade Fraca", "+45 us / DIA"),
        ("03 · Velocidade 14 mil km/h", "-7 us / DIA"),
        ("04 · Desvio Líquido", "+38 us / DIA"),
        ("05 · Erro Velocidade Luz", "11,4 KM / DIA"),
        ("06 · Ajuste Atômico", "10.229999995 MHz"),
    ]
    for r, (lbl, val) in enumerate(rows):
        ry = (470 + r * 72) * S
        dl.line((88*S, ry, 632*S, ry), fill=(160, 152, 138), width=1*S)
        dl.text((96*S, ry - 20*S), lbl, font=f_sub2, fill=(78, 70, 58))
        dl.text((624*S, ry - 20*S), val, font=f_sub2, fill=(148, 36, 28), anchor="ra")
    dl.text((360*S, 938*S), "SEM RELATIVIDADE O MAPA FALHA EM HORAS", font=f_sub2, fill=(58, 48, 38), anchor="mm")
    lg2.resize((720, 1280), Image.Resampling.LANCZOS).save(assets / "ledger_bg.jpg", quality=92)
    print("[make_ep12_charts] Done.")


if __name__ == "__main__":
    main()
