# -*- coding: utf-8 -*-
"""Drawn visuals for the decks (Aya, 2026-12-15): inline SVG pictures, charts and diagrams with light animation.
picture() builds a slide from engine parts (no engine change): words on the left and the drawing on the right, or the drawing full width.
The animations start when the slide becomes active, and show at once for people who prefer reduced motion."""
import deck as _DK
from deck import e, hl, head, key, eyebrow
import data as D

CSS = """
/* ===== visuals.py: drawn pictures, charts and diagrams ===== */
.pk-ana .wk-ana-viz{width:min(56%,700px)}
.pk-wide{width:100%;max-width:1180px;margin:4px 0 2px}
.pk-wide svg,.pk-ana svg{width:100%;height:auto;display:block;overflow:visible}
.pk-t{font-family:var(--cd-font-sans);fill:#E8EEF8}
.pk-m{font-family:var(--cd-font-mono);fill:#C9D3E3;letter-spacing:.04em}
.pk-hot{fill:var(--cd-accent-soft)}
.pk-ok{fill:#7FE0A8}.pk-bad{fill:#FF8A8A}.pk-amb{fill:#FFC46B}
.pk-s{fill:none;stroke:var(--cd-accent);stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
.pk-sh{fill:none;stroke:var(--cd-accent-soft);stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.pk-sd{fill:none;stroke:rgba(255,255,255,.35);stroke-width:2;stroke-linecap:round}
.pk-sbad{fill:none;stroke:#FF8A8A;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
.pk-sok{fill:none;stroke:#7FE0A8;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
.pk-samb{fill:none;stroke:#FFC46B;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round}
.pk-fill{fill:color-mix(in srgb,var(--cd-accent) 16%,transparent)}
.pk-paper{fill:#F4F1E8}.pk-ink{fill:#1A1A1A}.pk-ink2{fill:#6B6B6B}.pk-rule{stroke:#1A1A1A;stroke-width:1.6}
.pk-hl{fill:#FFE08A}
.pk-in{opacity:0}
.cd-slide.active .pk-in{animation:pkIn .7s ease-out forwards;animation-delay:var(--d,0s)}
@keyframes pkIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
.pk-pop{opacity:0;transform-box:fill-box;transform-origin:center}
.cd-slide.active .pk-pop{animation:pkPop .55s cubic-bezier(.2,1.4,.4,1) forwards;animation-delay:var(--d,0s)}
@keyframes pkPop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:scale(1)}}
.pk-draw{stroke-dasharray:var(--len,1400);stroke-dashoffset:var(--len,1400)}
.cd-slide.active .pk-draw{animation:pkDraw var(--t,1.8s) ease-out forwards;animation-delay:var(--d,0s)}
@keyframes pkDraw{to{stroke-dashoffset:0}}
.pk-grow{transform-box:fill-box;transform-origin:bottom;transform:scaleY(0)}
.pk-grow.down{transform-origin:top}
.cd-slide.active .pk-grow{animation:pkGrow .8s ease-out forwards;animation-delay:var(--d,0s)}
@keyframes pkGrow{to{transform:scaleY(1)}}
.pk-sweep{transform-box:fill-box;transform-origin:left;transform:scaleX(0)}
.cd-slide.active .pk-sweep{animation:pkSweep .9s ease-out forwards;animation-delay:var(--d,0s)}
@keyframes pkSweep{to{transform:scaleX(1)}}
.pk-wave{animation:pkWave 3s linear infinite}
@keyframes pkWave{to{transform:translateX(-120px)}}
.pk-video{display:grid;grid-template-columns:1.55fr 1fr;gap:28px;align-items:center;width:100%;max-width:1180px}
.pk-frame{position:relative;width:100%;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#000;box-shadow:0 16px 40px rgba(0,0,0,.35)}
.pk-frame iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.pk-vside{display:flex;flex-direction:column;gap:12px;font-size:18px;line-height:1.5}
.pk-vside a{color:var(--cd-accent-soft)}
.pk-vside small{opacity:.7;font-size:13px}
@media print, (prefers-reduced-motion: reduce){.pk-in,.pk-pop{opacity:1!important;animation:none!important}.pk-draw{stroke-dashoffset:0!important;animation:none!important}.pk-grow,.pk-sweep{transform:none!important;animation:none!important}.pk-wave{animation:none!important}}
"""

