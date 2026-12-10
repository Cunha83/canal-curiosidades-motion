#!/usr/bin/env python3
"""Procedural Look A editorial surfaces and pen nib calibration."""
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image


def make_paper_surface(w: int, h: int, base_rgb: tuple, coarse_amp: float, fine_amp: float, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    arr = np.zeros((h, w, 3), dtype=np.float32)
    arr[:, :] = base_rgb
    coarse = rng.normal(0, 1.0, (max(4, h // 28), max(4, w // 28))).astype(np.float32)
    coarse = cv2.resize(coarse, (w, h), interpolation=cv2.INTER_CUBIC)
    coarse = cv2.GaussianBlur(coarse, (0, 0), 16)
    med = rng.normal(0, 1.0, (max(8, h // 8), max(8, w // 8))).astype(np.float32)
    med = cv2.resize(med, (w, h), interpolation=cv2.INTER_LINEAR)
    # Subtle vertical paper fibers (no Voronoi)
    fiber = rng.normal(0, 1.0, (1, w)).astype(np.float32)
    fiber = np.repeat(fiber, h, axis=0) * 1.4
    fine = rng.normal(0, fine_amp, (h, w)).astype(np.float32)
    delta = coarse * coarse_amp + med * (coarse_amp * 0.45) + fiber + fine
    for c in range(3):
        arr[:, :, c] += delta
    return np.clip(arr, 0, 255).astype(np.uint8)


def main():
    root = Path(__file__).resolve().parent.parent
    assets = root / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    raw = root / "raw_assets"

    # 1. Dark studio paper (#0b0b0b)
    dark = make_paper_surface(720, 1280, (11, 11, 12), coarse_amp=4.2, fine_amp=2.6, seed=11)
    # Subtle calibrated CRT hairline grid
    dark[::80, :] = np.clip(dark[::80, :].astype(np.int16) + 7, 0, 255).astype(np.uint8)
    dark[:, ::80] = np.clip(dark[:, ::80].astype(np.int16) + 7, 0, 255).astype(np.uint8)
    Image.fromarray(dark).save(assets / "bg_dark_paper.jpg", quality=92)

    # 2. Editorial gray paper (#bfc0bf)
    gray = make_paper_surface(720, 1280, (191, 192, 191), coarse_amp=5.5, fine_amp=3.0, seed=22)
    Image.fromarray(gray).save(assets / "bg_gray_paper.jpg", quality=92)

    # 3. Dark microfilm lab grid (#0a1a28)
    micro = make_paper_surface(720, 1280, (10, 26, 40), coarse_amp=4.0, fine_amp=2.4, seed=33)
    for y in range(0, 1280, 40):
        step = 18 if y % 160 == 0 else 8
        micro[y, :] = np.clip(micro[y, :].astype(np.int16) + np.array([step // 2, step, step + 6]), 0, 255).astype(np.uint8)
    for x in range(0, 720, 40):
        step = 18 if x % 160 == 0 else 8
        micro[:, x] = np.clip(micro[:, x].astype(np.int16) + np.array([step // 2, step, step + 6]), 0, 255).astype(np.uint8)
    Image.fromarray(micro).save(assets / "bg_microfilm.jpg", quality=92)

    # 4. Copy & fit 9:16 editorial photo backgrounds into assets/
    for name in ["brain_anatomy.jpg", "eye_macro.jpg", "cork_evidence_bg.jpg"]:
        src = raw / name
        if src.exists():
            im = Image.open(src).convert("RGB")
            tw, th = 720, 1280
            scale = max(tw / im.width, th / im.height)
            im = im.resize((int(round(im.width * scale)), int(round(im.height * scale))), Image.LANCZOS)
            lx = (im.width - tw) // 2
            ty = (im.height - th) // 2
            im = im.crop((lx, ty, lx + tw, ty + th))
            im.save(assets / name, quality=92)

    # 5. Measure exact pen nib coordinate inside hand_pen.png if present
    hp = assets / "hand_pen.png"
    if hp.exists():
        rgba = np.array(Image.open(hp).convert("RGBA"))
        h, w = rgba.shape[:2]
        ys, xs = np.where(rgba[:, :, 3] > 100)
        if len(xs) > 0:
            # Nib points upper-left: minimize x + y among opaque pixels
            idx = int(np.argmin(xs.astype(np.float32) + ys.astype(np.float32)))
            nx, ny = float(xs[idx]) / float(w), float(ys[idx]) / float(h)
        else:
            nx, ny = 0.08, 0.08
        (assets / "pen_nib_coords.json").write_text(
            json.dumps({"width": w, "height": h, "ntip_x": round(nx, 4), "ntip_y": round(ny, 4)}, indent=2)
        )
        print(f"[build_surfaces] Pen nib coords: ({nx:.4f}, {ny:.4f}) on {w}x{h}")

    print("[build_surfaces] Surfaces ready in", assets)


if __name__ == "__main__":
    main()
