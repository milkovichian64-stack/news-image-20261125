#!/usr/bin/env python3
"""V2 — 'The World in One Day', 25 Nov 2026. Denser, richer front-page infographic."""
from PIL import Image, ImageDraw, ImageFont
import math, os, random

W = H = 1024
PAPER = (246, 240, 228)
INK = (22, 26, 36)
WHITE = (255, 255, 255)
random.seed(25)

SB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
def F(p, s): return ImageFont.truetype(p, s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def rr(box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def T(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def grad(x0, y0, x1, y1, top, bot):
    for i in range(y1 - y0):
        t = i / max(1, (y1 - y0 - 1))
        c = tuple(int(top[j] + (bot[j] - top[j]) * t) for j in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)

def panel(x, y, w, h, tint, chip, chip_color, headline, sub, art, badge=None):
    rr([x + 3, y + 4, x + w + 3, y + h + 4], 14, fill=(214, 206, 188))
    rr([x, y, x + w, y + h], 14, fill=tint, outline=(178, 168, 148), width=2)
    cf = F(FB, 16)
    cw = d.textlength(chip, font=cf) + 20
    rr([x + 12, y + 10, x + 12 + cw, y + 39], 8, fill=chip_color)
    T(x + 22, y + 16, chip, cf, fill=WHITE)
    if badge:
        bf = F(FB, 19)
        bw = d.textlength(badge, font=bf) + 22
        rr([x + w - 12 - bw, y + 10, x + w - 12, y + 41], 8, fill=(24, 28, 44))
        T(x + w - 12 - bw + 11, y + 16, badge, bf, fill=(255, 214, 90))
    art(x, y, w, h)
    hf = F(FB, 24)
    lines = wrap(headline, hf, w - 26)
    subs = wrap(sub, F(FR, 15), w - 26) if sub else []
    hy = y + h - 14 - 19 * len(subs) - 25 * len(lines)
    for ln in lines:
        T(x + 13, hy, ln, hf); hy += 25
    for ln in subs:
        T(x + 13, hy + 2, ln, F(FR, 15), fill=(88, 90, 98)); hy += 19

# ================= masthead =================
d.rectangle([0, 0, W, 104], fill=(16, 21, 40))
T(512, 8, "The World in One Day", F(SB, 52), fill=(255, 214, 90), anchor="ma")
T(512, 72, "WEDNESDAY, 25 NOVEMBER 2026  ·  ONE DAY, ONE PICTURE  ·  THE STORIES THAT MATTERED",
  F(FB, 16), fill=(205, 213, 232), anchor="ma")
d.rectangle([0, 104, W, 109], fill=(196, 36, 36))

# ================= hero: Riyadh =================
def hero_art(x, y, w, h):
    ax0, ay0, ax1, ay1 = x + 10, y + 48, x + w - 10, y + h - 96
    grad(ax0, ay0, ax1, ay1 - 26, (252, 176, 96), (250, 226, 178))
    d.rectangle([ax0, ay1 - 26, ax1, ay1], fill=(52, 52, 70))
    d.line([(ax0, ay1 - 13), (ax1, ay1 - 13)], fill=(240, 200, 90), width=2)
    base = ay1 - 26
    # sun glow
    d.ellipse([x + 400, ay0 + 6, x + 520, ay0 + 126], fill=(255, 196, 92))
    # skyline with lit windows
    bl = [(24, 58, 74), (92, 44, 52), (146, 66, 96), (560, 52, 64), (624, 40, 44),
          (676, 60, 84), (748, 46, 58), (806, 64, 70), (882, 48, 50)]
    for bx, bw, bh in bl:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(64, 66, 86))
        for wy in range(base - bh + 8, base - 8, 13):
            for wx in range(x + bx + 6, x + bx + bw - 6, 11):
                if random.random() < 0.45:
                    d.rectangle([wx, wy, wx + 4, wy + 6], fill=(255, 214, 120))
    # Kingdom-Centre-like tower
    tx0, tx1, ttop = x + 236, x + 388, ay0 + 16
    d.polygon([(tx0, base), (tx0 + 16, ttop), (tx1 - 16, ttop), (tx1, base)], fill=(34, 40, 62))
    d.polygon([(tx0 + 40, base), (tx0 + 54, ttop + 34), (tx1 - 54, ttop + 34), (tx1 - 40, base)], fill=(250, 205, 150))
    for wy in range(ttop + 10, base - 10, 14):
        for wx in (tx0 + 22, tx1 - 28):
            d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 220, 130))
    # explosion at tower top
    cx, cy = x + 312, ay0 + 22
    for R, col in [(46, (226, 84, 26)), (32, (245, 130, 32)), (20, (255, 190, 70))]:
        pts = []
        for i in range(16):
            ang = math.pi * i / 8
            r = R if i % 2 == 0 else R * 0.45
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        d.polygon(pts, fill=col)
    # smoke plume
    for sx, sy, sr in [(368, 26, 17), (396, 16, 13), (344, 14, 11), (420, 24, 9)]:
        d.ellipse([x + sx - sr, ay0 + sy - sr, x + sx + sr, ay0 + sy + sr], fill=(148, 144, 146))
    # incoming missile
    d.line([(x + 66, ay0 + 30), (cx - 40, cy + 8)], fill=(170, 70, 40), width=4)
    d.polygon([(x + 40, ay0 + 18), (x + 76, ay0 + 24), (x + 58, ay0 + 42)], fill=(80, 84, 98))
    d.polygon([(x + 70, ay0 + 30), (x + 92, ay0 + 34), (x + 72, ay0 + 44)], fill=(240, 130, 40))

