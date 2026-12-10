#!/usr/bin/env python3
"""Procedural tactile manila dossier folder PNG cutout + centered doorway portal frame."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def make_folder(out_path: Path):
    W, H = 560, 680
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(77)

    # Back folder leaf with top tab
    d.rounded_rectangle((46, 56, 250, 120), radius=14, fill=(198, 174, 130, 255), outline=(112, 92, 62, 255), width=3)
    d.rounded_rectangle((46, 92, 514, 636), radius=12, fill=(208, 184, 140, 255), outline=(112, 92, 62, 255), width=3)
    # Subtle paper inner shadow & front leaf
    d.rectangle((62, 114, 496, 616), fill=(238, 232, 218, 255), outline=(180, 170, 150, 255), width=2)
    d.rounded_rectangle((54, 124, 522, 644), radius=12, fill=(218, 194, 148, 255), outline=(112, 92, 62, 255), width=3)

    # Tactile paper grain inside alpha
    arr = np.array(img, dtype=np.float32)
    noise = rng.normal(0, 4.5, (H, W, 1)).astype(np.float32)
    mask = (arr[:, :, 3:4] > 0).astype(np.float32)
    arr[:, :, :3] = np.clip(arr[:, :, :3] + noise * mask, 0, 255)
    img = Image.fromarray(arr.astype(np.uint8))
    d = ImageDraw.Draw(img)

    # Brass clasp fastener & red classification stamp
    d.ellipse((264, 168, 312, 216), fill=(196, 158, 72, 255), outline=(92, 68, 24, 255), width=3)
    d.ellipse((278, 182, 298, 202), fill=(142, 108, 42, 255))
    d.rectangle((140, 290, 436, 372), outline=(146, 36, 30, 255), width=5)
    f_lbl = ImageFont.truetype(r"C:\Windows\Fonts\courbd.ttf", 34) if Path(r"C:\Windows\Fonts\courbd.ttf").exists() else ImageFont.load_default()
    f_tab = ImageFont.truetype(r"C:\Windows\Fonts\courbd.ttf", 22) if Path(r"C:\Windows\Fonts\courbd.ttf").exists() else ImageFont.load_default()
    d.text((148, 86), "CAP. 04", font=f_tab, fill=(42, 34, 24, 255), anchor="mm")
    d.text((288, 331), "MEMÓRIA", font=f_lbl, fill=(146, 36, 30, 255), anchor="mm")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path)
    print(f"[make_folder] Saved {out_path}")


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    make_folder(root / "assets" / "file_folder.png")
