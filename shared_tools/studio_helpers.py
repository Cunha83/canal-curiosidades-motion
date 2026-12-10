#!/usr/bin/env python3
"""Shared studio utilities for Documentary Collage Motion (surfaces, broadsheets, Gate 2/3 sheets)."""
import argparse
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont


SERIF_BOLD = [r"C:\Windows\Fonts\georgiab.ttf", r"C:\Windows\Fonts\timesbd.ttf"]
SERIF_REG = [r"C:\Windows\Fonts\georgia.ttf", r"C:\Windows\Fonts\times.ttf"]
MONO = [r"C:\Windows\Fonts\courbd.ttf", r"C:\Windows\Fonts\consolab.ttf"]


def load_font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_paper_surface(w: int, h: int, base_rgb: tuple, coarse_amp: float, fine_amp: float, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    arr = np.zeros((h, w, 3), dtype=np.float32)
    arr[:, :] = base_rgb
    coarse = rng.normal(0, 1.0, (max(4, h // 28), max(4, w // 28))).astype(np.float32)
    coarse = cv2.resize(coarse, (w, h), interpolation=cv2.INTER_CUBIC)
    coarse = cv2.GaussianBlur(coarse, (0, 0), 16)
    med = rng.normal(0, 1.0, (max(8, h // 8), max(8, w // 8))).astype(np.float32)
    med = cv2.resize(med, (w, h), interpolation=cv2.INTER_LINEAR)
    fiber = np.repeat(rng.normal(0, 1.0, (1, w)).astype(np.float32), h, axis=0) * 1.4
    fine = rng.normal(0, fine_amp, (h, w)).astype(np.float32)
    delta = coarse * coarse_amp + med * (coarse_amp * 0.45) + fiber + fine
    for c in range(3):
        arr[:, :, c] += delta
    return np.clip(arr, 0, 255).astype(np.uint8)


def cmd_surfaces(args):
    ep = Path(args.ep_dir)
    assets = ep / "assets"
    raw = ep / "raw_assets"
    assets.mkdir(parents=True, exist_ok=True)

    dark = make_paper_surface(720, 1280, (11, 11, 12), 4.2, 2.6, seed=11)
    dark[::80, :] = np.clip(dark[::80, :].astype(np.int16) + 7, 0, 255).astype(np.uint8)
    dark[:, ::80] = np.clip(dark[:, ::80].astype(np.int16) + 7, 0, 255).astype(np.uint8)
    Image.fromarray(dark).save(assets / "bg_dark_paper.jpg", quality=92)

    gray = make_paper_surface(720, 1280, (191, 192, 191), 5.5, 3.0, seed=22)
    Image.fromarray(gray).save(assets / "bg_gray_paper.jpg", quality=92)

    micro = make_paper_surface(720, 1280, (10, 26, 40), 4.0, 2.4, seed=33)
    for y in range(0, 1280, 40):
        step = 18 if y % 160 == 0 else 8
        micro[y, :] = np.clip(micro[y, :].astype(np.int16) + np.array([step // 2, step, step + 6]), 0, 255).astype(np.uint8)
    for x in range(0, 720, 40):
        step = 18 if x % 160 == 0 else 8
        micro[:, x] = np.clip(micro[:, x].astype(np.int16) + np.array([step // 2, step, step + 6]), 0, 255).astype(np.uint8)
    Image.fromarray(micro).save(assets / "bg_microfilm.jpg", quality=92)

    for bg_name in args.bgs:
        src = raw / bg_name
        if src.exists():
            im = Image.open(src).convert("RGB")
            tw, th = 720, 1280
            scale = max(tw / im.width, th / im.height)
            im = im.resize((int(round(im.width * scale)), int(round(im.height * scale))), Image.LANCZOS)
            lx, ty = (im.width - tw) // 2, (im.height - th) // 2
            im.crop((lx, ty, lx + tw, ty + th)).save(assets / bg_name, quality=92)
    print(f"[studio_helpers] Surfaces ready in {assets}")


def wrap_paragraphs(draw: ImageDraw.ImageDraw, paragraphs: list[str], fnt: ImageFont.ImageFont, max_w: int):
    out = []
    for p in paragraphs:
        words = p.split()
        cur = ""
        for w in words:
            cand = f"{cur} {w}".strip()
            if draw.textlength(cand, font=fnt) <= max_w:
                cur = cand
            else:
                if cur:
                    out.append(cur)
                cur = w
        if cur:
            out.append(cur)
        out.append("")
    return out


def paper_bg(w, h, base_rgb, seed):
    rng = np.random.default_rng(seed)
    arr = np.zeros((h, w, 3), dtype=np.float32)
    arr[:, :] = base_rgb
    low = rng.normal(0, 1.0, (h // 24, w // 24)).astype(np.float32)
    low = cv2.resize(low, (w, h), interpolation=cv2.INTER_CUBIC)
    low = cv2.GaussianBlur(low, (0, 0), 18)
    arr += low[:, :, None] * 9.0
    arr += rng.normal(0, 4.5, (h, w, 1)).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.hypot((xx - w * 0.5) / (w * 0.65), (yy - h * 0.5) / (h * 0.65))
    arr *= np.clip(1.0 - 0.14 * (dist ** 2), 0.80, 1.0)[:, :, None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def cmd_broadsheets(args):
    ep = Path(args.ep_dir)
    assets = ep / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(Path(args.config_json).read_text(encoding="utf-8"))

    W, H, M = 768, 1328, 48
    ink, mid, faint, red = (32, 28, 24), (74, 66, 56), (130, 120, 106), (142, 34, 28)
    f_mast = load_font(SERIF_BOLD, 42)
    f_sub = load_font(MONO, 15)
    f_head = load_font(SERIF_BOLD, 24)
    f_body = load_font(SERIF_REG, 16)
    f_mono = load_font(MONO, 16)

    for sheet in cfg["sheets"]:
        idx = int(sheet["idx"])
        bg_rgb = tuple(sheet["bg_rgb"])
        img = paper_bg(W, H, bg_rgb, seed=300 + idx)
        d = ImageDraw.Draw(img)
        d.line((M, 58, W - M, 58), fill=ink, width=4)
        d.line((M, 66, W - M, 66), fill=ink, width=1)
        d.text((W // 2, 98), sheet["masthead"], font=f_mast, fill=ink, anchor="mm")
        d.line((M, 132, W - M, 132), fill=mid, width=2)
        d.text((M, 144), sheet["subhead"], font=f_sub, fill=mid)
        d.text((W - M, 144), sheet.get("year", f"ANO {1964 + idx * 3}"), font=f_sub, fill=mid, anchor="ra")
        d.line((M, 172, W - M, 172), fill=ink, width=2)
        d.text((W // 2, 206), sheet["headline"], font=f_head, fill=red if idx % 2 == 0 else ink, anchor="mm")
        d.line((M, 234, W - M, 234), fill=faint, width=1)

        if sheet["kind"] == "broadsheet":
            col_w = (W - 2 * M - 32) // 2
            x_positions = [M, M + col_w + 32]
            d.line((M + col_w + 16, 248, M + col_w + 16, H - 64), fill=faint, width=1)
            for ci, (cx, paras) in enumerate(zip(x_positions, [sheet["col1"], sheet["col2"]])):
                y = 258
                d.text((cx, y), f"COLUNA 0{ci + 1}", font=f_sub, fill=red if ci == 0 else mid)
                y += 28
                d.line((cx, y, cx + col_w, y), fill=mid, width=1)
                y += 18
                for ln in wrap_paragraphs(d, paras, f_body, col_w - 4):
                    if y > H - 78:
                        break
                    if ln == "":
                        y += 10
                    else:
                        d.text((cx, y), ln, font=f_body, fill=ink)
                        y += 24
        else:
            y = 264
            for r_i, row in enumerate(sheet["rows"]):
                if y > H - 72:
                    break
                d.line((M, y + 32, W - M, y + 32), fill=red if r_i % 5 == 0 else faint, width=1)
                d.text((M + 8, y), row[0], font=f_mono, fill=ink)
                d.text((W - M - 140, y), row[1], font=f_mono, fill=mid, anchor="ra")
                d.text((W - M - 8, y), row[2], font=f_mono, fill=red, anchor="ra")
                y += 46

        ImageEnhance.Contrast(img).enhance(0.88).save(assets / f"tex_news_swap_{idx}.jpg", quality=92)
    print(f"[studio_helpers] Built 4 broadsheets/ledgers in {assets}")


def cmd_tile_gate2(args):
    ep = Path(args.ep_dir)
    files = sorted((ep / "audit" / "gate2_frames").glob("*.png"))
    if not files:
        raise FileNotFoundError("No PNG snapshots found in audit/gate2_frames")
    cols, rows = 6, (len(files) + 5) // 6
    tw, th, pad_top = 270, 480, 34
    sheet = Image.new("RGB", (cols * tw, rows * (th + pad_top)), (16, 16, 18))
    draw = ImageDraw.Draw(sheet)
    fnt = load_font(MONO, 17)
    for i, fp in enumerate(files):
        r, c = divmod(i, cols)
        x, y = c * tw, r * (th + pad_top)
        im = Image.open(fp).convert("RGB").resize((tw - 6, th - 6), Image.Resampling.LANCZOS)
        sheet.paste(im, (x + 3, y + pad_top))
        draw.text((x + 8, y + 6), f"#{i + 1:02d} {fp.stem}", font=fnt, fill=(242, 238, 224))
    out_p = ep / "audit" / "gate2_sheet.png"
    sheet.save(out_p, quality=92)
    print(f"[studio_helpers] Tiled {len(files)} frames -> {out_p}")


def cmd_extract_gate3(args):
    ep = Path(args.ep_dir)
    vid = ep / "out_master.mp4"
    cap = cv2.VideoCapture(str(vid))
    if not cap.isOpened():
        raise FileNotFoundError(f"Cannot open {vid}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fnt = load_font(MONO, 17)

    cfg = json.loads(Path(args.config_json).read_text(encoding="utf-8"))
    stamps = cfg["stamps_24"]
    seams = cfg["seams"]

    tw, th, pad_top = 270, 480, 34
    s24 = Image.new("RGB", (6 * tw, 4 * (th + pad_top)), (16, 16, 18))
    d24 = ImageDraw.Draw(s24)
    for i, t in enumerate(stamps[:24]):
        idx = min(total - 1, int(round(t * fps)))
        cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, idx))
        ok, fr = cap.read()
        if not ok:
            continue
        r, c = divmod(i, 6)
        x, y = c * tw, r * (th + pad_top)
        im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).resize((tw - 6, th - 6), Image.Resampling.LANCZOS)
        s24.paste(im, (x + 3, y + pad_top))
        d24.text((x + 8, y + 6), f"#{i + 1:02d} t={t:.2f}s (F{idx + 1})", font=fnt, fill=(242, 238, 224))
    s24.save(ep / "audit" / "gate3_sheet.png", quality=92)

    sw, sh, spad = 260, 462, 36
    sseam = Image.new("RGB", (4 * sw, len(seams) * (sh + spad)), (14, 14, 16))
    dseam = ImageDraw.Draw(sseam)
    for row_i, (label, cut_t) in enumerate(seams):
        cut_idx = int(round(cut_t * fps))
        active_cut = cut_idx + ((2 - (cut_idx % 3)) % 3)
        ticks = [active_cut - 6, active_cut - 3, active_cut, active_cut + 3]
        y0 = row_i * (sh + spad)
        dseam.text((10, y0 + 6), f"{label} (cut @ {cut_t:.2f}s)", font=fnt, fill=(245, 225, 110))
        for ci, fi in enumerate(ticks):
            fi = max(0, min(total - 1, fi))
            cap.set(cv2.CAP_PROP_POS_FRAMES, fi)
            ok, fr = cap.read()
            if not ok:
                continue
            im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).resize((sw - 6, sh - 6), Image.Resampling.LANCZOS)
            sseam.paste(im, (ci * sw + 3, y0 + spad))
            dseam.text((ci * sw + 10, y0 + spad + 6), f"F{fi + 1} ({fi / fps:.2f}s)", font=fnt, fill=(255, 255, 255))
    sseam.save(ep / "audit" / "gate3_seams.png", quality=92)
    cap.release()
    print(f"[studio_helpers] Saved gate3_sheet.png and gate3_seams.png in {ep / 'audit'}")


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sp1 = sub.add_parser("surfaces")
    sp1.add_argument("ep_dir")
    sp1.add_argument("--bgs", nargs="*", default=[])
    sp1.set_defaults(func=cmd_surfaces)

    sp2 = sub.add_parser("broadsheets")
    sp2.add_argument("ep_dir")
    sp2.add_argument("config_json")
    sp2.set_defaults(func=cmd_broadsheets)

    sp3 = sub.add_parser("tile-gate2")
    sp3.add_argument("ep_dir")
    sp3.set_defaults(func=cmd_tile_gate2)

    sp4 = sub.add_parser("extract-gate3")
    sp4.add_argument("ep_dir")
    sp4.add_argument("config_json")
    sp4.set_defaults(func=cmd_extract_gate3)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