panel(20, 120, 984, 302, (253, 248, 238), "MIDDLE EAST", (178, 34, 40),
      "Houthi missile hits Riyadh's tallest tower",
      "Second strike on the Saudi financial district in a week. Saudi-led coalition answers by bombing Yemen's Hodeidah port as Red Sea tensions flare again.",
      hero_art, badge="11 WOUNDED")

# ================= row 2 =================
def art_huawei(x, y, w, h):
    top = y + 50
    d.polygon([(x + 26, top + 24), (x + w // 2 - 16, top + 0), (x + w - 92, top + 24)], fill=(88, 98, 128))
    d.rectangle([x + 26, top + 26, x + w - 92, top + 31], fill=(88, 98, 128))
    for i in range(4):
        cx = x + 40 + i * 58
        d.rectangle([cx, top + 35, cx + 20, top + 76], fill=(118, 128, 152))
        d.rectangle([cx - 3, top + 31, cx + 23, top + 35], fill=(88, 98, 128))
    d.rectangle([x + 26, top + 78, x + w - 92, top + 83], fill=(88, 98, 128))
    d.rectangle([x + 18, top + 85, x + w - 84, top + 90], fill=(105, 114, 140))
    # gavel
    d.line([(x + w - 84, top + 26), (x + w - 40, top + 70)], fill=(110, 64, 26), width=9)
    d.rounded_rectangle([x + w - 112, top + 6, x + w - 66, top + 34], radius=6, fill=(146, 88, 38))
    # GUILTY stamp
    st = Image.new("RGBA", (124, 40), (0, 0, 0, 0))
    sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([2, 2, 122, 38], radius=6, outline=(196, 36, 36), width=4)
    sd.text((62, 20), "GUILTY", font=F(FB, 22), fill=(196, 36, 36), anchor="mm")
    st = st.rotate(16, expand=True)
    img.paste(st, (x + w - 146, top + 6), st)

def art_space(x, y, w, h):
    top = y + 46
    rr([x + 10, top, x + w - 10, top + 100], 10, fill=(14, 20, 46))
    for sx, sy in [(36, 16), (110, 74), (226, 20), (272, 88), (64, 96), (176, 100), (286, 40)]:
        d.ellipse([x + sx, top + sy, x + sx + 4, top + sy + 4], fill=(255, 240, 180))
    # earth curve
    d.pieslice([x + 10, top + 70, x + w - 10, top + 116], 180, 360, fill=(52, 110, 190))
    cx, cy = x + w // 2, top + 42
    d.rectangle([cx - 70, cy - 11, cx - 15, cy + 11], fill=(70, 130, 220))
    d.rectangle([cx + 15, cy - 11, cx + 70, cy + 11], fill=(70, 130, 220))
    for gx in range(cx - 66, cx - 18, 12): d.line([(gx, cy - 11), (gx, cy + 11)], fill=(40, 90, 160), width=2)
    for gx in range(cx + 18, cx + 66, 12): d.line([(gx, cy - 11), (gx, cy + 11)], fill=(40, 90, 160), width=2)
    rr([cx - 17, cy - 21, cx + 17, cy + 21], 8, fill=(228, 231, 238))
    d.rectangle([cx - 56, cy - 44, cx - 26, cy - 26], fill=(205, 40, 40))
    d.rectangle([cx + 26, cy - 44, cx + 56, cy - 26], fill=(18, 118, 58))
    d.ellipse([cx + 36, cy - 41, cx + 46, cy - 31], fill=(240, 240, 240))

def art_tariff(x, y, w, h):
    top = y + 52
    grad(x + 10, top, x + w - 10, top + 66, (168, 205, 235), (205, 228, 245))
    # crane
    d.rectangle([x + 236, top + 2, x + 244, top + 66], fill=(90, 96, 110))
    d.rectangle([x + 150, top + 2, x + 244, top + 9], fill=(90, 96, 110))
    d.line([(x + 168, top + 9), (x + 168, top + 26)], fill=(90, 96, 110), width=3)
    d.rectangle([x + 152, top + 26, x + 184, top + 44], fill=(200, 90, 50))
    # ship + containers
    cols = [(196, 60, 50), (52, 120, 190), (40, 150, 90), (230, 160, 40)]
    for i, c in enumerate(cols):
        d.rectangle([x + 30 + i * 52, top + 62, x + 78 + i * 52, top + 82], fill=c)
    for i, c in enumerate(cols[:3]):
        d.rectangle([x + 56 + i * 52, top + 42, x + 104 + i * 52, top + 62], fill=c)
    d.polygon([(x + 16, top + 82), (x + 268, top + 82), (x + 248, top + 102), (x + 40, top + 102)], fill=(40, 46, 64))
    d.rectangle([x + 10, top + 100, x + w - 10, top + 106], fill=(90, 150, 200))
    # % tag
    tx, ty = x + w - 92, top + 30
    d.polygon([(tx, ty), (tx + 66, ty), (tx + 66, ty + 44), (tx + 22, ty + 44), (tx, ty + 22)], fill=(200, 40, 40))
    T(tx + 36, ty + 5, "%", F(FB, 30), fill=WHITE, anchor="ma")

PY, PH, PW, GAP, MX = 434, 242, 320, 12, 20
panel(MX, PY, PW, PH, (238, 243, 252), "TECH ON TRIAL", (52, 90, 160),
      "Huawei convicted in US court", "Guilty on 10 of 12 counts — bank fraud, sanctions breaches and trade-secret theft.", art_huawei, badge="10 / 12")
panel(MX + PW + GAP, PY, PW, PH, (233, 239, 250), "SPACE", (30, 90, 170),
      "Pakistan's 1st astronaut at Tiangong", "Shenzhou-24 docks: Muhammad Zeeshan Ali, first foreigner aboard China's station.", art_space, badge="A FIRST")
panel(MX + 2 * (PW + GAP), PY, PW, PH, (253, 243, 228), "TRADE", (196, 110, 20),
      "US proposes tariffs on 14 partners", "Washington targets excess capacity.", art_tariff, badge="14 NATIONS")

# ================= row 3 =================
def art_chip(x, y, w, h):
    cx, cy = x + 88, y + 86
    for i in range(4):
        d.rectangle([cx - 30 + i * 20, cy - 36, cx - 25 + i * 20, cy - 28], fill=(150, 155, 165))
        d.rectangle([cx - 30 + i * 20, cy + 28, cx - 25 + i * 20, cy + 36], fill=(150, 155, 165))
    rr([cx - 30, cy - 30, cx + 30, cy + 30], 9, fill=(30, 34, 44))
    rr([cx - 21, cy - 21, cx + 21, cy + 21], 6, fill=(118, 185, 0))
    T(cx, cy - 13, "AI", F(FB, 24), fill=(16, 20, 10), anchor="ma")
    bx, by = x + 168, y + 50
    rr([bx, by, bx + 132, by + 48], 10, fill=WHITE, outline=(165, 165, 165), width=2)
    d.polygon([(bx + 14, by + 48), (bx + 30, by + 48), (bx + 16, by + 62)], fill=WHITE)
    T(bx + 66, by + 11, "\u201cSorry.\u201d", F(FB, 23), anchor="ma")

def art_rescue(x, y, w, h):
    top = y + 48
    d.rectangle([x + 22, top + 26, x + 158, top + 84], fill=(238, 228, 208), outline=(150, 140, 120), width=2)
    d.polygon([(x + 14, top + 26), (x + 166, top + 26), (x + 148, top + 6), (x + 32, top + 6)], fill=(200, 60, 50))
    T(x + 90, top + 40, "MARKET", F(FB, 18), fill=(120, 90, 60), anchor="ma")
    d.rectangle([x + 76, top + 60, x + 104, top + 84], fill=(110, 130, 160))
    # police light bar
    d.rectangle([x + 196, top + 58, x + 252, top + 70], fill=(40, 44, 56))
    d.ellipse([x + 202, top + 48, x + 218, top + 62], fill=(230, 50, 50))
    d.ellipse([x + 230, top + 48, x + 246, top + 62], fill=(60, 110, 240))
    d.rectangle([x + 190, top + 70, x + 258, top + 84], fill=(225, 228, 235), outline=(150, 150, 160), width=2)
    # shield
    sx, sy = x + w - 52, top + 22
    d.polygon([(sx - 26, sy - 20), (sx + 26, sy - 20), (sx + 26, sy + 8), (sx, sy + 34), (sx - 26, sy + 8)], fill=(40, 130, 76))
    d.line([(sx - 13, sy + 2), (sx - 4, sy + 12), (sx + 14, sy - 10)], fill=WHITE, width=6)

def art_gdp(x, y, w, h):
    top = y + 48
    base = top + 82
    for i, bh in enumerate([24, 38, 52, 72]):
        bx = x + 30 + i * 46
        d.rectangle([bx, base - bh, bx + 30, base], fill=(52, 120, 198))
    d.line([(x + 26, base), (x + 224, base)], fill=INK, width=3)
    d.line([(x + 36, base - 20), (x + 112, base - 40), (x + 196, base - 74)], fill=(220, 60, 40), width=5)
    d.polygon([(x + 196, base - 74), (x + 182, base - 72), (x + 189, base - 60)], fill=(220, 60, 40))
    T(x + w - 62, top - 4, "4.3%", F(FB, 38), fill=(28, 96, 170), anchor="ma")

PY3 = PY + PH + GAP
panel(MX, PY3, PW, 202, (240, 248, 232), "SILICON SAGA", (84, 140, 20),
      "Nvidia's boss returns, apologises", "Huang admits 'terrible mistakes' to staff.", art_chip)
panel(MX + PW + GAP, PY3, PW, 202, (253, 238, 236), "AMERICAS", (190, 70, 40),
      "Colombia hostages freed", "Police storm Cartagena market; all rescued.", art_rescue, badge="ALL SAFE")
panel(MX + 2 * (PW + GAP), PY3, PW, 202, (236, 246, 240), "ECONOMY", (30, 130, 90),
      "US growth revised up", "Stronger Q3 — inflation still elevated.", art_gdp, badge="4.3%")

# ================= ticker =================
TY = PY3 + 202 + 12
d.rectangle([0, TY, W, 1024], fill=(16, 21, 40))
T(20, TY + 8, "ALSO ON WEDNESDAY", F(FB, 17), fill=(255, 214, 90))
items = [
    "Landmine casualties hit 5-year high of 7,000 — Myanmar & Syria worst",
    "Bangladesh raises garment workers' minimum wage 36% after protests",
    "Ábrego García leaves the US for Spain, ending a 20-month legal case",
    "London Museum reopens inside a restored Victorian market hall",
    "US Army blasts Iowa munitions stockpile; lead-dust warning issued",
    "Denmark bars headscarves for prosecutors as neutrality debate grows",
]
colw = 320
for i, it in enumerate(items):
    cx = 20 + (i % 3) * (colw + 12)
    cy = TY + 34 + (i // 3) * 42
    lines = wrap(it, F(FR, 14), colw - 8)
    d.rectangle([cx, cy + 3, cx + 6, cy + 9], fill=(255, 214, 90))
    for ln in lines[:2]:
        T(cx + 12, cy, ln, F(FR, 14), fill=(215, 220, 235)); cy += 17

out = os.path.expanduser("~/workspace/makefun/news-image-20261125/entry/entry.png")
img.save(out, optimize=True)
print("saved", out, os.path.getsize(out), "bytes")
