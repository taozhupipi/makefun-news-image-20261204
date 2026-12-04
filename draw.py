#!/usr/bin/env python3
"""Draw entry.png for make.fun news-image-20261204: 8 verified Dec 4 2026 stories.
Written fresh in this session. Renders with PIL only; run once, main.ts copies it."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (16, 38, 63)
GOLD = (232, 185, 62)
INK = (24, 28, 34)
GREY = (96, 104, 116)
LINE = (217, 222, 230)
WHITE = (255, 255, 255)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# (tag, tag_color, headline, body, source)
STORIES = [
    ("USA · CHIPS", (31, 95, 168),
     "Trump breaks ground at TSMC's 5th Phoenix fab",
     "$265bn US chip bet; 21,000 jobs promised as the Arizona campus grows.",
     "AP"),
    ("USA · DEFENSE", (168, 35, 46),
     "Trump speaks at Reagan defence forum",
     "The president addresses the Reagan National Defense Forum in California.",
     "Reuters"),
    ("USA · JOBS", (14, 124, 123),
     "US jobs report out today",
     "November hiring seen slowing to about 90,000; jobless rate 4.1%.",
     "BLS / Reuters"),
    ("INDIA · RATES", (201, 106, 18),
     "India's central bank decides on rates",
     "RBI expected to lift the repo rate 25-50 bps as inflation tops 6%.",
     "Hindu BusinessLine"),
    ("CANADA · JOBS", (106, 79, 163),
     "Canada's November jobs out today",
     "Employment seen up 23,000; jobless rate expected at 6.6%.",
     "Statistics Canada"),
    ("USA · ECONOMY", (46, 125, 50),
     "US consumer mood: December reading",
     "Michigan sentiment seen near 52 as the holiday shopping season opens.",
     "Univ. of Michigan"),
    ("CHESS", (93, 64, 55),
     "World title match: Game 9 in Geneva",
     "Gukesh, trailing 2.5-4.5, has white against leader Sindarov.",
     "Chess.com"),
    ("SPORT", (69, 90, 100),
     "Pac-12 title game tonight in Boise",
     "No. 23 Boise State hosts San Diego State for the conference crown.",
     "Pac-12"),
]

img = Image.new("RGB", (W, H), WHITE)
d = ImageDraw.Draw(img)

# ---- header band ----
d.rectangle([0, 0, W, 148], fill=NAVY)
d.rectangle([0, 148, W, 152], fill=GOLD)
f_title = font(FB, 62)
f_sub = font(FB, 30)
d.text((28, 22), "4 DECEMBER 2026", font=f_title, fill=WHITE)
d.text((28, 96), "WORLD NEWS  ·  FRIDAY", font=f_sub, fill=GOLD)

# ---- story cards: 2 cols x 4 rows ----
MX, MY, GAP = 24, 168, 16
CW = (W - 2 * MX - GAP) // 2          # 480
CH = 196
ROWGAP = 12
f_tag = font(FB, 17)
f_head = font(FB, 25)
f_body = font(FR, 19)
f_src = font(FR, 15)

for i, (tag, color, head, body, src) in enumerate(STORIES):
    col, row = i % 2, i // 2
    x0 = MX + col * (CW + GAP)
    y0 = MY + row * (CH + ROWGAP)
    x1, y1 = x0 + CW, y0 + CH
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, outline=LINE, width=2, fill=WHITE)
    d.rounded_rectangle([x0, y0, x0 + 9, y1], radius=5, fill=color)
    px = x0 + 24
    # tag chip
    tw = d.textlength(tag, font=f_tag) + 18
    d.rounded_rectangle([px, y0 + 14, px + tw, y0 + 42], radius=6, fill=color)
    d.text((px + 9, y0 + 18), tag, font=f_tag, fill=WHITE)
    # headline, up to 2 lines
    hl = wrap(d, head, f_head, CW - 48)[:2]
    hy = y0 + 54
    for ln in hl:
        d.text((px, hy), ln, font=f_head, fill=INK)
        hy += 31
    # body, up to 2 lines
    bl = wrap(d, body, f_body, CW - 48)[:2]
    by = y0 + 54 + 31 * len(hl) + 6
    for ln in bl:
        d.text((px, by), ln, font=f_body, fill=(52, 58, 68))
        by += 25
    # source
    d.text((px, y1 - 28), "Source: " + src, font=f_src, fill=GREY)

# ---- footer ----
f_foot = font(FR, 15)
foot = "All events 4 December 2026  ·  Sources: AP, Reuters, BLS, Statistics Canada, RBI, Chess.com, Pac-12"
d.text((MX, H - 26), foot, font=f_foot, fill=GREY)

img.save("/home/hatch/workspace/make-fun/news-entry-20261204/entry.png")
print("saved entry.png")