def _d(s): return f'style="--d:{s}s"'

def picture(sid, topic, tag, title, text, take, svg, n=None, wide=False):
    """A slide with a drawn picture. wide=True: title, the drawing full width, then the key line."""
    _DK._t(topic)
    if wide:
        inner = head(e(tag), title) + (f'\n  <p class="cd-lede">{text}</p>' if text else "") + f'\n  <div class="pk-wide cd-up" style="--i:1">{svg}</div>\n  ' + key(take)
    else:
        inner = (f'  <div class="wk-ana pk-ana"><div class="wk-ana-text">{eyebrow(e(tag), rule=True)}<h2 class="cd-h1 wk-rule">{hl(title)}</h2>'
                 f'<p class="cd-lede">{text}</p>{key(take)}</div><div class="wk-ana-viz cd-up" style="--i:1">{svg}</div></div>')
    return _DK._slide(_DK.section("cd-slide--stage wk-scene-slide", inner, title, sid=sid), sid, "scene", title, topic, title,
                      [tag, title, text, take, _DK._text(svg)], [], _DK._merge({}, n))

def video(sid, topic, tag, title, src, text, link, link_label, take, n=None):
    """A short video in the slide (an embedded player), with a link to open it on its own site if the player is blocked."""
    _DK._t(topic)
    side = f'<p>{text}</p><p><a href="{link}" target="_blank" rel="noopener">{e(link_label)}</a></p><small>If the video does not play, open the link, or tell the story in your own words.</small>'
    inner = (head(e(tag), title) + f'\n  <div class="pk-video cd-up" style="--i:1"><div class="pk-frame"><iframe src="{src}" title="{e(title)}" loading="lazy" '
             f'allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>'
             f'<div class="pk-vside">{side}</div></div>\n  ' + key(take))
    return _DK._slide(_DK.section("cd-slide--stage", inner, title, sid=sid), sid, "video", title, topic, title,
                      [tag, title, text, link_label, take, "If the video does not play, open the link, or tell the story in your own words."], [], _DK._merge({}, n))

# ------------------------------------------------------------------ 1 · the newspaper (Day 1, Block 3)
NEWSPAPER = f'''<svg viewBox="0 0 640 420" role="img" aria-label="A newspaper front page: the headline gives the story, the columns give the detail">
<g class="pk-in" {_d(0)}>
  <rect x="20" y="14" width="420" height="392" rx="6" class="pk-paper"/>
  <text x="230" y="52" text-anchor="middle" class="pk-ink" style="font:700 28px Georgia,serif;letter-spacing:.04em">THE DAILY LEDGER</text>
  <line x1="40" y1="64" x2="420" y2="64" class="pk-rule"/>
  <text x="40" y="80" class="pk-ink2" style="font:11px Georgia,serif">TUESDAY · BUSINESS EDITION</text>
  <text x="420" y="80" text-anchor="end" class="pk-ink2" style="font:11px Georgia,serif">FICTIONAL</text>
  <line x1="40" y1="88" x2="420" y2="88" class="pk-rule"/>
</g>
<rect x="36" y="100" width="388" height="80" rx="4" class="pk-hl pk-sweep" {_d(0.9)}/>
<g class="pk-in" {_d(0.4)}>
  <text x="44" y="134" class="pk-ink" style="font:800 31px Georgia,serif">Salmiya deposits fall {D.SALMIYA_PCT}%</text>
  <text x="44" y="168" class="pk-ink" style="font:800 31px Georgia,serif">after branch refit</text>
  <text x="44" y="200" class="pk-ink2" style="font:italic 15px Georgia,serif">Every other branch grew. A win-back plan is ready.</text>
</g>
<g class="pk-in" {_d(1.4)}>
  <rect x="44" y="216" width="150" height="96" class="pk-ink2" opacity=".35"/>
  <path d="M56 296 l34 -40 l24 22 l20 -16 l48 34" fill="none" stroke="#4A4A4A" stroke-width="3"/>
  {"".join(f'<rect x="{x}" y="{y}" width="{w}" height="5" rx="2" class="pk-ink2" opacity=".55"/>' for x, w in ((206, 214), (44, 150)) for y in range(220 if x == 206 else 324, 392, 12))}
</g>
<g class="pk-pop" {_d(1.9)}>
  <path d="M432 140 C470 140 480 132 500 120" class="pk-sh"/>
  <text x="508" y="106" class="pk-t" style="font:700 19px var(--cd-font-sans)">The headline</text>
  <text x="508" y="128" class="pk-hot pk-m" style="font-size:14px">the story in 3 seconds</text>
</g>
<g class="pk-pop" {_d(2.5)}>
  <path d="M432 330 C470 330 480 322 500 310" class="pk-sd"/>
  <text x="508" y="300" class="pk-t" style="font:700 19px var(--cd-font-sans)">The columns</text>
  <text x="508" y="322" class="pk-m" style="font-size:14px">detail, for those</text>
  <text x="508" y="340" class="pk-m" style="font-size:14px">who want it</text>
</g>
</svg>'''

