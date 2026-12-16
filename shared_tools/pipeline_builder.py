#!/usr/bin/env python3
"""Zero-defect Season 3 HTML/CSS/GSAP + JSON generator encoding all proven Gate 1/2/3 invariants."""
import json, shutil
from pathlib import Path

ROOT = Path(r"C:\Users\AutoMolasFort\.gemini\antigravity\scratch\canal-curiosidades-motion")


def write_episode_project(cfg):
    ep = ROOT / cfg["slug"]
    (ep / "compositions").mkdir(parents=True, exist_ok=True)
    (ep / "audio").mkdir(parents=True, exist_ok=True)
    (ep / "assets").mkdir(parents=True, exist_ok=True)
    for shared_name in ("hand_pen.png", "walnut_stamp.png", "bg_grid.jpg", "cork_evidence_bg.jpg"):
        src_p = ROOT / "ep11-cafe" / "assets" / shared_name
        dst_p = ep / "assets" / shared_name
        if src_p.exists() and not dst_p.exists():
            shutil.copy2(src_p, dst_p)
    total_dur = cfg["total_duration"]
    durs = cfg["durations"]  # list of 10 floats (multiples of 0.30s) in scene ID order s01..s10
    variant = cfg.get("layout_variant", "classic")
    order_map = {
        "classic": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
        "cold_hook": [1, 0, 2, 3, 4, 5, 6, 7, 8, 9],
        "reverse_proof": [7, 0, 1, 2, 3, 4, 5, 6, 8, 9],
    }
    order = order_map[variant]
    slot_starts = {}
    acc = 0.0
    for pos, scene_idx in enumerate(order):
        slot_starts[scene_idx] = 0.0 if pos == 0 else round(acc - 0.0004, 4)
        acc = round(acc + durs[scene_idx], 2)
    assert abs(acc - total_dur) < 1e-6, f"Duration sum mismatch {acc} vs {total_dur}"
    starts = [slot_starts[i] for i in range(10)]

    # Gate 2 stamps: sample each beat nicely + seam windows + ending
    stamps = cfg["gate2_timestamps"]

    # beats_timing.json
    beats_json = {
        "episode": cfg["slug"],
        "title": cfg["title"],
        "fps": 30,
        "look": cfg.get("look", "A"),
        "layout_variant": variant,
        "vo_duration": cfg["vo_duration"],
        "last_word_end": cfg["last_word_end"],
        "total_duration": total_dur,
        "total_frames": int(round(total_dur * 30)),
        "clips": [
            {"id": f"s{scene_idx+1:02d}", "start": starts[scene_idx], "duration": durs[scene_idx], "beat": cfg["beat_labels"][scene_idx]}
            for scene_idx in order
        ],
        "gate2_timestamps": stamps,
    }
    (ep / "beats_timing.json").write_text(json.dumps(beats_json, indent=2, ensure_ascii=False), encoding="utf-8")

    # audio/foley_cues.json synchronized cleanly with clip starts & action beats
    events = [
        {"t": 0.08, "kind": "thud", "gain": 0.90},
        {"t": round(acc_t(starts, 0, 1.1), 2), "kind": "tick", "gain": 0.50},
        {"t": round(starts[1], 2), "kind": "whoosh", "gain": 0.80},
        {"t": round(starts[1] + 0.35, 2), "kind": "pen", "gain": 0.72},
        {"t": round(starts[1] + 1.15, 2), "kind": "pen", "gain": 0.65},
        {"t": round(starts[2], 2), "kind": "shutter", "gain": 0.80},
        {"t": round(starts[2] + 0.55, 2), "kind": "shutter", "gain": 0.65},
        {"t": round(starts[2] + 1.10, 2), "kind": "shutter", "gain": 0.65},
        {"t": round(starts[3], 2), "kind": "whoosh", "gain": 0.85},
        {"t": round(starts[4], 2), "kind": "whoosh", "gain": 0.60},
        {"t": round(starts[4] + 0.50, 2), "kind": "stamp_slam", "gain": 0.84},
        {"t": round(starts[5], 2), "kind": "paper_rip", "gain": 0.92},
        {"t": round(starts[6], 2), "kind": "thud", "gain": 0.82},
        {"t": round(starts[6] + 0.55, 2), "kind": "tick", "gain": 0.55},
        {"t": round(starts[7], 2), "kind": "whoosh", "gain": 0.82},
        {"t": round(starts[7] + 0.70, 2), "kind": "paper_rustle", "gain": 0.55},
        {"t": round(starts[8], 2), "kind": "shutter", "gain": 0.78},
        {"t": round(starts[8] + 0.60, 2), "kind": "tick", "gain": 0.55},
        {"t": round(starts[9], 2), "kind": "brass_clank", "gain": 0.86},
        {"t": round(starts[9] + 0.42, 2), "kind": "stamp_slam" if cfg["s10_mode"] == "walnut_stamp" else "thud", "gain": 0.95},
    ]
    (ep / "audio" / "foley_cues.json").write_text(json.dumps({"duration": total_dur, "events": events}, indent=2), encoding="utf-8")

    # broadsheets_cfg.json
    (ep / "broadsheets_cfg.json").write_text(json.dumps({"sheets": cfg["broadsheets"]}, indent=2, ensure_ascii=False), encoding="utf-8")

    # gate3_cfg.json
    seams = [
        ["s04->s05 Portal", round(starts[4], 2)],
        ["s05->s06 Torn-Paper Rip", round(starts[5], 2)],
        ["s08->s09 Match-Cut", round(starts[8], 2)],
        [f"s09->s10 {cfg['s10_mode']}", round(starts[9], 2)],
    ]
    (ep / "gate3_cfg.json").write_text(json.dumps({"stamps_24": stamps, "seams": seams}, indent=2, ensure_ascii=False), encoding="utf-8")

    # index.html
    clip_divs = "\n    ".join(
        f'<div id="clip-s{scene_idx+1:02d}" class="clip" data-composition-id="s{scene_idx+1:02d}" data-composition-src="compositions/s{scene_idx+1:02d}.html" data-start="{starts[scene_idx]}" data-duration="{durs[scene_idx]}"></div>'
        for scene_idx in order
    )
    (ep / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>{cfg['title']}</title>
  <style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    html, body {{ width: 720px; height: 1280px; overflow: hidden; background: #0b0b0b; }}
    .clip {{ position: absolute; inset: 0; width: 720px; height: 1280px; overflow: hidden; }}
  </style>
</head>
<body>
  <div id="root" data-composition-id="root" data-width="720" data-height="1280" data-fps="30" data-motion-blur="on">
    <audio id="audio-master" src="assets/audio_master.m4a" data-start="0" data-duration="{total_dur}" data-volume="1"></audio>
    {clip_divs}
  </div>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    window.__timelines = window.__timelines || {{}};
    window.__timelines["root"] = tl;
  </script>
</body>
</html>
""", encoding="utf-8")

    # s01: Dark CRT grid + Hero cutout + headline + bottom sub
    hold1 = round(durs[0] - 0.62, 2)
    exit1 = round(durs[0] - 0.24, 2)
    (ep / "compositions" / "s01.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Playfair+Display:ital,wght@1,600&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#0b0c10}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
#bg{{position:absolute;inset:0;background:url('../assets/bg_grid.jpg') center/100% 100% no-repeat;opacity:.92}}
.glow{{position:absolute;left:90px;top:340px;width:540px;height:540px;background:radial-gradient(circle at 50% 50%,rgba(244,240,228,.16) 0%,rgba(224,60,49,.10) 48%,transparent 74%)}}
#title{{position:absolute;left:48px;right:48px;top:102px;text-align:center;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s01_size',88)}px;line-height:1.16;color:#f4f2ec;letter-spacing:.04em;text-shadow:0 10px 28px rgba(0,0,0,.96)}}
#hero{{position:absolute;left:{cfg.get('s01_left',165)}px;top:{cfg.get('s01_top',360)}px;width:{cfg.get('s01_w',390)}px;height:auto;filter:drop-shadow(0 24px 36px rgba(0,0,0,.92))}}
#sub{{position:absolute;left:64px;right:64px;bottom:124px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:35px;line-height:1.24;color:#e03c31;text-shadow:0 4px 16px rgba(0,0,0,.96)}}
</style></head><body>
<div id="root" data-composition-id="s01" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div><div class="glow"></div>
<div id="title" data-motion-blur="off">{cfg['s01_title']}</div>
<img id="hero" src="../assets/{cfg['s01_img']}" alt="Hero">
<div id="sub" data-motion-blur="off">{cfg['s01_sub']}</div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#title",{{y:48,opacity:0}},{{y:0,opacity:1,duration:0.24,ease:"power4.out"}},0.04);
tl.fromTo("#hero",{{scale:1.14,opacity:0}},{{scale:1.0,opacity:1,duration:0.34,ease:"power3.out"}},0.10);
tl.fromTo("#sub",{{y:24,opacity:0}},{{y:0,opacity:1,duration:0.24,ease:"power4.out"}},0.24);
tl.to("#cam",{{scale:1.06,duration:{hold1},ease:"none"}},0.36);
tl.to("#cam",{{scale:1.72,filter:"blur(14px)",duration:0.24,ease:"power3.in"}},{exit1});
window.__timelines=window.__timelines||{{}};window.__timelines["s01"]=tl;
</script></body></html>""", encoding="utf-8")

    # s02: Hand-Follow-Path chart
    exit2 = round(durs[1] - 0.22, 2)
    (ep / "compositions" / "s02.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Playfair+Display:ital,wght@1,600&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#0e1218}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
#bg{{position:absolute;inset:0;background:url('../assets/chart_bg.jpg') center/100% 100% no-repeat}}
#title{{position:absolute;left:48px;right:48px;top:{cfg.get('s02_top',72)}px;text-align:center;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s02_size',82)}px;line-height:1.16;color:#f4f2ec;letter-spacing:.04em;text-shadow:0 8px 24px rgba(0,0,0,.90)}}
#curve-wrap{{position:absolute;left:124px;top:480px;width:496px;height:340px}}
#curve-svg{{position:absolute;left:0;top:0;width:496px;height:340px;overflow:visible}}
#pen-hand{{position:absolute;left:0;top:0;width:296px;height:320px;margin-left:-5px;margin-top:-19px;transform-origin:5px 19px;-webkit-mask-image:linear-gradient(150deg,#000 70%,transparent 96%);mask-image:linear-gradient(150deg,#000 70%,transparent 96%);filter:drop-shadow(0 16px 24px rgba(0,0,0,.58));z-index:10}}
#sub{{position:absolute;left:48px;right:48px;bottom:102px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:34px;line-height:1.24;color:#e03c31;text-shadow:0 4px 16px rgba(0,0,0,.96)}}
</style></head><body>
<div id="root" data-composition-id="s02" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div>
<div id="title" data-motion-blur="off">{cfg['s02_title']}</div>
<div id="curve-wrap"><svg id="curve-svg" viewBox="0 0 496 340"><path id="curve-path" d="{cfg['s02_path']}" fill="none" stroke="#e03c31" stroke-width="8" stroke-linecap="round"/></svg>
<img id="pen-hand" src="../assets/hand_pen.png" alt="Mão com caneta"></div>
<div id="sub" data-motion-blur="off">{cfg['s02_sub']}</div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
const pEl=document.getElementById("curve-path"),hEl=document.getElementById("pen-hand"),pLen=pEl.getTotalLength();
pEl.style.strokeDasharray=String(pLen);pEl.style.strokeDashoffset=String(pLen);
const sPt=pEl.getPointAtLength(0),ePt=pEl.getPointAtLength(pLen);
gsap.set(hEl,{{opacity:0}});gsap.set("#sub",{{opacity:0}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{scale:1.50,filter:"blur(14px)"}},{{scale:1.0,filter:"blur(0px)",duration:0.18,ease:"power4.out"}},0);
tl.fromTo("#title",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.22,ease:"power4.out"}},0.04);
tl.set(hEl,{{opacity:1}},0.08);
tl.fromTo(hEl,{{x:380,y:340,rotation:16,opacity:1}},{{x:sPt.x,y:sPt.y,rotation:-4,opacity:1,duration:0.14,ease:"power4.out"}},0.08);
const px={{p:0}};
tl.to(px,{{p:1,duration:{round(durs[1]-0.95,2)},ease:"none",onUpdate:()=>{{const p=px.p;pEl.style.strokeDashoffset=String(pLen*(1-p));const pt=pEl.getPointAtLength(p*pLen);gsap.set(hEl,{{x:pt.x,y:pt.y,rotation:-4+Math.sin(p*Math.PI*2)*4}});}}}},0.22);
tl.fromTo(hEl,{{x:ePt.x,y:ePt.y,rotation:-4,opacity:1}},{{x:640,y:420,rotation:18,opacity:0,duration:0.22,ease:"power3.in",immediateRender:false}},{round(durs[1]-0.68,2)});
tl.to("#sub",{{opacity:1,duration:0.24,ease:"power2.out"}},{round(durs[1]-0.85,2)});
tl.to("#cam",{{x:-780,filter:"blur(14px)",duration:0.22,ease:"power3.in"}},{exit2});
window.__timelines=window.__timelines||{{}};window.__timelines["s02"]=tl;
</script></body></html>""", encoding="utf-8")

    # s03: 4 Stop-Motion Broadsheets
    d3 = durs[2]
    step3 = round(d3 / 4.28, 2)
    (ep / "compositions" / "s03.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Playfair+Display:ital,wght@1,600&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#ded7c7}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
.swap-bg{{position:absolute;inset:0;background-position:center;background-size:100% 100%;background-repeat:no-repeat}}
#bg1{{background-image:url('../assets/tex_news_swap_1.jpg')}}#bg2{{background-image:url('../assets/tex_news_swap_2.jpg');opacity:0}}#bg3{{background-image:url('../assets/tex_news_swap_3.jpg');opacity:0}}#bg4{{background-image:url('../assets/tex_news_swap_4.jpg');opacity:0}}
#placard{{position:absolute;left:64px;right:64px;top:536px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#ece7db;padding:34px 26px;border:4px solid #1a1a1a;outline:2px solid rgba(26,26,26,.5);outline-offset:-10px;transform:rotate(-1deg);box-shadow:0 8px 18px rgba(0,0,0,.25)}}
#placard h1{{font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s03_size',82)}px;line-height:1.06;color:#8c241b;text-align:center}}
#placard-sub{{margin-top:10px;font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:32px;color:#1a1a1a;text-align:center}}
</style></head><body>
<div id="root" data-composition-id="s03" data-width="720" data-height="1280"><div id="cam">
<div id="bg1" class="swap-bg"></div><div id="bg2" class="swap-bg"></div><div id="bg3" class="swap-bg"></div><div id="bg4" class="swap-bg"></div>
<div id="placard" data-motion-blur="off"><h1>{cfg['s03_title']}</h1><div id="placard-sub">{cfg['s03_sub']}</div></div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{x:780,filter:"blur(14px)"}},{{x:0,filter:"blur(0px)",duration:0.22,ease:"power4.out"}},0);
tl.set("#bg2",{{opacity:1}},{step3});
tl.set("#bg3",{{opacity:1}},{round(step3*2,2)});
tl.set("#bg4",{{opacity:1}},{round(step3*3,2)});
tl.to("#cam",{{scale:1.04,duration:{round(d3-0.46,2)},ease:"none"}},0.24);
tl.to("#cam",{{rotation:-28,scale:1.60,filter:"blur(12px)",duration:0.22,ease:"power3.in"}},{round(d3-0.22,2)});
window.__timelines=window.__timelines||{{}};window.__timelines["s03"]=tl;
</script></body></html>""", encoding="utf-8")

    # s04: Circular 1:1 Hollow Portal (r=236, effScale 0.56->1.00 before end)
    d4 = durs[3]
    zoom_dur4 = round(d4 - 0.66, 2)
    (ep / "compositions" / "s04.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#0e1014}}
#cam{{position:absolute;inset:0;transform-origin:360px 690px}}
#bg{{position:absolute;inset:0;background:url('../assets/portal_bg.jpg') center/100% 100% no-repeat}}
#title{{position:absolute;left:48px;right:48px;top:92px;text-align:center;z-index:5;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s04_size',82)}px;line-height:1.16;color:#f4f2ec;letter-spacing:.04em;text-shadow:0 8px 24px rgba(0,0,0,.92)}}
#door-portal{{position:absolute;left:124px;top:454px;width:472px;height:472px;border-radius:50%;overflow:hidden;opacity:0;z-index:6;background:#dcd4c4;box-shadow:inset 0 0 14px rgba(0,0,0,.36)}}
#portal-world{{position:absolute;left:-124px;top:-454px;width:720px;height:1280px;transform-origin:360px 690px;background:url('../assets/ledger_bg.jpg') center/100% 100% no-repeat}}
#portal-title{{position:absolute;left:48px;right:48px;top:44px;text-align:center;opacity:0;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s05_size',74)}px;line-height:1.08;color:#16181c;letter-spacing:.04em}}
</style></head><body>
<div id="root" data-composition-id="s04" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div>
<div id="title" data-motion-blur="off">{cfg['s04_title']}</div>
<div id="door-portal"><div id="portal-world"><div id="portal-title">{cfg['s05_title']}</div></div></div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
gsap.set("#door-portal",{{opacity:0,scale:0.25}});
gsap.set("#portal-world",{{scale:0.56/1.02}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{rotation:30,scale:1.48,filter:"blur(12px)"}},{{rotation:0,scale:1.02,filter:"blur(0px)",duration:0.20,ease:"power4.out"}},0);
tl.set("#door-portal",{{opacity:1}},0.12);
tl.fromTo("#door-portal",{{scale:0.25,opacity:1}},{{scale:1.0,opacity:1,duration:0.14,ease:"power2.out",immediateRender:false}},0.12);
tl.to("#title",{{opacity:0,y:-36,duration:0.24,ease:"power2.in"}},0.85);
const px={{p:0}};
tl.to(px,{{p:1,duration:{zoom_dur4},ease:"power2.in",onUpdate:()=>{{
  const p=px.p,cs=1.02+(3.45-1.02)*p,es=0.56+(1.00-0.56)*p;
  gsap.set("#cam",{{scale:cs}});gsap.set("#portal-world",{{scale:es/cs}});
  gsap.set("#portal-title",{{opacity:p>0.12?Math.min(1,(p-0.12)/0.22):0}});
}}}},0.46);
window.__timelines=window.__timelines||{{}};window.__timelines["s04"]=tl;
</script></body></html>""", encoding="utf-8")

    # s05: 1:1 Ledger + Safe 230px Walnut Stamp Slam (top 446px clears top headline)
    (ep / "compositions" / "s05.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Playfair+Display:ital,wght@1,600&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#dcd4c4}}
#cam{{position:absolute;inset:0;transform-origin:360px 690px}}
#bg{{position:absolute;inset:0;background:url('../assets/ledger_bg.jpg') center/100% 100% no-repeat}}
#title{{position:absolute;left:48px;right:48px;top:44px;text-align:center;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s05_size',74)}px;line-height:1.08;color:#16181c;letter-spacing:.04em}}
#seal{{position:absolute;left:156px;right:156px;top:610px;padding:18px 22px;border:6px solid #b82218;text-align:center;transform:rotate(-5deg);font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s05_seal_size',62)}px;line-height:1.0;letter-spacing:.10em;color:#b82218;background:transparent;mix-blend-mode:multiply;box-shadow:0 4px 12px rgba(184,34,24,.18)}}
#stamp{{position:absolute;left:245px;top:446px;width:230px;height:auto;z-index:10;filter:drop-shadow(0 28px 40px rgba(0,0,0,.65))}}
#sub{{position:absolute;left:64px;right:64px;bottom:132px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:35px;color:#8c241b}}
</style></head><body>
<div id="root" data-composition-id="s05" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div>
<div id="title" data-motion-blur="off">{cfg['s05_title']}</div>
<div id="seal" data-motion-blur="off">{cfg['s05_seal']}</div>
<img id="stamp" src="../assets/walnut_stamp.png" alt="Carimbo editorial">
<div id="sub" data-motion-blur="off">{cfg['s05_sub']}</div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
gsap.set("#seal",{{opacity:0,scale:1.15}});
gsap.set("#stamp",{{opacity:0,y:-40,scale:1.20}});
gsap.set("#sub",{{opacity:0}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{scale:1.00}},{{scale:1.02,duration:0.45,ease:"power1.out"}},0);
tl.set("#stamp",{{opacity:1}},0.35);
tl.to("#stamp",{{y:0,scale:1.0,duration:0.16,ease:"power4.in"}},0.35);
tl.set("#seal",{{opacity:1,scale:1.0}},0.51);
tl.set("#cam",{{x:8,y:-6}},0.51);tl.set("#cam",{{x:-6,y:5}},0.545);tl.set("#cam",{{x:0,y:0}},0.58);
tl.to("#stamp",{{y:-50,opacity:0,duration:0.25,ease:"power2.in"}},0.65);
tl.to("#sub",{{opacity:1,duration:0.24,ease:"power2.out"}},0.85);
window.__timelines=window.__timelines||{{}};window.__timelines["s05"]=tl;
</script></body></html>""", encoding="utf-8")

    # s06: Pixel-Exact Torn-Paper Rip (delayed incoming title/sub)
    d6 = durs[5]
    (ep / "compositions" / "s06.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Playfair+Display:ital,wght@1,600&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#0c0d10}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
#bg{{position:absolute;inset:-40px;background:url('../assets/{cfg['s06_bg']}') center/cover no-repeat;filter:brightness(.44) contrast(1.22)}}
.vignette{{position:absolute;inset:0;background:radial-gradient(circle at 50% 52%,rgba(0,0,0,.1) 20%,rgba(0,0,0,.88) 100%)}}
#title{{position:absolute;left:48px;right:48px;top:96px;text-align:center;z-index:6;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s06_size',86)}px;line-height:1.16;color:#f4f2ec;letter-spacing:.04em;text-shadow:0 10px 28px rgba(0,0,0,.96)}}
#sub{{position:absolute;left:64px;right:64px;bottom:132px;text-align:center;z-index:6;font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:35px;line-height:1.24;color:#e03c31;text-shadow:0 4px 16px rgba(0,0,0,.96)}}
.tear-half{{position:absolute;inset:0;z-index:12;background:url('../assets/s05_final_snap.jpg') center/100% 100% no-repeat;transform-origin:360px 640px}}
#tear-left{{clip-path:polygon(0 0,52% 0,47% 14%,53% 28%,48% 43%,54% 58%,47% 72%,52% 86%,48% 100%,0 100%)}}
#tear-right{{clip-path:polygon(52% 0,100% 0,100% 100%,48% 100%,52% 86%,47% 72%,54% 58%,48% 43%,53% 28%,47% 14%)}}
.deckle-edge{{position:absolute;top:0;bottom:0;width:14px;background:#ede6d6;opacity:0}}#edge-l,#edge-r{{left:49%}}
</style></head><body>
<div id="root" data-composition-id="s06" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div><div class="vignette"></div>
<div id="title" data-motion-blur="off">{cfg['s06_title']}</div>
<div id="sub" data-motion-blur="off">{cfg['s06_sub']}</div>
</div>
<div id="tear-left" class="tear-half" data-motion-blur="off"><div id="edge-l" class="deckle-edge"></div></div>
<div id="tear-right" class="tear-half" data-motion-blur="off"><div id="edge-r" class="deckle-edge"></div></div>
</div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
gsap.set("#title, #sub",{{opacity:0,y:26}});
const tl=gsap.timeline({{paused:true}});
tl.set("#edge-l",{{opacity:1}},0.02);tl.set("#edge-r",{{opacity:1}},0.02);
tl.to("#tear-left",{{x:-580,rotation:-13,duration:0.44,ease:"power2.inOut"}},0.02);
tl.to("#tear-right",{{x:580,rotation:13,duration:0.44,ease:"power2.inOut"}},0.02);
tl.set("#tear-left",{{opacity:0}},0.48);tl.set("#tear-right",{{opacity:0}},0.48);
tl.to("#title",{{opacity:1,y:0,duration:0.24,ease:"power4.out"}},0.42);
tl.to("#sub",{{opacity:1,y:0,duration:0.24,ease:"power4.out"}},0.48);
tl.to("#cam",{{scale:1.06,duration:{round(d6-0.56,2)},ease:"none"}},0.34);
tl.to("#cam",{{x:780,filter:"blur(14px)",duration:0.22,ease:"power3.in"}},{round(d6-0.22,2)});
window.__timelines=window.__timelines||{{}};window.__timelines["s06"]=tl;
</script></body></html>""", encoding="utf-8")

    # s07: Corkboard 3D Perspective Toss + Pin on top border
    d7 = durs[6]
    (ep / "compositions" / "s07.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Playfair+Display:ital,wght@1,600&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#1c1510}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px;perspective:1050px}}
#bg{{position:absolute;inset:-160px;background:url('../assets/cork_evidence_bg.jpg') center/cover no-repeat}}
.vignette{{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,transparent 36%,rgba(0,0,0,.56) 100%)}}
#title{{position:absolute;left:36px;right:36px;top:104px;text-align:center;white-space:nowrap;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s07_size',68)}px;line-height:1.06;color:#f4f2ec;letter-spacing:.04em;text-shadow:0 8px 24px rgba(0,0,0,.92)}}
#sub{{position:absolute;left:64px;right:64px;top:198px;text-align:center;font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:35px;color:#4cc9f0;text-shadow:0 3px 12px rgba(0,0,0,.98)}}
#pol{{position:absolute;left:140px;top:348px;width:440px;height:auto;filter:drop-shadow(0 24px 36px rgba(0,0,0,.80))}}
#pin{{position:absolute;left:349px;top:356px;width:24px;height:24px;border-radius:50%;z-index:6;background:radial-gradient(circle at 35% 35%,#ff6b60,#9c1a12);box-shadow:0 5px 12px rgba(0,0,0,.75)}}
</style></head><body>
<div id="root" data-composition-id="s07" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div><div class="vignette"></div>
<div id="title" data-motion-blur="off">{cfg['s07_title']}</div>
<div id="sub" data-motion-blur="off">{cfg['s07_sub']}</div>
<img id="pol" src="../assets/{cfg['polaroids'][0]}" alt="Evidência">
<div id="pin"></div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
gsap.set("#pol",{{opacity:0}});gsap.set("#pin",{{opacity:0,scale:1.6}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{x:-780,filter:"blur(14px)"}},{{x:0,filter:"blur(0px)",duration:0.22,ease:"power4.out"}},0);
tl.fromTo("#title",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.22,ease:"power4.out"}},0.06);
tl.fromTo("#sub",{{y:24,opacity:0}},{{y:0,opacity:1,duration:0.22,ease:"power4.out"}},0.14);
tl.set("#pol",{{opacity:1}},0.18);
tl.fromTo("#pol",{{x:380,y:-40,rotationY:-56,rotationX:20,rotationZ:18,scale:1.24,opacity:1}},{{x:0,y:0,rotationY:0,rotationX:0,rotationZ:-3,scale:1.0,opacity:1,duration:0.30,ease:"power4.out"}},0.18);
tl.set("#pin",{{opacity:1}},0.48);tl.to("#pin",{{scale:1.0,duration:0.14,ease:"back.out(2)"}},0.48);
tl.to("#cam",{{scale:1.05,duration:{round(d7-0.50,2)},ease:"none"}},0.28);
tl.to("#cam",{{scale:2.30,filter:"blur(14px)",duration:0.22,ease:"power3.in"}},{round(d7-0.22,2)});
window.__timelines=window.__timelines||{{}};window.__timelines["s07"]=tl;
</script></body></html>""", encoding="utf-8")

    # s08: Inline SVG feTurbulence Dry-Brush Wipe + Bottom Plaque Instant Print-In + 3f #cam Shake
    d8 = durs[7]
    (ep / "compositions" / "s08.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Playfair+Display:ital,wght@1,600&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#0c0b0a}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
#under-bg{{position:absolute;inset:-40px;background:url('../assets/{cfg['s08_bg']}') center/cover no-repeat;filter:brightness(.40) contrast(1.25)}}
#reveal-svg{{position:absolute;inset:0;width:720px;height:1280px;z-index:2}}
.top-wash{{position:absolute;left:0;right:0;top:0;height:340px;z-index:4;background:linear-gradient(to bottom,rgba(11,11,12,.96) 0%,rgba(11,11,12,.65) 68%,rgba(11,11,12,0) 100%)}}
.bot-wash{{position:absolute;left:0;right:0;bottom:0;height:380px;z-index:4;background:linear-gradient(to top,rgba(8,10,14,.98) 0%,rgba(8,10,14,.80) 58%,rgba(8,10,14,0) 100%)}}
#title{{position:absolute;left:48px;right:48px;top:92px;text-align:center;z-index:6;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s08_size',82)}px;line-height:1.16;color:#f4f2ec;letter-spacing:.04em;text-shadow:0 10px 28px rgba(0,0,0,.96)}}
#plate{{position:absolute;left:72px;right:72px;top:904px;z-index:7;background:#ece7db;border:4px solid #1a1a1a;outline:2px solid rgba(26,26,26,.5);outline-offset:-9px;padding:24px 20px;text-align:center;box-shadow:0 16px 32px rgba(0,0,0,.72)}}
#plate-main{{font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s08_plate_size',60)}px;line-height:1.14;color:#8c241b}}
#plate-sub{{margin-top:6px;font-family:'Playfair Display',serif;font-style:italic;font-weight:600;font-size:28px;color:#16181c}}
</style></head><body>
<div id="root" data-composition-id="s08" data-width="720" data-height="1280"><div id="cam">
<div id="under-bg"></div>
<svg id="reveal-svg" viewBox="0 0 720 1280" width="720" height="1280"><defs>
<linearGradient id="brush-feather" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#fff"/><stop offset="86%" stop-color="#fff"/><stop offset="100%" stop-color="#000"/></linearGradient>
<filter id="brush-rough" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.018 0.09" numOctaves="4" seed="{cfg['seed']}" result="noise"/><feDisplacementMap in="SourceGraphic" in2="noise" scale="68" xChannelSelector="R" yChannelSelector="G"/></filter>
<mask id="brush-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="720" height="1280"><rect width="720" height="1280" fill="#000"/><g filter="url(#brush-rough)"><rect id="mask-rect" x="-920" y="-80" width="900" height="1440" fill="url(#brush-feather)"/></g></mask>
</defs><image href="../assets/{cfg['s08_bg']}" x="-40" y="-40" width="800" height="1360" preserveAspectRatio="xMidYMid slice" mask="url(#brush-mask)" style="filter:{cfg.get('s08_filter','invert(0.92) contrast(1.30) brightness(0.84)')};"/></svg>
<div class="top-wash"></div><div class="bot-wash"></div>
<div id="title" data-motion-blur="off">{cfg['s08_title']}</div>
<div id="plate" data-motion-blur="off"><div id="plate-main">{cfg['s08_plate']}</div><div id="plate-sub">{cfg['s08_plate_sub']}</div></div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
gsap.set("#plate",{{opacity:0,scale:1.25}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{scale:1.55,filter:"blur(14px)"}},{{scale:1.0,filter:"blur(0px)",duration:0.22,ease:"power4.out"}},0);
tl.fromTo("#mask-rect",{{attr:{{x:-920}}}},{{attr:{{x:0}},duration:0.72,ease:"power3.out"}},0.14);
tl.fromTo("#title",{{y:36,opacity:0}},{{y:0,opacity:1,duration:0.22,ease:"power4.out"}},0.06);
tl.set("#plate",{{opacity:1}},0.62);tl.to("#plate",{{scale:1.0,duration:0.14,ease:"power4.out"}},0.62);
tl.set("#cam",{{x:8,y:-6}},0.66);tl.set("#cam",{{x:-7,y:5}},0.695);tl.set("#cam",{{x:0,y:0}},0.73);
tl.to("#cam",{{scale:1.05,duration:{round(d8-0.96,2)},ease:"none"}},0.74);
tl.to("#cam",{{scale:1.55,filter:"blur(12px)",duration:0.22,ease:"power3.in"}},{round(d8-0.22,2)});
window.__timelines=window.__timelines||{{}};window.__timelines["s08"]=tl;
</script></body></html>""", encoding="utf-8")

    # s09: Single-line headline cleanly above separated 3 Polaroids + Red Yarn
    d9 = durs[8]
    p1, p2, p3 = cfg["polaroids"]
    (ep / "compositions" / "s09.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&display=swap" rel="stylesheet">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#1c1510}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
#bg{{position:absolute;inset:-160px;background:url('../assets/cork_evidence_bg.jpg') center/cover no-repeat}}
.vignette{{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,transparent 32%,rgba(0,0,0,.60) 100%)}}
#title{{position:absolute;left:32px;right:32px;top:90px;text-align:center;white-space:nowrap;z-index:12;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s09_size',60)}px;line-height:1.06;color:#f4f2ec;letter-spacing:.04em;text-shadow:0 8px 24px rgba(0,0,0,.94)}}
.pol{{position:absolute;width:264px;height:auto;filter:drop-shadow(0 18px 28px rgba(0,0,0,.78));z-index:4}}
#p1{{left:52px;top:224px}}#p2{{left:396px;top:426px}}#p3{{left:96px;top:806px}}
.pin{{position:absolute;width:20px;height:20px;border-radius:50%;z-index:9;background:radial-gradient(circle at 35% 35%,#ff6b60,#9c1a12);box-shadow:0 4px 10px rgba(0,0,0,.72)}}
#pin1{{left:174px;top:238px}}#pin2{{left:518px;top:440px}}#pin3{{left:218px;top:820px}}
#yarn-svg{{position:absolute;inset:0;width:720px;height:1280px;z-index:8;pointer-events:none}}
</style></head><body>
<div id="root" data-composition-id="s09" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div><div class="vignette"></div>
<div id="title" data-motion-blur="off">{cfg['s09_title']}</div>
<img id="p1" class="pol" src="../assets/{p1}" alt="Doc 1"><img id="p2" class="pol" src="../assets/{p2}" alt="Doc 2"><img id="p3" class="pol" src="../assets/{p3}" alt="Doc 3">
<div id="pin1" class="pin"></div><div id="pin2" class="pin"></div><div id="pin3" class="pin"></div>
<svg id="yarn-svg" viewBox="0 0 720 1280"><path id="y12" d="M 184,248 L 528,450" stroke="#c8241b" stroke-width="5" stroke-linecap="round" fill="none"/><path id="y23" d="M 528,450 L 228,830" stroke="#c8241b" stroke-width="5" stroke-linecap="round" fill="none"/></svg>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
const y12=document.getElementById("y12"),y23=document.getElementById("y23"),l12=y12.getTotalLength(),l23=y23.getTotalLength();
y12.style.strokeDasharray=String(l12);y12.style.strokeDashoffset=String(l12);y23.style.strokeDasharray=String(l23);y23.style.strokeDashoffset=String(l23);
gsap.set(".pol, .pin",{{opacity:0}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{scale:1.45,filter:"blur(12px)"}},{{scale:1.0,filter:"blur(0px)",duration:0.20,ease:"power4.out"}},0);
tl.set("#p1, #pin1",{{opacity:1}},0);tl.fromTo("#p1",{{rotation:-12,scale:1.35}},{{rotation:-4,scale:1.0,duration:0.20,ease:"power4.out"}},0);
tl.set("#p2, #pin2",{{opacity:1}},0.26);tl.fromTo("#p2",{{rotation:10,scale:1.15}},{{rotation:4,scale:1.0,duration:0.20,ease:"power4.out"}},0.26);
tl.to(y12,{{strokeDashoffset:0,duration:0.16,ease:"power2.out"}},0.36);
tl.set("#p3, #pin3",{{opacity:1}},0.54);tl.fromTo("#p3",{{rotation:-10,scale:1.15}},{{rotation:-3,scale:1.0,duration:0.20,ease:"power4.out"}},0.54);
tl.to(y23,{{strokeDashoffset:0,duration:0.16,ease:"power2.out"}},0.64);
tl.to("#cam",{{scale:1.04,duration:{round(d9-1.05,2)},ease:"none"}},0.85);
tl.to("#cam",{{scale:1.55,filter:"blur(12px)",duration:0.20,ease:"power3.in"}},{round(d9-0.20,2)});
window.__timelines=window.__timelines||{{}};window.__timelines["s09"]=tl;
</script></body></html>""", encoding="utf-8")

    # s10: 5 physically rotated closing mechanics
    (ep / "compositions" / "s10.html").write_text(render_s10(cfg, durs[9]), encoding="utf-8")
    print(f"[s3_builder] Wrote {cfg['slug']} ({total_dur:.2f}s, s10={cfg['s10_mode']})")


def acc_t(starts, idx, off):
    return starts[idx] + off


def render_s10(cfg, d10):
    m = cfg["s10_mode"]
    kicker = cfg["s10_kicker"]
    footer = cfg.get("s10_cta") or cfg["s10_footer"]
    hold_dur = round(d10 - 0.90, 2)
    head_common = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=IBM+Plex+Mono:wght@600&display=swap" rel="stylesheet">"""

    if m == "heavy_drop":
        return f"""{head_common}
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#0c0b0a}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
#bg{{position:absolute;inset:0;background:url('../assets/bg_grid.jpg') center/100% 100% no-repeat;opacity:.85}}
.vignette{{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,rgba(12,11,10,.1) 24%,rgba(0,0,0,.90) 100%)}}
#kicker{{position:absolute;left:64px;right:64px;top:212px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:23px;letter-spacing:.14em;color:#b8b0a0}}
#title{{position:absolute;left:44px;right:44px;top:280px;text-align:center;white-space:nowrap;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s10_main_size',62)}px;line-height:1.16;color:#f4f2ec;letter-spacing:.04em;text-shadow:0 10px 28px rgba(0,0,0,.96)}}
#plaque{{position:absolute;left:64px;right:64px;top:512px;background:#9e1b14;border:4px solid #f4f2ec;outline:2px solid #16181c;outline-offset:-11px;padding:42px 26px;text-align:center;box-shadow:0 28px 60px rgba(0,0,0,.90)}}
#plaque-main{{font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s10_sub_size',52)}px;line-height:1.18;color:#f4f2ec;letter-spacing:.03em}}
#plaque-sub{{margin-top:14px;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:21px;letter-spacing:.12em;color:#f6d8a8}}
#footer{{position:absolute;left:64px;right:64px;bottom:132px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:20px;letter-spacing:.18em;color:#a69e8e}}
</style></head><body>
<div id="root" data-composition-id="s10" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div><div class="vignette"></div>
<div id="kicker" data-motion-blur="off">{kicker}</div>
<div id="title" data-motion-blur="off">{cfg['s10_main']}</div>
<div id="plaque" data-motion-blur="off"><div id="plaque-main">{cfg['s10_sub']}</div><div id="plaque-sub">{cfg['s10_badge']}</div></div>
<div id="footer" data-motion-blur="off">{footer}</div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
gsap.set("#plaque",{{opacity:0,scale:1.32}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{scale:1.45,filter:"blur(12px)"}},{{scale:1.0,filter:"blur(0px)",duration:0.22,ease:"power4.out"}},0);
tl.fromTo("#kicker",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.20,ease:"power3.out"}},0.02);
tl.fromTo("#title",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.22,ease:"power4.out"}},0.06);
tl.set("#plaque",{{opacity:1}},0.34);tl.to("#plaque",{{scale:1.0,duration:0.14,ease:"power4.in"}},0.34);
tl.set("#cam",{{x:10,y:-8}},0.48);tl.set("#cam",{{x:-8,y:6}},0.515);tl.set("#cam",{{x:0,y:0}},0.55);
tl.to("#cam",{{scale:1.02,duration:{hold_dur},ease:"none"}},0.90);
window.__timelines=window.__timelines||{{}};window.__timelines["s10"]=tl;
</script></body></html>"""

    if m == "double_underline":
        return f"""{head_common}
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#0a0d12}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
#bg{{position:absolute;inset:0;background:url('../assets/bg_grid.jpg') center/100% 100% no-repeat;opacity:.84}}
.vignette{{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,rgba(10,13,18,.1) 24%,rgba(0,0,0,.90) 100%)}}
#kicker{{position:absolute;left:64px;right:64px;top:206px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:23px;letter-spacing:.14em;color:#b8b0a0}}
#card{{position:absolute;left:52px;right:52px;top:286px;background:#0d1016;border:3px solid #f4f2ec;outline:2px solid #e03c31;outline-offset:-11px;padding:38px 28px 46px;text-align:center;box-shadow:0 28px 60px rgba(0,0,0,.90)}}
#main-line{{font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s10_main_size',64)}px;line-height:1.18;color:#f4f2ec;letter-spacing:.04em}}
#sub-line{{margin-top:16px;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s10_sub_size',35)}px;line-height:1.18;color:#e03c31;letter-spacing:.04em}}
#ul-wrap{{position:absolute;left:96px;top:560px;width:528px;height:90px;z-index:10}}
#ul-svg{{position:absolute;inset:0;width:528px;height:90px;overflow:visible}}
#pen-hand{{position:absolute;left:0;top:0;width:250px;height:270px;margin-left:-5px;margin-top:-16px;transform-origin:5px 16px;filter:drop-shadow(0 16px 24px rgba(0,0,0,.65));z-index:12}}
#footer{{position:absolute;left:64px;right:64px;bottom:132px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:20px;letter-spacing:.18em;color:#a69e8e}}
</style></head><body>
<div id="root" data-composition-id="s10" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div><div class="vignette"></div>
<div id="kicker" data-motion-blur="off">{kicker}</div>
<div id="card" data-motion-blur="off"><div id="main-line">{cfg['s10_main']}</div><div id="sub-line">{cfg['s10_sub']}</div></div>
<div id="ul-wrap"><svg id="ul-svg" viewBox="0 0 528 90">
  <path id="p1" d="M 24,24 Q 264,18 504,24" fill="none" stroke="#e03c31" stroke-width="8" stroke-linecap="round"/>
  <path id="p2" d="M 38,52 Q 264,46 490,52" fill="none" stroke="#e03c31" stroke-width="6" stroke-linecap="round"/>
</svg><img id="pen-hand" src="../assets/hand_pen.png" alt="Caneta"></div>
<div id="footer" data-motion-blur="off">{footer}</div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
const p1=document.getElementById("p1"),p2=document.getElementById("p2"),h=document.getElementById("pen-hand");
const l1=p1.getTotalLength(),l2=p2.getTotalLength();
p1.style.strokeDasharray=String(l1);p1.style.strokeDashoffset=String(l1);
p2.style.strokeDasharray=String(l2);p2.style.strokeDashoffset=String(l2);
const s1=p1.getPointAtLength(0),e1=p1.getPointAtLength(l1),s2=p2.getPointAtLength(0),e2=p2.getPointAtLength(l2);
gsap.set(h,{{opacity:0}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{scale:1.45,filter:"blur(12px)"}},{{scale:1.0,filter:"blur(0px)",duration:0.20,ease:"power4.out"}},0);
tl.fromTo("#kicker, #card",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.22,ease:"power4.out"}},0.04);
tl.set(h,{{opacity:1}},0.16);
tl.fromTo(h,{{x:340,y:260,rotation:16,opacity:1}},{{x:s1.x,y:s1.y,rotation:-4,opacity:1,duration:0.12,ease:"power4.out"}},0.16);
const px1={{p:0}};
tl.to(p1,{{strokeDashoffset:0,duration:0.32,ease:"none"}},0.28);
tl.to(px1,{{p:1,duration:0.32,ease:"none",onUpdate:()=>{{const pt=p1.getPointAtLength(px1.p*l1);gsap.set(h,{{x:pt.x,y:pt.y,rotation:-4}});}}}},0.28);
tl.fromTo(h,{{x:e1.x,y:e1.y,rotation:-4}},{{x:s2.x,y:s2.y,rotation:-4,duration:0.10,ease:"power2.inOut",immediateRender:false}},0.60);
const px2={{p:0}};
tl.to(p2,{{strokeDashoffset:0,duration:0.30,ease:"none"}},0.70);
tl.to(px2,{{p:1,duration:0.30,ease:"none",onUpdate:()=>{{const pt=p2.getPointAtLength(px2.p*l2);gsap.set(h,{{x:pt.x,y:pt.y,rotation:-4}});}}}},0.70);
tl.fromTo(h,{{x:e2.x,y:e2.y,rotation:-4,opacity:1}},{{x:660,y:320,rotation:18,opacity:0,duration:0.20,ease:"power3.in",immediateRender:false}},1.02);
tl.to("#cam",{{scale:1.02,duration:{hold_dur},ease:"none"}},0.90);
window.__timelines=window.__timelines||{{}};window.__timelines["s10"]=tl;
</script></body></html>"""

    if m == "dark_iris":
        return f"""{head_common}
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#0a0a0c}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
#bg-photo{{position:absolute;inset:-40px;background:url('../assets/{cfg['s08_bg']}') center/cover no-repeat;opacity:.34;filter:grayscale(100%) contrast(1.25)}}
#iris{{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,rgba(10,10,12,.15) 18%,rgba(0,0,0,.97) 68%)}}
#kicker{{position:absolute;left:64px;right:64px;top:248px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:23px;letter-spacing:.14em;color:#b8b0a0}}
#card{{position:absolute;left:56px;right:56px;top:370px;background:rgba(12,12,16,.92);border:3px solid #f4f2ec;outline:2px solid #e03c31;outline-offset:-12px;padding:52px 26px;text-align:center;box-shadow:0 28px 60px rgba(0,0,0,.92)}}
#main-line{{font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s10_main_size',72)}px;line-height:1.18;color:#f4f2ec;letter-spacing:.04em}}
#sub-line{{margin-top:20px;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s10_sub_size',42)}px;line-height:1.18;color:#e03c31;letter-spacing:.04em}}
#footer{{position:absolute;left:64px;right:64px;bottom:132px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:20px;letter-spacing:.18em;color:#a69e8e}}
</style></head><body>
<div id="root" data-composition-id="s10" data-width="720" data-height="1280"><div id="cam">
<div id="bg-photo"></div><div id="iris"></div>
<div id="kicker" data-motion-blur="off">{kicker}</div>
<div id="card" data-motion-blur="off"><div id="main-line">{cfg['s10_main']}</div><div id="sub-line">{cfg['s10_sub']}</div></div>
<div id="footer" data-motion-blur="off">{footer}</div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
gsap.set("#card",{{opacity:0,scale:1.16}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{scale:1.45,filter:"blur(12px)"}},{{scale:1.0,filter:"blur(0px)",duration:0.20,ease:"power4.out"}},0);
tl.fromTo("#kicker",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.20,ease:"power3.out"}},0.04);
tl.set("#card",{{opacity:1}},0.18);tl.to("#card",{{scale:1.0,duration:0.22,ease:"power4.out"}},0.18);
tl.to("#bg-photo",{{opacity:0.08,scale:0.92,duration:0.85,ease:"power2.inOut"}},0.30);
tl.to("#cam",{{scale:1.02,duration:{hold_dur},ease:"none"}},0.90);
window.__timelines=window.__timelines||{{}};window.__timelines["s10"]=tl;
</script></body></html>"""

    if m == "walnut_stamp":
        return f"""{head_common}
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#0a0d12}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
#bg{{position:absolute;inset:0;background:url('../assets/bg_grid.jpg') center/100% 100% no-repeat;opacity:.78}}
.vignette{{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,rgba(10,13,18,.1) 25%,rgba(0,0,0,.88) 100%)}}
#kicker{{position:absolute;left:64px;right:64px;top:218px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:23px;letter-spacing:.14em;color:#b8b0a0}}
#manifesto{{position:absolute;left:56px;right:56px;top:296px;background:#0d1016;border:3px solid #f4f2ec;outline:2px solid #e03c31;outline-offset:-12px;padding:44px 28px;text-align:center;box-shadow:0 28px 60px rgba(0,0,0,.90)}}
#main-line{{font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s10_main_size',74)}px;line-height:1.18;color:#f4f2ec;letter-spacing:.04em}}
#sub-line{{margin-top:18px;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s10_sub_size',40)}px;line-height:1.18;color:#e03c31;letter-spacing:.04em}}
#seal{{position:absolute;left:168px;right:168px;top:796px;padding:16px 20px;border:5px solid #e03c31;text-align:center;transform:rotate(-4deg);font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:26px;letter-spacing:.12em;color:#e03c31;background:rgba(14,16,20,.94)}}
#stamp{{position:absolute;left:245px;top:640px;width:230px;height:auto;z-index:12;filter:drop-shadow(0 28px 40px rgba(0,0,0,.92))}}
#footer{{position:absolute;left:64px;right:64px;bottom:132px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:20px;letter-spacing:.18em;color:#a69e8e}}
</style></head><body>
<div id="root" data-composition-id="s10" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div><div class="vignette"></div>
<div id="kicker" data-motion-blur="off">{kicker}</div>
<div id="manifesto" data-motion-blur="off"><div id="main-line">{cfg['s10_main']}</div><div id="sub-line">{cfg['s10_sub']}</div></div>
<div id="seal" data-motion-blur="off">{cfg.get('s10_badge', cfg.get('s10_seal', 'CONFIRMADO'))}</div>
<img id="stamp" src="../assets/walnut_stamp.png" alt="Carimbo editorial">
<div id="footer" data-motion-blur="off">{footer}</div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
gsap.set("#seal",{{opacity:0,scale:1.15}});gsap.set("#stamp",{{opacity:0,y:-40,scale:1.20}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{scale:1.45,filter:"blur(12px)"}},{{scale:1.0,filter:"blur(0px)",duration:0.20,ease:"power4.out"}},0);
tl.fromTo("#kicker",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.20,ease:"power3.out"}},0.02);
tl.fromTo("#manifesto",{{opacity:0,scale:0.94}},{{opacity:1,scale:1.0,duration:0.22,ease:"power4.out"}},0.08);
tl.set("#stamp",{{opacity:1}},0.32);tl.to("#stamp",{{y:0,scale:1.0,duration:0.16,ease:"power4.in"}},0.32);
tl.set("#seal",{{opacity:1,scale:1.0}},0.48);
tl.set("#cam",{{x:9,y:-7}},0.48);tl.set("#cam",{{x:-7,y:5}},0.515);tl.set("#cam",{{x:0,y:0}},0.55);
tl.to("#stamp",{{y:-50,opacity:0,duration:0.25,ease:"power2.in"}},0.62);
tl.to("#cam",{{scale:1.02,duration:{hold_dur},ease:"none"}},0.90);
window.__timelines=window.__timelines||{{}};window.__timelines["s10"]=tl;
</script></body></html>"""

    # gold_manifesto default
    return f"""{head_common}
<style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:720px;height:1280px;overflow:hidden;background:#0b0c10}}
#cam{{position:absolute;inset:0;transform-origin:360px 640px}}
#bg{{position:absolute;inset:0;background:url('../assets/bg_grid.jpg') center/100% 100% no-repeat;opacity:.80}}
.vignette{{position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,rgba(11,12,16,.1) 24%,rgba(0,0,0,.90) 100%)}}
#kicker{{position:absolute;left:64px;right:64px;top:248px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:23px;letter-spacing:.14em;color:#d4af37}}
#manifesto{{position:absolute;left:52px;right:52px;top:344px;background:#0d0f14;border:4px solid #d4af37;outline:2px solid #e03c31;outline-offset:-12px;padding:54px 26px;text-align:center;box-shadow:0 28px 64px rgba(0,0,0,.92)}}
#main-line{{font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s10_main_size',74)}px;line-height:1.18;color:#f4f2ec;letter-spacing:.04em}}
#sub-line{{margin-top:22px;font-family:'Oswald',sans-serif;font-weight:700;font-size:{cfg.get('s10_sub_size',44)}px;line-height:1.18;color:#e03c31;letter-spacing:.04em}}
#pulse-bar{{position:absolute;left:64px;right:64px;top:830px;display:flex;align-items:center;justify-content:center;gap:14px;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:22px;letter-spacing:.16em;color:#f4f2ec}}
#pulse-dot{{width:14px;height:14px;border-radius:50%;background:#e03c31;box-shadow:0 0 18px rgba(224,60,49,.95)}}
#footer{{position:absolute;left:64px;right:64px;bottom:132px;text-align:center;font-family:'IBM Plex Mono',monospace;font-weight:600;font-size:20px;letter-spacing:.18em;color:#a69e8e}}
</style></head><body>
<div id="root" data-composition-id="s10" data-width="720" data-height="1280"><div id="cam">
<div id="bg"></div><div class="vignette"></div>
<div id="kicker" data-motion-blur="off">{kicker}</div>
<div id="manifesto" data-motion-blur="off"><div id="main-line">{cfg['s10_main']}</div><div id="sub-line">{cfg['s10_sub']}</div></div>
<div id="pulse-bar" data-motion-blur="off"><span id="pulse-dot"></span><span>{cfg.get('s10_badge', cfg.get('s10_seal', ''))}</span></div>
<div id="footer" data-motion-blur="off">{footer}</div>
</div></div>
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><script>
gsap.set("#manifesto",{{opacity:0,scale:1.18}});gsap.set("#kicker, #pulse-bar, #footer",{{opacity:0}});
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#cam",{{scale:1.45,filter:"blur(12px)"}},{{scale:1.0,filter:"blur(0px)",duration:0.20,ease:"power4.out"}},0);
tl.to("#kicker",{{opacity:1,duration:0.20,ease:"power3.out"}},0.04);
tl.set("#manifesto",{{opacity:1}},0.18);tl.to("#manifesto",{{scale:1.0,duration:0.16,ease:"power4.out"}},0.18);
tl.set("#cam",{{x:8,y:-6}},0.22);tl.set("#cam",{{x:-6,y:5}},0.255);tl.set("#cam",{{x:0,y:0}},0.29);
tl.to("#pulse-bar, #footer",{{opacity:1,duration:0.24,ease:"power2.out"}},0.38);
tl.to("#pulse-dot",{{scale:1.35,opacity:0.55,duration:0.45,yoyo:true,repeat:2,ease:"sine.inOut"}},0.50);
tl.to("#cam",{{scale:1.02,duration:{hold_dur},ease:"none"}},0.90);
window.__timelines=window.__timelines||{{}};window.__timelines["s10"]=tl;
</script></body></html>"""
