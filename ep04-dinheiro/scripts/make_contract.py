#!/usr/bin/env python3
"""Procedural aged parchment monetary treaty sheet for EP04 Hand-Follow-Path."""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main():
    root = Path(__file__).resolve().parent.parent
    out = root / "assets" / "contract_bg.jpg"
    W, H = 720, 1280
    rng = np.random.default_rng(404)
    arr = np.zeros((H, W, 3), dtype=np.float32)
    arr[:, :] = (228, 214, 186)
    low = rng.normal(0, 1.0, (H // 24, W // 24)).astype(np.float32)
    low = cv2.resize(low, (W, H), interpolation=cv2.INTER_CUBIC)
    low = cv2.GaussianBlur(low, (0, 0), 18)
    arr += low[:, :, None] * 10.0
    arr += rng.normal(0, 4.5, (H, W, 1)).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    dist = np.hypot((xx - W * 0.5) / (W * 0.65), (yy - H * 0.5) / (H * 0.65))
    arr *= np.clip(1.0 - 0.18 * (dist ** 2), 0.76, 1.0)[:, :, None]
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))

    d = ImageDraw.Draw(img)
    ink, mid, faint, red = (34, 28, 22), (76, 66, 54), (138, 124, 102), (142, 34, 28)
    d.rectangle((38, 42, W - 38, H - 42), outline=ink, width=4)
    d.rectangle((48, 52, W - 48, H - 52), outline=mid, width=1)

    f_h1 = font([r"C:\Windows\Fonts\georgiab.ttf"], 30)
    f_sub = font([r"C:\Windows\Fonts\courbd.ttf"], 16)
    f_body = font([r"C:\Windows\Fonts\georgia.ttf"], 19)
    f_clause = font([r"C:\Windows\Fonts\georgiab.ttf"], 28)

    d.text((W // 2, 330), "PACTO MONETÁRIO FIDUCIÁRIO", font=f_sub, fill=red, anchor="mm")
    d.line((90, 355, W - 90, 355), fill=mid, width=2)
    d.text((W // 2, 396), "CLÁUSULA ÚNICA DE CIRCULAÇÃO", font=f_h1, fill=ink, anchor="mm")

    lines_top = [
        "Artigo 1.º — As partes reconhecem que a cédula emitida",
        "não depende de reserva metálica depositada em cofre,",
        "sustentando seu poder de troca exclusivamente sobre o",
    ]
    y = 456
    for ln in lines_top:
        d.text((W // 2, y), ln, font=f_body, fill=mid, anchor="mm")
        y += 38

    # Hero circled phrase centered at (360, 640) for Hand-Follow-Path
    d.text((W // 2, 636), "ACORDO DE CONFIANÇA", font=f_clause, fill=ink, anchor="mm")
    d.line((130, 668, W - 130, 668), fill=faint, width=1)

    lines_bot = [
        "Artigo 2.º — Cada cidadão aceita o presente instrumento",
        "pela expectativa mútua de aceitação contínua no comércio.",
        "Assinado em consenso coletivo permanente.",
    ]
    y = 736
    for ln in lines_bot:
        d.text((W // 2, y), ln, font=f_body, fill=mid, anchor="mm")
        y += 38

    d.line((120, 960, 320, 960), fill=ink, width=2)
    d.line((400, 960, 600, 960), fill=ink, width=2)
    d.text((220, 982), "TESOURO", font=f_sub, fill=mid, anchor="mm")
    d.text((500, 982), "CIDADÃO", font=f_sub, fill=mid, anchor="mm")

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, quality=92)
    print(f"[make_contract] Saved {out}")


if __name__ == "__main__":
    main()
