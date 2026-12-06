#!/usr/bin/env python3
"""
make.fun bounty: "Sum up 6 December's world news in one image"
Deterministic 1024x1024 PNG front page for 6 December 2026.

- No network access. No randomness. No current time.
- Only Pillow + stdlib. All text is fixed in this file.
- Run:  python3 main.py
- Writes: output.png  (1024x1024, <= 1 MiB)
- Run it twice and the bytes are identical.
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.png")

BLACK = (16, 16, 16)
RED = (196, 18, 48)
WHITE = (255, 255, 255)
PAPER = (255, 255, 255)
LIGHT = (243, 243, 240)
GREY = (88, 88, 88)
MID = (210, 210, 205)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, fill, leading):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer border
    d.rectangle([0, 0, W - 1, H - 1], outline=BLACK, width=8)

    # ---- Header: black bar ----
    d.rectangle([8, 8, 1016, 148], fill=BLACK)
    f_title = font(SERIF_B, 66)
    f_date = font(SANS_B, 23)
    title = "WORLD NEWS"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 24), title, font=f_title, fill=WHITE)
    date = "SUNDAY  •  6 DECEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 100), date, font=f_date, fill=WHITE)
    # Red rule under header
    d.rectangle([8, 148, 1016, 156], fill=RED)

    # ---- 01 Lead story ----
    x = 48
    y = 172
    d.text((x, y), "01  —  PAKISTAN  •  LEAD STORY", font=font(SANS_B, 19), fill=RED)
    y = 200
    y = text_block(d, x, y,
                   "Eight hostages killed in attack on Reko Diq mine",
                   font(SERIF_B, 36), 928, BLACK, 44)
    y += 4
    text_block(d, x, y,
               "Militants stormed the copper-gold mine in Balochistan; the army ended the siege, but eight hostages died.",
               font(SANS, 21), 928, GREY, 27)
    d.line([48, 354, 976, 354], fill=MID, width=2)

    # ---- 02-05: two-column grid ----
    stories = [
        ("02  —  UNITED STATES",
         "Nidal Hasan executed by firing squad in Texas",
         "First US military execution since 1961, at Fort Hood."),
        ("03  —  STRAIT OF HORMUZ",
         "Five tankers on fire; US F-16 down near Hormuz",
         "Iran reports the fires; the jet went down near the strait."),
        ("04  —  GAZA",
         "Israel says it killed Hamas military chief in Gaza",
         "Israel announces the killing of the group's military chief."),
        ("05  —  UKRAINE",
         "Twelve dead in Russian attacks; Kaniv dam targeted",
         "CIA: Putin unlikely to seek Ukraine peace before spring 2027."),
    ]
    cols = [48, 528]
    rows = [370, 526]
    for i, (kicker, head, summ) in enumerate(stories):
        cx = cols[i % 2]
        cy = rows[i // 2]
        d.text((cx, cy), kicker, font=font(SANS_B, 17), fill=RED)
        ny = text_block(d, cx, cy + 28, head, font(SERIF_B, 26), 448, BLACK, 33)
        text_block(d, cx, ny + 4, summ, font(SANS, 19), 448, GREY, 25)
        if i % 2 == 0:
            d.line([512, cy + 4, 512, cy + 148], fill=MID, width=2)
    d.line([48, 694, 976, 694], fill=MID, width=2)

    # ---- 06: full-width technology story ----
    y = 710
    d.text((48, y), "06  —  TECHNOLOGY", font=font(SANS_B, 17), fill=RED)
    y = text_block(d, 48, y + 28,
                   "OpenAI and Anthropic warn of encryption flaws found by AI",
                   font(SERIF_B, 25), 928, BLACK, 32)
    text_block(d, 48, y + 4,
               "AI models found flaws in internet encryption, the two labs warn.",
               font(SANS, 19), 928, GREY, 25)
    d.line([48, 812, 976, 812], fill=MID, width=2)

    # ---- Also today ----
    d.rectangle([32, 826, 992, 940], fill=LIGHT, outline=BLACK, width=2)
    d.text((48, 838), "ALSO TODAY", font=font(SANS_B, 20), fill=BLACK)
    left = [
        "Schumer to retire in 2028",
        "Gaia maps 2 billion stars",
        "Papua death toll rises to 62",
    ]
    right = [
        "Surfer killed by shark in NSW",
        "Under-16 social ban: 1.5m accounts",
    ]
    ly = 862
    for item in left:
        d.text((48, ly), "•  " + item, font=font(SANS, 19), fill=BLACK)
        ly += 24
    ry = 862
    for item in right:
        d.text((528, ry), "•  " + item, font=font(SANS, 19), fill=BLACK)
        ry += 24

    # ---- Footer: black bar ----
    d.rectangle([8, 950, 1016, 1016], fill=BLACK)
    f_foot = font(SANS_B, 22)
    foot = "6 DEC 2026  •  WORLD IN ONE IMAGE  •  10 STORIES, ONE PAGE"
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, 974), foot, font=f_foot, fill=WHITE)

    # Deterministic save: no metadata, fixed compression.
    img.save(OUT, format="PNG", optimize=True)
    data = open(OUT, "rb").read()
    print(f"Wrote {OUT}")
    print(f"Size: {len(data)} bytes ({len(data) / 1024:.1f} KiB)")
    print(f"Dimensions: {img.size[0]}x{img.size[1]}")
    print(f"SHA-256: {hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
