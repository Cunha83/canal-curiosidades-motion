#!/usr/bin/env python3
"""Tile 24 HyperFrames snapshot PNGs into a labeled 6x4 Gate 2 QA contact sheet."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def get_font(size=18):
    for p in [r"C:\Windows\Fonts\courbd.ttf", r"C:\Windows\Fonts\consolab.ttf"]:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main():
    root = Path(__file__).resolve().parent.parent
    snap_dir = root / "audit" / "gate2_frames"
    out_path = root / "audit" / "gate2_sheet.png"
    files = sorted(snap_dir.glob("*.png"))
    if not files:
        raise FileNotFoundError(f"No PNG snapshots found in {snap_dir}")

    cols = 6
    rows = (len(files) + cols - 1) // cols
    tw, th = 270, 480
    pad_top = 34
    sheet = Image.new("RGB", (cols * tw, rows * (th + pad_top)), (16, 16, 18))
    draw = ImageDraw.Draw(sheet)
    fnt = get_font(18)

    for i, fp in enumerate(files):
        r, c = divmod(i, cols)
        x, y = c * tw, r * (th + pad_top)
        im = Image.open(fp).convert("RGB").resize((tw - 6, th - 6), Image.Resampling.LANCZOS)
        sheet.paste(im, (x + 3, y + pad_top))
        draw.text((x + 8, y + 6), f"#{i + 1:02d} {fp.stem}", font=fnt, fill=(242, 238, 224))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, quality=92)
    print(f"[tile_gate2] Tiled {len(files)} frames -> {out_path}")


if __name__ == "__main__":
    main()