# ------------------------------------------------------------------ 2 · two shop windows (Day 1, Block 2)
def _clutter():
    import random
    r = random.Random(7); out = []
    for i in range(26):
        x, y = 44 + r.random() * 200, 110 + r.random() * 150
        w, h = 14 + r.random() * 30, 12 + r.random() * 30
        cls = ("pk-s", "pk-sd", "pk-samb", "pk-sbad")[i % 4]
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="3" class="{cls} pk-pop" style="--d:{0.2 + i * 0.05:.2f}s"/>')
    for i in range(6):
        x, y = 50 + r.random() * 190, 100 + r.random() * 160
        out.append(f'<text x="{x:.0f}" y="{y:.0f}" class="pk-bad pk-m pk-pop" style="font-size:12px;--d:{1.4 + i * 0.08:.2f}s">SALE!</text>')
    return "".join(out)
SHOP = f'''<svg viewBox="0 0 600 360" role="img" aria-label="Two shop windows: one crowded with everything, one with a single product under a light">
<g class="pk-in" {_d(0)}><rect x="30" y="80" width="240" height="210" rx="6" class="pk-sd"/><path d="M30 80 l20 -34 h200 l20 34" class="pk-sd"/>
<rect x="330" y="80" width="240" height="210" rx="6" class="pk-s"/><path d="M330 80 l20 -34 h200 l20 34" class="pk-s"/></g>
{_clutter()}
<path d="M450 92 L392 270 H508 Z" fill="rgba(255,224,138,.13)" class="pk-in" {_d(1.0)}/>
<g class="pk-pop" {_d(1.3)}><path d="M416 222 h68 l-7 46 h-54 Z" class="pk-sh pk-fill"/><path d="M434 222 q16 -34 32 0" class="pk-sh"/></g>
<text x="150" y="322" text-anchor="middle" class="pk-bad pk-m pk-in" style="font-size:15px;--d:1.8s">Everything on show</text>
<text x="450" y="322" text-anchor="middle" class="pk-ok pk-m pk-in" style="font-size:15px;--d:2s">One product, well lit</text>
</svg>'''

# ------------------------------------------------------------------ 3 · AI, machine learning, generative AI, LLM (Day 1, Block 1)
LAYERS = [("AI", "Machines doing tasks that need human thinking", "chess programs, route planners"),
          ("Machine learning", "Learns patterns from data, not fixed rules", "card fraud detection, credit scoring"),
          ("Generative AI", "Creates new content", "images, music, slides, text"),
          ("Large language model (LLM)", "Generative AI trained on huge amounts of text", "the models inside Claude and Copilot")]
