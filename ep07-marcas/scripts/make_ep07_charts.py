#!/usr/bin/env python3
"""Procedural Gestalt arrow portal, A-to-Z smile graph, and manifesto paper for EP07."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_grid(w, h, base_rgb, grid_rgb, major_rgb, step=24, major_every=5, seed=707):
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
    f_big = font([r"C:\Windows\Fonts\georgiab.ttf"], 128)
    f_gest = font([r"C:\Windows\Fonts\timesbd.ttf"], 210)

    # 1. Dark CRT grid
    make_grid(720, 1280, (11, 12, 14), (22, 24, 28), (38, 42, 50), step=30, major_every=4, seed=700).save(assets / "bg_grid.jpg", quality=92)

    # 2. Gestalt Negative-Space Proof Sheet (s03)
    ns = make_grid(720, 1280, (232, 226, 212), (218, 212, 198), (196, 188, 174), step=24, major_every=5, seed=702)
    dn = ImageDraw.Draw(ns)
    dn.rectangle((56, 360, 664, 960), outline=(26, 26, 26), width=3)
    dn.text((360, 396), "ESTUDO GESTALT · FIGURA E FUNDO", font=f_sub, fill=(140, 36, 27), anchor="mm")
    dn.line((96, 420, 624, 420), fill=(120, 112, 100), width=1)
    dn.text((220, 640), "E", font=f_gest, fill=(22, 22, 24), anchor="mm")
    dn.text((500, 640), "X", font=f_gest, fill=(22, 22, 24), anchor="mm")
    # Red callout arrow between E and X
    dn.polygon([(315, 624), (375, 624), (375, 598), (422, 640), (375, 682), (375, 656), (315, 656)], fill=(184, 32, 32))
    dn.text((360, 888), "CONTRAFORMAS MOLDAM O OLHAR", font=f_mono, fill=(64, 58, 50), anchor="mm")
    ns.save(assets / "neg_space_bg.jpg", quality=92)

    # 3. Arrow Portal Specimen (s04) — centered circle void at (360, 640)
    ap = make_grid(720, 1280, (226, 220, 206), (214, 208, 192), (194, 186, 170), step=28, major_every=4, seed=704)
    da = ImageDraw.Draw(ap)
    da.rectangle((64, 340, 656, 940), outline=(26, 26, 26), width=4)
    da.text((360, 380), "ESTUDO DE ENTREGA · ESPAÇO NEGATIVO", font=f_sub, fill=(140, 36, 27), anchor="mm")
    # Bold right-pointing geometric arrow silhouette centered at (360, 640)
    da.polygon([(140, 586), (370, 586), (370, 514), (566, 640), (370, 766), (370, 694), (140, 694)], fill=(26, 26, 28))
    ap.save(assets / "arrow_portal_bg.jpg", quality=92)

    # 4. A-to-Z Smile Curve Chart (s05 Hand-Follow-Path)
    az = make_grid(720, 1280, (14, 18, 24), (24, 34, 46), (42, 60, 80), step=24, major_every=5, seed=705)
    dz = ImageDraw.Draw(az)
    dz.rectangle((48, 300, 672, 920), outline=(196, 152, 64), width=2)
    dz.text((360, 338), "ARCO PSICOLÓGICO DE COMPLETUDE", font=f_sub, fill=(224, 198, 134), anchor="mm")
    dz.line((76, 364, 644, 364), fill=(96, 84, 58), width=1)
    dz.text((360, 398), "PROMESSA VISUAL COMPLETA", font=f_head, fill=(244, 240, 228), anchor="mm")
    dz.text((135, 610), "A", font=f_big, fill=(244, 240, 228), anchor="mm")
    dz.text((585, 610), "Z", font=f_big, fill=(244, 240, 228), anchor="mm")
    dz.text((360, 882), "CONEXÃO AFETIVA DO A AO Z", font=f_mono, fill=(214, 188, 122), anchor="mm")
    az.save(assets / "az_smile_bg.jpg", quality=92)

    # 5. Manifesto paper for closing Hand-Follow-Path (s10)
    mf = make_grid(720, 1280, (16, 15, 16), (26, 26, 28), (44, 44, 48), step=30, major_every=4, seed=710)
    mf.save(assets / "manifesto_bg.jpg", quality=92)

    print("[make_ep07_charts] Generated 5 EP07 procedural graphics.")


if __name__ == "__main__":
    main()
