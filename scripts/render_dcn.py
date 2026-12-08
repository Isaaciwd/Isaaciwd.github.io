"""Render the slide-deck DynamicConvDemo cartoon (presentation/components/DynamicConvDemo.vue) to PNG frames.

Same synthetic field, kernel path and hand-made generator rules as the Vue component; the three
stages (standard -> dynamic -> deformable) cycle automatically instead of advancing on clicks.
Frames are drawn at SS x resolution and downsampled for antialiasing.
"""
from __future__ import annotations

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
FONT_DIR = sys.argv[2]
os.makedirs(OUT, exist_ok=True)

SS = 2                      # supersampling factor
W_OUT, H_OUT = 960, 472     # same frame size as the other research-card videos
FPS = 24

# --- grid and field (identical to the Vue component) --------------------------------------------
NX, NY = 18, 10
Y0, AMP, KX, WIDTH = 5.0, 3.2, 2 * math.pi / 9, 0.9
front = lambda x: Y0 + AMP * math.sin(KX * x)


def field(x: float, y: float) -> float:
    blob = 0.35 * math.exp(-((((x - 13.5 + 1.5 * NX) % NX) - NX / 2) ** 2 + (y - 7.5) ** 2) / 2.5)
    return math.tanh((y - front(x)) / WIDTH) + blob


def frame_vec(x: float):
    dy = AMP * KX * math.cos(KX * x)
    n = math.hypot(1, dy)
    return (1 / n, dy / n), (-dy / n, 1 / n)   # tangent (flow), normal (toward larger field)


def bilinear(x: float, y: float) -> float:
    gx, gy = x - 0.5, y - 0.5
    i, j = math.floor(gx), math.floor(gy)
    u, v = gx - i, gy - j
    f = lambda a, b: field(((a % NX) + NX) % NX + 0.5, min(NY - 1, max(0, b)) + 0.5)
    return ((1 - u) * (1 - v) * f(i, j) + u * (1 - v) * f(i + 1, j)
            + (1 - u) * v * f(i, j + 1) + u * v * f(i + 1, j + 1))


D = [(dx, dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1)]
W_FIXED = [0.05, 0.12, 0.05, 0.12, 0.32, 0.12, 0.05, 0.12, 0.05]   # standard conv: a smoother
MOVE, PAUSE = 320, 480
MID = NX // 2
ROW = NX + 1
# Web loop: one eastward lap along the middle row (crosses the front twice); the 18-step lap
# (14.4 s) equals the stage cycle, so the video loops seamlessly.
PATH = [(MID + k + 0.5, 4.5) for k in range(NX)]

# --- stage schedule (ms): hold, cross-fade 900 ms, ... then fade back to stage 0 ----------------
HOLD = [3800, 3800, 4100]   # + 3 x 900 ms fades = 14.4 s = one lap
FADE = 900
SEG = []
t = 0
for s in range(3):
    SEG.append((t, t + HOLD[s], s))
    t += HOLD[s] + FADE
TOTAL = t   # last fade returns to stage 0, so the loop is seamless


def ease(u: float) -> float:
    return 2 * u * u if u < 0.5 else 1 - (-2 * u + 2) ** 2 / 2


STAGE_CYCLE = False   # False: deformable + dynamic for the whole loop (website: no captions to explain stages)


def stage_mix(tm: float):
    """(dyn, off, caption stage, caption alpha) at time tm."""
    if not STAGE_CYCLE:
        return 1, 1, 2, 1.0
    targets = [(0, 0), (1, 0), (1, 1)]
    for k, (a, b, s) in enumerate(SEG):
        if a <= tm < b:
            return (*targets[s], s, 1.0)
        nxt = (k + 1) % 3
        if b <= tm < b + FADE:
            e = ease((tm - b) / FADE)
            d = targets[s][0] + (targets[nxt][0] - targets[s][0]) * e
            o = targets[s][1] + (targets[nxt][1] - targets[s][1]) * e
            cap, al = (s, 1 - 2 * e) if e < 0.5 else (nxt, 2 * e - 1)
            return d, o, cap, al
    return 0, 0, 0, 1.0