def _layers():
    out = []
    cx, by = 250, 390
    for i, (t, m, x) in enumerate(LAYERS):
        rx, ry = 230 - i * 52, 180 - i * 40
        cy = by - ry
        cls = "pk-sh pk-fill" if i == 3 else "pk-s pk-fill"
        out.append(f'<g class="pk-pop" {_d(0.2 + i * 0.5)}><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" class="{cls}"/>'
                   f'<text x="{cx}" y="{cy - ry + 26}" text-anchor="middle" class="{"pk-hot" if i == 3 else "pk-t"}" style="font:700 {18 if i < 3 else 15}px var(--cd-font-sans)">{e(t if i < 3 else "LLM")}</text></g>')
        ly = 56 + i * 86
        out.append(f'<g class="pk-in" {_d(0.4 + i * 0.5)}><text x="520" y="{ly}" class="{"pk-hot" if i == 3 else "pk-t"}" style="font:700 19px var(--cd-font-sans)">{e(t)}</text>'
                   f'<text x="520" y="{ly + 24}" class="pk-t" style="font:15px var(--cd-font-sans);opacity:.9">{e(m)}</text>'
                   f'<text x="520" y="{ly + 46}" class="pk-m" style="font-size:13px">e.g. {e(x)}</text></g>')
    return f'<svg viewBox="0 0 960 400" role="img" aria-label="Four circles, one inside the other: AI, machine learning, generative AI, large language models">{"".join(out)}</svg>'
LAYERS_SVG = _layers()

# ------------------------------------------------------------------ 4 · the shape of a great talk (Day 1, Block 3, after Duarte)
def _duarte():
    pts, x = [(60, 250)], 60
    for i in range(7):
        x += 64; pts.append((x, 120 if i % 2 == 0 else 250))
    pts.append((x + 70, 60))
    d = "M" + " L".join(f"{a} {b}" for a, b in pts)
    return f'''<svg viewBox="0 0 640 330" role="img" aria-label="The shape of a talk: it moves between what is and what could be, then ends with a call to act">
<line x1="40" y1="120" x2="600" y2="120" class="pk-sd" stroke-dasharray="6 6"/><line x1="40" y1="250" x2="600" y2="250" class="pk-sd" stroke-dasharray="6 6"/>
<text x="40" y="110" class="pk-hot pk-m" style="font-size:14px">WHAT COULD BE</text><text x="40" y="276" class="pk-m" style="font-size:14px">WHAT IS</text>
<path d="{d}" class="pk-sh pk-draw" style="--len:1400;--t:3s;--d:.3s"/>
<g class="pk-pop" {_d(3.2)}><circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="9" class="pk-hot"/>
<text x="{pts[-1][0] - 10}" y="{pts[-1][1] - 18}" text-anchor="end" class="pk-t" style="font:700 17px var(--cd-font-sans)">The call to act</text></g>
<text x="60" y="306" class="pk-m pk-in" style="font-size:13px;--d:.5s">Start: today</text>
<text x="330" y="306" text-anchor="middle" class="pk-m pk-in" style="font-size:13px;--d:1.5s">Middle: contrast</text>
<text x="590" y="306" text-anchor="end" class="pk-m pk-in" style="font-size:13px;--d:3s">End: a better future</text>
</svg>'''
DUARTE = _duarte()

