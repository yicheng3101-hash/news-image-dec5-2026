#!/usr/bin/env python3
"""Draw one image summing up the world's news of 5 December 2026.

The program draws a newspaper front page, 1024 by 1024 pixels, with
Pillow, using only the standard library plus Pillow, and writes it to
/output/entry.png (or output/entry.png as a local fallback). It is
deterministic: the same bytes come out of every run, with no network
access and no randomness.

The day's stories, as first reported on Saturday 5 December 2026:
  - a US F-16 fighter jet goes down near the Strait of Hormuz and its
    pilot is rescued;
  - militants storm the Reko Diq mining site in Pakistan and take
    workers hostage;
  - former US national security adviser John Bolton is sentenced to
    six months in prison;
  - Donald Trump names Mike Waltz as the next White House press
    secretary;
  - a truck fire in a tunnel in Fujian, China, kills 26 people;
  - an explosion kills five people at a Russian nuclear centre;
  - a Russian attack on Kyiv kills two people;
  - the world's largest wildlife crossing opens in California;
  - world markets slide, with the Nasdaq down sharply.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
DATE_LINE = "SATURDAY, 5 DECEMBER 2026"
MASTHEAD = "THE WORLD IN ONE DAY"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (250, 244, 228)
INK = (20, 20, 20)
RED = (178, 34, 34)
NAVY = (24, 48, 96)
SKY = (135, 180, 220)
SEA = (32, 90, 140)
SAND = (214, 186, 140)
GREY = (110, 110, 110)
LIGHT = (238, 232, 216)


def font(path, size):
    """Load a font at a size, falling back to Pillow's default."""
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, font_obj, width):
    """Split text into lines that fit inside width pixels."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=font_obj) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_text_block(draw, x, y, width, text, font_obj, fill=INK, gap=6):
    """Draw wrapped text and return the y just below it."""
    for line in wrap(draw, text, font_obj, width):
        draw.text((x, y), line, font=font_obj, fill=fill)
        y += font_obj.size + gap
    return y


def headline(draw, x, y, width, text, size=44):
    """Draw a bold serif headline and return the y below it."""
    head_font = font(SERIF, size)
    return draw_text_block(draw, x, y, width, text, head_font, gap=2)


def draw_jet_scene(draw, x, y, w, h):
    """Draw the lead picture: a jet over the sea at the Strait."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY, outline=INK, width=3)
    sun_x, sun_y = x + w - 90, y + 60
    draw.ellipse([sun_x - 42, sun_y - 42, sun_x + 42, sun_y + 42],
                 fill=(255, 214, 120), outline=INK, width=2)
    sea_y = y + int(h * 0.62)
    draw.rectangle([x, sea_y, x + w, y + h], fill=SEA)
    for i in range(5):
        wx = x + 40 + i * 170
        draw.arc([wx, sea_y + 18, wx + 90, sea_y + 46],
                 start=200, end=340, fill=(255, 255, 255), width=4)
    # A simple fighter jet, nose to the right, banking down.
    cx, cy = x + w // 2 - 60, y + int(h * 0.38)
    body = [(cx - 150, cy), (cx - 60, cy - 26), (cx + 110, cy - 8),
            (cx + 170, cy), (cx + 110, cy + 8), (cx - 60, cy + 26)]
    draw.polygon(body, fill=(90, 96, 104), outline=INK, width=2)
    draw.polygon([(cx - 40, cy - 22), (cx + 30, cy - 70),
                  (cx + 60, cy - 22)], fill=(70, 76, 84), outline=INK, width=2)
    draw.polygon([(cx - 40, cy + 22), (cx + 30, cy + 70),
                  (cx + 60, cy + 22)], fill=(70, 76, 84), outline=INK, width=2)
    draw.polygon([(cx + 130, cy - 6), (cx + 175, cy - 26),
                  (cx + 175, cy + 2), (cx + 130, cy + 6)],
                 fill=(70, 76, 84), outline=INK, width=2)
    # Smoke trail behind the jet.
    for i, r in enumerate((10, 16, 22, 28)):
        sx = cx - 170 - i * 34
        draw.ellipse([sx - r, cy - r, sx + r, cy + r],
                     fill=(220, 220, 220), outline=GREY, width=2)
    # A small rescue boat on the sea.
    bx, by = x + 90, sea_y + 52
    draw.polygon([(bx, by), (bx + 110, by), (bx + 92, by + 26),
                  (bx + 18, by + 26)], fill=(200, 60, 40), outline=INK, width=2)
    draw.rectangle([bx + 48, by - 26, bx + 56, by], fill=INK)
    draw.text((x + 14, y + h - 34), "A US F-16 goes down near the Strait of Hormuz.",
              font=font(SANS, 22), fill=(255, 255, 255))