def kernel(tm: float, dyn: float, off: float):
    step = int(tm // (MOVE + PAUSE)) % len(PATH)
    ph = min(1.0, (tm % (MOVE + PAUSE)) / MOVE)
    sm = ph * ph * (3 - 2 * ph)
    ax, ay = PATH[step]
    bx, by = ax + 1, ay
    cx, cy = ax + (bx - ax) * sm, ay + (by - ay) * sm
    t_, nrm = frame_vec(cx)
    g = math.exp(-(((cy - front(cx)) / 2.0) ** 2))
    taps, out = [], 0.0
    for k, (dx, dy) in enumerate(D):
        w_dyn = (1 - g) * W_FIXED[k] + g * 0.55 * (dx * nrm[0] + dy * nrm[1])
        along = dx * t_[0] + dy * t_[1]
        ox = off * (-0.55 * t_[0] + 0.6 * along * t_[0])
        oy = off * (-0.55 * t_[1] + 0.6 * along * t_[1])
        w = (1 - dyn) * W_FIXED[k] + dyn * w_dyn
        x, y = cx + dx + ox, cy + dy + oy
        out += w * bilinear(x, y)
        taps.append((x, y, cx + dx, cy + dy, w))
    return (cx, cy), taps, out


# --- drawing ------------------------------------------------------------------------------------
BG = (255, 255, 255)
GOLD, DARKGOLD, GREY, INK = (207, 184, 124), (141, 115, 52), (86, 90, 92), (25, 25, 25)
C = 38 * SS                                  # cell size
FX, FY = 24 * SS, 24 * SS                    # field origin
GW, GH = NX * C, NY * C
SIDE_X = FX + GW + 34 * SS                   # side panel origin

font = lambda name, px: ImageFont.truetype(os.path.join(FONT_DIR, name), px * SS)
F_TITLE = font("DejaVuSans-Bold.ttf", 15)
F_CELL = font("DejaVuSansMono.ttf", 13)
F_TXT = font("DejaVuSans.ttf", 13)
F_OUT = font("DejaVuSans-Bold.ttf", 16)
F_CAP = font("DejaVuSans-Bold.ttf", 17)


def lerp(a, b, u):
    return tuple(round(p + (q - p) * u) for p, q in zip(a, b))


# static background: field cells, grid lines, front
base = Image.new("RGB", (W_OUT * SS, H_OUT * SS), BG)
bd = ImageDraw.Draw(base)
for j in range(NY):
    for i in range(NX):
        s = max(-1.0, min(1.0, field(i + 0.5, j + 0.5)))
        rgb = lerp((238, 240, 242), (143, 170, 200), -s) if s < 0 else lerp((238, 240, 242), (214, 190, 140), s)
        bd.rectangle([FX + i * C, FY + j * C, FX + (i + 1) * C, FY + (j + 1) * C], fill=rgb)
for i in range(1, NX):
    bd.line([FX + i * C, FY, FX + i * C, FY + GH], fill=(252, 252, 252), width=SS)
for j in range(1, NY):
    bd.line([FX, FY + j * C, FX + GW, FY + j * C], fill=(252, 252, 252), width=SS)
pts = [(FX + (k / 180) * NX * C, FY + front((k / 180) * NX) * C) for k in range(181)]
for k in range(0, 180, 2):                    # dashed front
    if k % 6 < 4:
        bd.line([pts[k], pts[k + 2]], fill=DARKGOLD, width=3 * SS)
bd.rectangle([FX, FY, FX + GW, FY + GH], outline=(162, 164, 163), width=SS)

CAPTIONS = ["1. Standard convolution: the same 9 weights everywhere",
            "2. Dynamic: weights recomputed from the local weather",
            "3. Deformable + dynamic: taps also move off the grid"]


def tap_r(w):
    return (3 + 13 * math.sqrt(min(1.0, abs(w) / 0.6))) * C / 23


def draw_frame(tm: float) -> Image.Image:
    dyn, off, cap, cap_a = stage_mix(tm)
    (cx, cy), taps, out = kernel(tm, dyn, off)
    im = base.copy()
    # overlay layer clipped to the field (kernel wraps east-west like on a globe)
    lay = Image.new("RGBA", (GW, GH), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    shift0 = -math.floor(cx / NX)
    for sh in (-1, 0, 1):
        dxp = (sh + shift0) * GW
        for (x, y, bx, by, w) in taps:
            ld.ellipse([bx * C + dxp - 2.2 * SS, by * C - 2.2 * SS, bx * C + dxp + 2.2 * SS, by * C + 2.2 * SS], fill=(0, 0, 0, 90))
            ld.line([bx * C + dxp, by * C, x * C + dxp, y * C], fill=(0, 0, 0, 140), width=round(1.4 * SS))
        for (x, y, bx, by, w) in taps:
            r = tap_r(w)
            col = GOLD if w >= 0 else GREY
            ld.ellipse([x * C + dxp - r, y * C - r, x * C + dxp + r, y * C + r], fill=(*col, 235), outline=(0, 0, 0, 255), width=SS)
        ld.rectangle([(cx - 0.5) * C + dxp, (cy - 0.5) * C, (cx + 0.5) * C + dxp, (cy + 0.5) * C], outline=(0, 0, 0, 255), width=round(2.4 * SS))
    im.paste(lay, (FX, FY), lay)
    d = ImageDraw.Draw(im)

    # side panel: the 9 weights, output, legend
    cw, ch, gap = 62 * SS, 44 * SS, 4 * SS
    gx0 = SIDE_X
    d.text((gx0 + (3 * cw + 2 * gap) / 2, FY + 4 * SS), "The 9 weights", font=F_TITLE, fill=INK, anchor="mt")
    gy0 = FY + 30 * SS
    for k, (_, _, _, _, w) in enumerate(taps):
        a = min(1.0, abs(w) / 0.6)
        col = GOLD if w >= 0 else GREY
        fill = lerp(BG, col, 0.15 + 0.85 * a)
        x0 = gx0 + (k % 3) * (cw + gap)
        y0 = gy0 + (k // 3) * (ch + gap)
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=fill, outline=(162, 164, 163), width=SS)
        txt = ("+" if w >= 0 else "−") + f"{abs(w):.2f}"
        d.text((x0 + cw / 2, y0 + ch / 2), txt, font=F_CELL, fill=(255, 255, 255) if (w < 0 and a > 0.55) else INK, anchor="mm")
    oy = gy0 + 3 * (ch + gap) + 18 * SS
    mx = gx0 + (3 * cw + 2 * gap) / 2
    d.text((mx, oy), "output = Σ weight × value", font=F_TXT, fill=GREY, anchor="mt")
    d.text((mx, oy + 22 * SS), f"= {out:+.2f}", font=F_OUT, fill=INK, anchor="mt")
    # legend
    ly = oy + 62 * SS
    items = [("dot", GOLD, "+ weight"), ("dot", GREY, "− weight"), ("sq", None, "output point"), ("dash", DARKGOLD, "front")]
    for n, (kind, col, label) in enumerate(items):
        x0, y0 = gx0 + 6 * SS, ly + n * 22 * SS
        if kind == "dot":
            d.ellipse([x0, y0, x0 + 12 * SS, y0 + 12 * SS], fill=col, outline=(0, 0, 0), width=SS)
        elif kind == "sq":
            d.rectangle([x0, y0, x0 + 12 * SS, y0 + 12 * SS], outline=(0, 0, 0), width=2 * SS)
        else:
            d.line([x0 - 2 * SS, y0 + 6 * SS, x0 + 14 * SS, y0 + 6 * SS], fill=col, width=3 * SS)
        d.text((x0 + 22 * SS, y0 + 6 * SS), label, font=F_TXT, fill=GREY, anchor="lm")
    d.text((gx0 + 6 * SS, ly + 4 * 22 * SS + 2 * SS), "size = |weight|", font=F_TXT, fill=GREY, anchor="lt")

    # stage caption under the field (cross-fades with the stage)
    cap_col = lerp(BG, DARKGOLD, max(0.0, min(1.0, cap_a)))
    d.text((FX, FY + GH + 14 * SS), CAPTIONS[cap], font=F_CAP, fill=cap_col, anchor="lt")
    return im.resize((W_OUT, H_OUT), Image.LANCZOS)


n = int(TOTAL / 1000 * FPS)
for f in range(n):
    draw_frame(f * 1000 / FPS).save(os.path.join(OUT, f"f{f:04d}.png"))
# still for the poster / reduced-motion fallback: deformable stage, kernel on the front
draw_frame(SEG[2][0] + 2400).save(os.path.join(OUT, "poster.png"))
print(n, "frames,", TOTAL / 1000, "s")

# Encoding (field only, no side panel or caption):
#   ffmpeg -framerate 24 -i frames/f%04d.png -vf "crop=686:382:23:23" -c:v libx264 -pix_fmt yuv420p \
#          -crf 24 -preset slow -movflags +faststart -an public/media/dcn_conv.mp4
#   thumbnail: same crop plus ",scale=480:-2" -> public/media/pubs/dcn_conv_field.mp4