# ------------------------------------------------------------------ 5 · three charts, same data (Day 1, Block 5)
def _charts():
    br = D.BRANCHES; ch = {b: D.pct(b) for b in br}
    out = ['<svg viewBox="0 0 960 330" role="img" aria-label="The same data three ways: a pie chart, seventeen colored bars, and bars with Salmiya highlighted">']
    # pie
    import math
    tot = sum(D.DEP_Q3.values()); a0 = -math.pi / 2; cx, cy, r = 150, 150, 100
    cols = ["#6F9CE8", "#9FC0F5", "#4F7FCF", "#B9CFF2", "#3B6AB8", "#8FB0E8"]
    for i, b in enumerate(br):
        a1 = a0 + 2 * math.pi * D.DEP_Q3[b] / tot
        x0, y0, x1, y1 = cx + r * math.cos(a0), cy + r * math.sin(a0), cx + r * math.cos(a1), cy + r * math.sin(a1)
        out.append(f'<path d="M{cx} {cy} L{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f} Z" fill="{cols[i]}" stroke="#0B1A33" stroke-width="2" class="pk-pop" {_d(0.1 + i * 0.1)}/>')
        a0 = a1
    out.append(f'<text x="150" y="290" text-anchor="middle" class="pk-bad pk-m pk-in" style="font-size:15px;--d:.8s">Pie: nobody sees the drop</text>')
    # cluttered bars
    pal = ["#FF8A8A", "#FFC46B", "#7FE0A8", "#6F9CE8", "#C59BFF", "#FF9BD2"]
    for i in range(17):
        h = 40 + (i * 37 % 110)
        out.append(f'<rect x="{340 + i * 15}" y="{250 - h}" width="11" height="{h}" fill="{pal[i % 6]}" class="pk-grow" {_d(0.9 + i * 0.04)}/>')
    out.append('<path d="M334 250 h270 M334 250 v-200" class="pk-sd"/>')
    for i in range(5): out.append(f'<line x1="334" y1="{250 - i * 40}" x2="604" y2="{250 - i * 40}" class="pk-sd" opacity=".4"/>')
    out.append('<text x="470" y="290" text-anchor="middle" class="pk-amb pk-m pk-in" style="font-size:15px;--d:1.6s">17 bars: no place to land</text>')
    # highlighted change bars
    zero = 160
    for i, b in enumerate(br):
        v = ch[b]; h = abs(v) * 7; x = 680 + i * 42
        y = zero - h if v > 0 else zero
        cls = "pk-bad" if v < 0 else ""
        fill = "" if v < 0 else 'fill="rgba(255,255,255,.35)"'
        out.append(f'<rect x="{x}" y="{y}" width="30" height="{h}" {fill} class="{cls} pk-grow{" down" if v < 0 else ""}" {_d(1.8 + i * 0.08)}/>')
        out.append(f'<text x="{x + 15}" y="{zero + (h + 18 if v < 0 else 18)}" text-anchor="middle" class="pk-m" style="font-size:10.5px">{b[:3]}</text>')
    out.append(f'<line x1="672" y1="{zero}" x2="932" y2="{zero}" class="pk-sd"/>')
    out.append(f'<text x="802" y="40" text-anchor="middle" class="pk-t pk-in" style="font:700 15px var(--cd-font-sans);--d:2.4s">Salmiya fell {D.SALMIYA_PCT}%</text>')
    out.append('<text x="802" y="290" text-anchor="middle" class="pk-ok pk-m pk-in" style="font-size:15px;--d:2.6s">Highlighted: seen in seconds</text>')
    out.append('</svg>')
    return "".join(out)
CHARTS = _charts()

