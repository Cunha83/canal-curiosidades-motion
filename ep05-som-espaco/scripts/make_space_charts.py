#!/usr/bin/env python3
"""Procedural astronomical spectrogram paper, 4 CRT oscilloscope frames, and tight radio dish crop for EP05."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_grid(w, h, base_rgb, grid_rgb, major_rgb, step=24, major_every=5, seed=505):
    rng = np.random.default_rng(seed)
    arr = np.zeros((h, w, 3), dtype=np.float32)
    arr[:, :] = base_rgb
    arr += rng.normal(0, 3.2, (h, w, 1)).astype(np.float32)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    for idx, x in enumerate(range(0, w, step)):
        c = major_rgb if idx % major_every == 0 else grid_rgb
        d.line((x, 0, x, h), fill=c, width=1)
    for idx, y in enumerate(range(0, h, step)):
        c = major_rgb if idx % major_every == 0 else grid_rgb
        d.line((0, y, w, y), fill=c, width=1)
    return img


def main():
    root = Path(__file__).resolve().parent.parent
    assets = root / "assets"
    raw = root / "raw_assets"
    assets.mkdir(parents=True, exist_ok=True)

    f_mono = font([r"C:\Windows\Fonts\courbd.ttf"], 17)
    f_sub = font([r"C:\Windows\Fonts\consolab.ttf"], 15)
    f_head = font([r"C:\Windows\Fonts\georgiab.ttf"], 22)

    # 0. Dark archival grid background (720x1280) for s08 & s10
    bg_g = make_grid(720, 1280, (11, 11, 13), (20, 26, 32), (34, 44, 54), step=30, major_every=4, seed=500)
    bg_g.save(assets / "bg_grid.jpg", quality=92)

    # 1. Dark millimeter spectrogram background (720x1280) for s05 Hand-Follow-Path
    spec = make_grid(720, 1280, (14, 21, 30), (24, 38, 52), (42, 68, 92), step=24, major_every=5, seed=501)
    ds = ImageDraw.Draw(spec)
    ds.rectangle((48, 300, 672, 920), outline=(88, 134, 168), width=2)
    ds.text((360, 336), "OBSERVATÓRIO CHANDRA · AGLOMERADO DE PERSEU", font=f_sub, fill=(195, 222, 238), anchor="mm")
    ds.line((76, 360, 644, 360), fill=(68, 108, 138), width=1)
    ds.text((360, 392), "TRADUÇÃO ACÚSTICA: 57 OITAVAS ABAIXO", font=f_head, fill=(244, 240, 228), anchor="mm")
    ds.line((80, 640, 640, 640), fill=(95, 138, 166), width=2)
    for tx in range(80, 641, 70):
        ds.line((tx, 632, tx, 648), fill=(150, 190, 214), width=2)
    ds.text((90, 886), "PRESSÃO DE GÁS INTERESTELAR · Hz/10^-15", font=f_mono, fill=(150, 186, 210))
    spec.save(assets / "spectrogram_bg.jpg", quality=92)

    # 2. 4 CRT Oscilloscope Stop-Motion Frames (768x1328) for s06
    for i in range(1, 5):
        osc = make_grid(768, 1328, (11, 18, 22), (20, 34, 42), (38, 62, 74), step=24, major_every=4, seed=510 + i)
        do = ImageDraw.Draw(osc)
        do.rectangle((48, 56, 720, 1272), outline=(90, 148, 168), width=3)
        do.text((384, 118), f"REGISTRO OSCILOSCÓPICO · CANAL 0{i}", font=f_mono, fill=(168, 214, 226), anchor="mm")
        do.text((384, 152), "ESPECTRO GRAVE DETECTADO · PERSEU 2022", font=f_sub, fill=(224, 92, 74), anchor="mm")
        do.line((72, 180, 696, 180), fill=(64, 108, 124), width=2)

        # Dual waveform bands cleanly above/below center #placard (top 470..710)
        for band_y, amp, phase in [(310, 44 + i * 8, i * 0.9), (980, 52 + (5 - i) * 7, i * 1.3 + 0.5)]:
            pts = []
            for x in range(72, 697, 6):
                t = (x - 72) / 624.0
                env = np.sin(np.pi * t) ** 1.15
                y = band_y + np.sin(t * 22.0 + phase) * amp * env + np.cos(t * 47.0 - phase) * (amp * 0.32) * env
                pts.append((x, float(y)))
            do.line((72, band_y, 696, band_y), fill=(48, 86, 102), width=1)
            do.line(pts, fill=(108, 210, 232) if i % 2 else (232, 198, 96), width=4)

        do.text((384, 1160), f"AMPLITUDE DE PRESSÃO · QUADRO #{i}/04", font=f_mono, fill=(176, 208, 218), anchor="mm")
        osc.save(assets / f"osc_swap_{i}.jpg", quality=92)

    # 3. Tight VLA single-dish crop on bright cloudy sky for clean rembg cutout
    tel_src = raw / "telescope.jpg"
    if tel_src.exists():
        im = Image.open(tel_src).convert("RGB")
        # Crop rightmost foreground dish cleanly against bright clouds
        w, h = im.size
        crop = im.crop((int(w * 0.72), int(h * 0.34), int(w * 0.97), int(h * 0.69)))
        crop.save(raw / "telescope_dish_crop.jpg", quality=95)

    print("[make_space_charts] Generated spectrogram_bg, 4 osc_swap frames, and telescope_dish_crop.")


if __name__ == "__main__":
    main()