def draw_mine_scene(draw, x, y, w, h):
    """Draw a small panel: a mine in desert hills at dusk."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 190, 130), outline=INK, width=2)
    draw.polygon([(x, y + h), (x + w * 0.3, y + h * 0.35),
                  (x + w * 0.62, y + h)], fill=(176, 128, 84), outline=INK, width=2)
    draw.polygon([(x + w * 0.45, y + h), (x + w * 0.75, y + h * 0.25),
                  (x + w, y + h)], fill=(150, 104, 66), outline=INK, width=2)
    draw.rectangle([x + w * 0.62, y + h * 0.55, x + w * 0.78, y + h * 0.82],
                   fill=(90, 80, 70), outline=INK, width=2)
    draw.ellipse([x + w - 52, y + 18, x + w - 12, y + 58],
                 fill=(255, 214, 120), outline=INK, width=2)


def draw_bridge_scene(draw, x, y, w, h):
    """Draw a small panel: a green wildlife bridge over a road."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY, outline=INK, width=2)
    draw.rectangle([x, y + int(h * 0.68), x + w, y + h],
                   fill=(80, 80, 80), outline=INK, width=2)
    for i in range(4):
        lx = x + 30 + i * 70
        draw.line([lx, y + int(h * 0.68), lx, y + h], fill=(255, 255, 255), width=3)
    draw.arc([x - 20, y + int(h * 0.18), x + w + 20, y + int(h * 0.95)],
             start=180, end=360, fill=(46, 120, 60), width=34)
    draw.ellipse([x + w // 2 - 14, y + int(h * 0.30) - 10,
                  x + w // 2 + 14, y + int(h * 0.30) + 10],
                 fill=(120, 80, 50), outline=INK, width=2)


def story(draw, x, y, width, kicker, head, body, size=34):
    """Draw one story: kicker, headline, body. Return the y below it."""
    draw.text((x, y), kicker, font=font(SANS_BOLD, 20), fill=RED)
    y += 30
    y = headline(draw, x, y, width, head, size=size)
    y = draw_text_block(draw, x, y + 4, width, body, font(SERIF_PLAIN, 21))
    return y


def draw_front_page():
    """Compose the whole front page and return the image."""
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)
    margin = 40
    # Masthead.
    draw.text((WIDTH // 2, 28), MASTHEAD, font=font(SERIF, 62),
              fill=INK, anchor="ma")
    draw.text((WIDTH // 2, 108), DATE_LINE, font=font(SANS_BOLD, 30),
              fill=RED, anchor="ma")
    draw.text((WIDTH // 2, 148), "THE WORLD'S NEWS IN ONE IMAGE",
              font=font(SANS, 24), fill=GREY, anchor="ma")
    draw.line([margin, 182, WIDTH - margin, 182], fill=INK, width=4)
    draw.line([margin, 190, WIDTH - margin, 190], fill=INK, width=2)

    # Lead story and picture.
    y = headline(draw, margin, 208, WIDTH - 2 * margin,
                 "F-16 DOWN IN THE STRAIT OF HORMUZ", size=52)
    y = draw_text_block(draw, margin, y + 2, WIDTH - 2 * margin,
                        "Pilot rescued after jet goes down near Iran",
                        font(SERIF_PLAIN, 26), fill=GREY)
    draw_jet_scene(draw, margin, y + 8, WIDTH - 2 * margin, 190)
    y += 208
    y = draw_text_block(
        draw, margin, y, WIDTH - 2 * margin,
        "A United States F-16 fighter jet went down near the Strait of "
        "Hormuz on Friday. The pilot ejected near Oman and was rescued.",
        font(SERIF_PLAIN, 22))

    # Two columns of shorter stories.
    col_w = (WIDTH - 2 * margin - 30) // 2
    left_x = margin
    right_x = margin + col_w + 30
    draw.line([margin, y + 8, WIDTH - margin, y + 8], fill=INK, width=2)
    top = y + 24
    ly = story(draw, left_x, top, col_w, "PAKISTAN",
               "Hostages seized at Reko Diq mine",
               "Militants stormed the Reko Diq mining site in Balochistan "
               "early on Saturday and took more than 20 workers hostage.",
               size=28)
    ry = story(draw, right_x, top, col_w, "WASHINGTON",
               "Bolton jailed; Waltz named press secretary",
               "John Bolton was sentenced to six months in prison. "
               "President Trump named Mike Waltz as press secretary.",
               size=28)

    # Bottom strip: the rest of the day, in brief.
    strip_y = max(ly, ry) + 16
    draw.line([margin, strip_y, WIDTH - margin, strip_y], fill=INK, width=2)
    draw.text((margin, strip_y + 12), "ALSO ON 5 DECEMBER",
              font=font(SANS_BOLD, 22), fill=RED)
    briefs = [
        "CHINA: Truck fire in a Fujian tunnel kills 26.  RUSSIA: Blast at a nuclear centre kills five.",
        "UKRAINE: Russian attack on Kyiv kills two.  CALIFORNIA: World's largest wildlife crossing opens.",
        "MARKETS: Shares slide; Nasdaq down sharply.",
    ]
    by = strip_y + 44
    for brief in briefs:
        by = draw_text_block(draw, margin, by, WIDTH - 2 * margin,
                             "\u2022  " + brief, font(SANS, 20), gap=2)
    # Footer: the date, repeated, so the day is unmistakable.
    draw.line([margin, HEIGHT - 52, WIDTH - margin, HEIGHT - 52],
              fill=INK, width=2)
    draw.text((WIDTH // 2, HEIGHT - 44), DATE_LINE + "  \u00b7  THE WORLD IN ONE DAY",
              font=font(SANS_BOLD, 20), fill=INK, anchor="ma")
    return img


def main():
    """Draw the front page and write it to the output path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    image = draw_front_page()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    image.save(path, format="PNG")
    print("wrote", path, image.size, os.path.getsize(path), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