# ------------------------------------------------------------------ 6 · counter, office, vault (Day 1, Block 6)
COUNTER = f'''<svg viewBox="0 0 640 330" role="img" aria-label="A bank in three rooms: the front counter, the back office and the vault">
<g class="pk-in" {_d(0)}><path d="M30 280 H610" class="pk-sd"/><rect x="40" y="90" width="560" height="190" rx="6" class="pk-sd"/>
<line x1="226" y1="90" x2="226" y2="280" class="pk-sd"/><line x1="413" y1="90" x2="413" y2="280" class="pk-sd"/></g>
<g class="pk-pop" {_d(.4)}><rect x="70" y="200" width="126" height="22" rx="3" class="pk-sok"/><rect x="96" y="168" width="22" height="30" rx="2" class="pk-sok"/><rect x="124" y="164" width="22" height="34" rx="2" class="pk-sok"/><rect x="152" y="170" width="22" height="28" rx="2" class="pk-sok"/></g>
<g class="pk-pop" {_d(.9)}><rect x="262" y="150" width="54" height="68" rx="3" class="pk-samb"/><path d="M272 170 h34 M272 182 h34 M272 194 h24" class="pk-samb"/><rect x="330" y="132" width="44" height="118" rx="3" class="pk-samb"/><circle cx="366" cy="192" r="3" class="pk-amb"/></g>
<g class="pk-pop" {_d(1.4)}><circle cx="506" cy="186" r="52" class="pk-sbad"/><circle cx="506" cy="186" r="14" class="pk-sbad"/><path d="M506 134 v18 M506 220 v18 M454 186 h18 M540 186 h18" class="pk-sbad"/></g>
<text x="133" y="118" text-anchor="middle" class="pk-ok pk-m pk-in" style="font-size:15px;--d:.5s">COUNTER</text>
<text x="320" y="118" text-anchor="middle" class="pk-amb pk-m pk-in" style="font-size:15px;--d:1s">BACK OFFICE</text>
<text x="506" y="118" text-anchor="middle" class="pk-bad pk-m pk-in" style="font-size:15px;--d:1.5s">VAULT</text>
<text x="133" y="306" text-anchor="middle" class="pk-t pk-in" style="font:14px var(--cd-font-sans);--d:.6s">Any visitor sees it</text>
<text x="320" y="306" text-anchor="middle" class="pk-t pk-in" style="font:14px var(--cd-font-sans);--d:1.1s">Staff only</text>
<text x="506" y="306" text-anchor="middle" class="pk-t pk-in" style="font:14px var(--cd-font-sans);--d:1.6s">Never leaves</text>
</svg>'''

# ------------------------------------------------------------------ 7 · the tailor (Day 2, Block 1)
def _shirt(x, y, cls, extra=""):
    return f'<path d="M{x - 22} {y} l-16 12 l8 14 l8 -5 v40 h40 v-40 l8 5 l8 -14 l-16 -12 q-12 8 -20 0 Z" class="{cls}" {extra}/>'
TAILOR = f'''<svg viewBox="0 0 640 320" role="img" aria-label="A shop rack of identical shirts, and a tailor measuring one person">
<g class="pk-in" {_d(0)}><path d="M30 60 H290 M50 60 v200 M270 60 v200" class="pk-sd"/>
{"".join(_shirt(76 + i * 44, 80, "pk-sd") for i in range(5))}
<text x="160" y="196" text-anchor="middle" class="pk-bad pk-m" style="font-size:15px">ONE SIZE FOR</text><text x="160" y="216" text-anchor="middle" class="pk-bad pk-m" style="font-size:15px">EVERY ROOM</text></g>
<g class="pk-in" {_d(.8)}><circle cx="470" cy="84" r="20" class="pk-s"/>{_shirt(470, 108, "pk-sh pk-fill")}<path d="M458 170 l-10 60 M482 170 l10 60" class="pk-s"/></g>
<path d="M418 128 C440 150 500 150 522 128" class="pk-samb pk-draw" style="--len:140;--d:1.4s" stroke-dasharray="4 4"/>
<g class="pk-pop" {_d(1.8)}><circle cx="570" cy="96" r="18" class="pk-s"/><path d="M570 114 v50 M570 126 l-30 12 M570 126 l24 18 M570 164 l-12 46 M570 164 l12 46" class="pk-s"/></g>
<text x="490" y="270" text-anchor="middle" class="pk-ok pk-m pk-in" style="font-size:15px;--d:2.2s">CUT TO FIT THIS ROOM</text>
</svg>'''

# ------------------------------------------------------------------ 8 · two brains in sync (Day 2, Block 1, after Hasson)
def _wave(y, cls, amp=22):
    d = "M0 0 " + " ".join(f"q 15 {-amp if i % 2 == 0 else amp} 30 0" for i in range(16))
    return f'<g transform="translate(0,{y})"><path d="{d}" class="{cls} pk-wave"/></g>'
