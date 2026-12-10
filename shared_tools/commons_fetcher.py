#!/usr/bin/env python3
"""Fetch real public-domain photography & archival plates from Wikimedia Commons with rate limiting."""
import argparse
import time
from io import BytesIO
from pathlib import Path
import numpy as np
import requests
from PIL import Image, ImageEnhance


API = "https://commons.wikimedia.org/w/api.php"
HEADERS = {"User-Agent": "DocumentaryCollageMotionSkill/2.0 (Educational Documentary Production)"}


def _get_json(params: dict):
    for attempt in range(4):
        time.sleep(1.0 + attempt * 1.5)
        r = requests.get(API, params=params, headers=HEADERS, timeout=25)
        if r.status_code in (429, 503) or not r.text.strip():
            continue
        r.raise_for_status()
        return r.json()
    raise RuntimeError(f"Wikimedia API failed after retries for params={params}")


def search_and_download(query: str, out_path: Path, bw: bool = False, min_w: int = 500, pick: int = 0):
    params = {
        "action": "query",
        "generator": "search",
        "gsrsearch": f"{query} filetype:bitmap",
        "gsrnamespace": 6,
        "gsrlimit": 12,
        "prop": "imageinfo",
        "iiprop": "url|size|mime",
        "iiurlwidth": 1200,
        "format": "json",
    }
    data = _get_json(params)
    pages = data.get("query", {}).get("pages", {})
    candidates = []
    for p in pages.values():
        infos = p.get("imageinfo", [])
        if not infos:
            continue
        info = infos[0]
        mime = info.get("mime", "")
        if mime not in ("image/jpeg", "image/png"):
            continue
        w = int(info.get("thumbwidth") or info.get("width") or 0)
        h = int(info.get("thumbheight") or info.get("height") or 0)
        if w < min_w or h < 350:
            continue
        url = info.get("thumburl") or info.get("url")
        if url:
            candidates.append((p.get("index", 999), p.get("title", ""), url, w, h))

    candidates.sort(key=lambda x: x[0])
    if not candidates:
        raise RuntimeError(f"No suitable Wikimedia Commons images found for query: {query}")

    chosen = candidates[min(pick, len(candidates) - 1)]
    time.sleep(0.5)
    resp = requests.get(chosen[2], headers=HEADERS, timeout=30)
    resp.raise_for_status()
    im = Image.open(BytesIO(resp.content)).convert("RGB")

    if bw:
        im = im.convert("L")
        im = ImageEnhance.Contrast(im).enhance(1.20)
        arr = np.array(im, dtype=np.float32)
        rng = np.random.default_rng(42)
        arr = np.clip(arr + rng.normal(0, 4.0, arr.shape), 0, 255).astype(np.uint8)
        im = Image.fromarray(arr).convert("RGB")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_path, quality=93)
    print(f"[commons_fetcher] {chosen[1]} ({im.width}x{im.height}) -> {out_path}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("query")
    p.add_argument("out_path")
    p.add_argument("--bw", action="store_true")
    p.add_argument("--min-w", type=int, default=500)
    p.add_argument("--pick", type=int, default=0)
    args = p.parse_args()
    search_and_download(args.query, Path(args.out_path), bw=args.bw, min_w=args.min_w, pick=args.pick)


if __name__ == "__main__":
    main()
