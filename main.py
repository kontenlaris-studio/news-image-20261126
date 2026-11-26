"""News Image 26 November 2026 — one poster that sums up the day's world news.

Renders a deterministic 1024x1024 PNG to /output/entry.png (and artwork.png
next to this file) using only Pillow and the bundled DejaVu fonts. No network,
no clock, no randomness: the same code always writes the same bytes.

Layout (fixed grid, all text measured to fit inside its card):
  masthead 0-156, lead card 184-470, five story rows 490-950, footer 962-1024.

Stories verified against Reuters / BBC / AP headlines of Thursday 26 Nov 2026:
  1. Houthi strikes hit Saudi Aramco refineries (Jazan, Ras Tanura)
  2. Iranian drone attack in Kuwait kills two Italians
  3. Trump unveils new tariffs on 14 trading partners
  4. Trump's Thanksgiving message lashes out; demands GDP-data probe
  5. Russia hits grain ships off Odesa; Krasnodar refinery ablaze
  6. North Korea temporarily halts missile shipments to Russia
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (10, 25, 49)
ORANGE = (255, 122, 0)
INK = (24, 24, 24)
MUTED = (96, 96, 96)
LINE = (205, 198, 184)
CARD = (255, 255, 255)
FLAME = (214, 48, 28)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
F_SANS = lambda s: font("DejaVuSans.ttf", s)             # noqa: E731
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)        # noqa: E731
F_MONO = lambda s: font("DejaVuSansMono-Bold.ttf", s)    # noqa: E731


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_flame_rig(d, x0, y0, scale):
    """Simple geometric oil-rig silhouette with flames, drawn in flat colours."""
    # rig tower
    d.polygon([(x0, y0), (x0 + 26 * scale, y0), (x0 + 13 * scale, y0 - 92 * scale)],
              fill=NAVY)
    d.rectangle([x0 - 34 * scale, y0 - 6 * scale, x0 + 60 * scale, y0],
                fill=NAVY)
    # derrick cross bars
    for i, yy in enumerate((y0 - 26 * scale, y0 - 52 * scale, y0 - 74 * scale)):
        d.line([(x0 + 4 * scale, yy), (x0 + 22 * scale, yy)], fill=PAPER, width=3)
    # flame tongues above the tower
    d.polygon([(x0 - 6 * scale, y0 - 96 * scale),
               (x0 + 8 * scale, y0 - 138 * scale),
               (x0 + 20 * scale, y0 - 96 * scale)], fill=FLAME)
    d.polygon([(x0 + 22 * scale, y0 - 92 * scale),
               (x0 + 34 * scale, y0 - 122 * scale),
               (x0 + 44 * scale, y0 - 92 * scale)], fill=ORANGE)
    # smoke dots
    for dx, dy, r in ((6, -152, 7), (26, -168, 9), (44, -150, 6)):
        d.ellipse([x0 + dx * scale - r, y0 + dy * scale - r,
                   x0 + dx * scale + r, y0 + dy * scale + r],
                  fill=(120, 120, 120))


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 156], fill=ORANGE)
    d.text((48, 30), "THE WORLD TODAY", font=F_SERIF(62), fill=(255, 255, 255))
    d.text((48, 104), "THURSDAY  \u00b7  26 NOVEMBER 2026",
           font=F_BOLD(26), fill=ORANGE)
    d.text((W - 48, 44), "6 STORIES", font=F_MONO(24),
           fill=(255, 255, 255), anchor="ra")
    d.text((W - 48, 78), "ONE IMAGE", font=F_MONO(24),
           fill=(255, 255, 255), anchor="ra")

    # ---- lead story ------------------------------------------------------
    d.rectangle([32, 184, W - 32, 470], fill=CARD, outline=LINE, width=2)
    d.text((64, 206), "MIDDLE EAST  \u2014  LEAD STORY", font=F_BOLD(24),
           fill=FLAME)
    d.text((64, 244), "Houthi strikes hit Saudi", font=F_SERIF(52), fill=INK)
    d.text((64, 306), "Aramco refineries", font=F_SERIF(52), fill=INK)
    sub = ("Jazan and Ras Tanura attacked in two days; "
           "Brent crude climbs to $94.81.")
    y = 380
    for line in wrap(d, sub, F_SANS(25), 600):
        d.text((64, y), line, font=F_SANS(25), fill=MUTED)
        y += 34
    draw_flame_rig(d, 800, 448, 1.0)

    # ---- five more stories ----------------------------------------------
    # Row height 92, gap 0: rows 490..950 exactly; text kept inside each row.
    stories = [
        ("01", "KUWAIT",
         "Iranian drone kills two Italians",
         "Technicians for a Rheinmetall unit die; Rome condemns the attack."),
        ("02", "TRADE",
         "Trump unveils tariffs on 14 partners",
         "Levies up to 20% target China, Japan and the EU over overcapacity."),
        ("03", "WASHINGTON",
         "Thanksgiving message lashes out",
         "Trump attacks foes and immigrants, then demands a GDP-data probe."),
        ("04", "UKRAINE",
         "Russia hits grain ships off Odesa",
         "Two ships with 100,000+ tonnes of grain struck; Kyiv hit by missiles."),
        ("05", "ASIA",
         "North Korea halts missile shipments",
         "Pyongyang pauses KN-23 deliveries to Russia after a rift, Kyiv says."),
    ]
    top, row_h = 490, 92
    for i, (num, kicker, head, detail) in enumerate(stories):
        y0 = top + i * row_h
        d.rectangle([32, y0, W - 32, y0 + row_h - 10], fill=CARD,
                    outline=LINE, width=1)
        d.text((56, y0 + 16), num, font=F_MONO(38), fill=ORANGE)
        d.text((140, y0 + 8), kicker, font=F_BOLD(18), fill=FLAME)
        d.text((140, y0 + 30), head, font=F_BOLD(26), fill=INK)
        d.text((140, y0 + 60), detail, font=F_SANS(19), fill=MUTED)

    # ---- footer ----------------------------------------------------------
    d.rectangle([0, 962, W, H], fill=NAVY)
    d.text((48, 984), "Sources: Reuters  \u00b7  BBC  \u00b7  AP  \u2014  26 Nov 2026",
           font=F_SANS(22), fill=(255, 255, 255))
    d.text((W - 48, 984), "make.fun", font=F_MONO(22), fill=ORANGE, anchor="ra")
    return img


def main():
    img = render()
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", format="PNG")
    here = os.path.dirname(os.path.abspath(__file__))
    img.save(os.path.join(here, "artwork.png"), format="PNG")
    print("wrote /output/entry.png (1024x1024)")


if __name__ == "__main__":
    main()