SYNC = f'''<svg viewBox="0 0 640 320" role="img" aria-label="A speaker and a listener with the same brain pattern when the story is clear">
<defs><clipPath id="pkclip1"><rect x="190" y="40" width="300" height="240"/></clipPath></defs>
<g class="pk-in" {_d(0)}><circle cx="100" cy="100" r="40" class="pk-s pk-fill"/><path d="M100 140 v60 M100 160 l-34 26 M100 160 l34 26" class="pk-s"/>
<text x="100" y="236" text-anchor="middle" class="pk-m" style="font-size:15px">SPEAKER</text></g>
<g class="pk-in" {_d(.4)}><circle cx="560" cy="100" r="40" class="pk-s pk-fill"/><path d="M560 140 v60 M560 160 l-34 26 M560 160 l34 26" class="pk-s"/>
<text x="560" y="236" text-anchor="middle" class="pk-m" style="font-size:15px">LISTENER</text></g>
<g clip-path="url(#pkclip1)"><g transform="translate(190,0)">{_wave(90, "pk-sh")}{_wave(160, "pk-sh")}</g></g>
<text x="340" y="70" text-anchor="middle" class="pk-hot pk-m pk-in" style="font-size:14px;--d:.8s">SPEAKER'S BRAIN</text>
<text x="340" y="206" text-anchor="middle" class="pk-hot pk-m pk-in" style="font-size:14px;--d:1s">LISTENER'S BRAIN</text>
<text x="340" y="270" text-anchor="middle" class="pk-ok pk-in" style="font:700 18px var(--cd-font-sans);--d:1.6s">Same pattern = they understand</text>
</svg>'''

# ------------------------------------------------------------------ 9 · primacy and recency (Day 2, Block 2)
UCURVE = f'''<svg viewBox="0 0 640 330" role="img" aria-label="A U-shaped curve: people remember the start and the end of a talk best, the middle fades">
<path d="M70 40 V270 H600" class="pk-sd"/>
<text x="60" y="44" text-anchor="end" class="pk-m" style="font-size:12px">MORE</text><text x="60" y="270" text-anchor="end" class="pk-m" style="font-size:12px">LESS</text>
<text x="335" y="300" text-anchor="middle" class="pk-m" style="font-size:13px">YOUR TALK, FROM THE FIRST MINUTE TO THE LAST</text>
<text x="36" y="160" text-anchor="middle" class="pk-m" style="font-size:12px" transform="rotate(-90 36 160)">WHAT PEOPLE REMEMBER</text>
<path d="M90 60 C150 220, 250 240, 335 240 C420 240, 520 220, 580 60" class="pk-sh pk-draw" style="--len:700;--t:2.2s;--d:.3s"/>
<g class="pk-pop" {_d(.6)}><circle cx="96" cy="72" r="8" class="pk-hot"/><text x="112" y="66" class="pk-t" style="font:700 17px var(--cd-font-sans)">Start: your hook</text></g>
<g class="pk-pop" {_d(1.4)}><text x="335" y="226" text-anchor="middle" class="pk-m" style="font-size:14px">the middle fades</text></g>
<g class="pk-pop" {_d(2.4)}><circle cx="574" cy="72" r="8" class="pk-hot"/><text x="558" y="66" text-anchor="end" class="pk-t" style="font:700 17px var(--cd-font-sans)">End: your ask and a date</text></g>
</svg>'''

# ------------------------------------------------------------------ 10 · chart chooser (Aya, 2026-12-17): which chart for which job
def _chart_types():
    tiles = [("Bar", "Compare a few items:", "branches, products, banks."),
             ("Line", "Show change over time:", "months, quarters, years."),
             ("Pie or donut", "Parts of one total.", "Use 2 to 4 parts only."),
             ("Stacked bar", "The mix inside each group:", "for example, deposit types."),
             ("Scatter", "Do two numbers move", "together? Each dot is one item."),
             ("Waterfall", "How a start number", "became the end number."),
             ("One big number", "One fact the room", "must remember."),
             ("Table", "When people must look", "up exact values.")]
    W, H, cw, ch = 1240, 470, 290, 220
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Eight chart types and when to use each one">']
    for i, (name, l1, l2) in enumerate(tiles):
        x, y = 12 + (i % 4) * (cw + 20), 8 + (i // 4) * (ch + 18)
        d = f"{0.1 + i * 0.12:.2f}s"
        out.append(f'<g class="pk-in" style="--d:{d}"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="rgba(255,255,255,.05)" stroke="rgba(255,255,255,.18)"/>')
        gx, gy = x + 24, y + 18          # chart box 242 x 100
        g = []
        if i == 0:
            for k, hgt in enumerate([60, 74, 30, 66, 52]):
                g.append(f'<rect x="{gx + k * 48}" y="{gy + 100 - hgt}" width="34" height="{hgt}" rx="3" class="{"pk-hot" if k == 2 else ""}" fill="rgba(255,255,255,.32)"/>')
        elif i == 1:
            g.append(f'<polyline class="pk-sh" points="{gx},{gy + 80} {gx + 50},{gy + 70} {gx + 100},{gy + 74} {gx + 150},{gy + 46} {gx + 200},{gy + 30} {gx + 240},{gy + 10}"/>')
            g.append(f'<line class="pk-sd" x1="{gx}" y1="{gy + 100}" x2="{gx + 242}" y2="{gy + 100}"/>')
        elif i == 2:
            cx, cy, r = gx + 121, gy + 50, 46
            g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="rgba(255,255,255,.32)" stroke-width="26"/>')
            g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="var(--cd-accent-soft)" stroke-width="26" stroke-dasharray="{0.3 * 2 * 3.1416 * r:.1f} 999" transform="rotate(-90 {cx} {cy})"/>')
        elif i == 3:
            for k, (a, b) in enumerate([(40, 40), (55, 30), (30, 55), (45, 35)]):
                bx = gx + 10 + k * 58
                g.append(f'<rect x="{bx}" y="{gy + 100 - a - b}" width="36" height="{b}" fill="var(--cd-accent-soft)"/><rect x="{bx}" y="{gy + 100 - a}" width="36" height="{a}" fill="rgba(255,255,255,.32)"/>')
        elif i == 4:
            for px, py in [(10, 88), (40, 76), (62, 80), (90, 60), (118, 58), (140, 44), (170, 40), (196, 22), (226, 14), (80, 70), (156, 30)]:
                g.append(f'<circle cx="{gx + px}" cy="{gy + py}" r="5" class="pk-hot"/>')
            g.append(f'<line class="pk-sd" x1="{gx}" y1="{gy + 100}" x2="{gx + 242}" y2="{gy + 100}"/>')
        elif i == 5:
            steps = [(0, 30, 70, "rgba(255,255,255,.32)"), (48, 30, 18, "#7FE0A8"), (96, 48, 22, "#7FE0A8"), (144, 50, 20, "#FF8A8A"), (192, 50, 50, "var(--cd-accent-soft)")]
            for sx, top, hgt, col in steps:
                g.append(f'<rect x="{gx + sx}" y="{gy + top}" width="38" height="{hgt}" rx="3" fill="{col}"/>')
        elif i == 6:
            g.append(f'<text x="{gx + 121}" y="{gy + 76}" text-anchor="middle" class="pk-t" style="font-size:64px;font-weight:800;fill:var(--cd-accent-soft)">12%</text>')
        else:
            for r_ in range(4):
                for c_ in range(3):
                    g.append(f'<rect x="{gx + c_ * 82}" y="{gy + r_ * 25}" width="76" height="20" rx="3" fill="{"rgba(255,255,255,.28)" if r_ == 0 else "rgba(255,255,255,.12)"}"/>')
        out += g
        out.append(f'<text x="{x + 24}" y="{y + 152}" class="pk-t" style="font-size:24px;font-weight:800">{name}</text>')
        out.append(f'<text x="{x + 24}" y="{y + 180}" class="pk-t" style="font-size:17px;opacity:.85">{l1}</text>')
        out.append(f'<text x="{x + 24}" y="{y + 202}" class="pk-t" style="font-size:17px;opacity:.85">{l2}</text></g>')
    out.append('</svg>')
    return "".join(out)
CHART_TYPES = _chart_types()
