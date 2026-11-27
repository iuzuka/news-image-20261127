#!/usr/bin/env python3
"""Compose the 27 November 2026 newspaper front page (entry.png).

Fresh implementation for the news-image-20261127 bounty: PIL draws a
flat-design front page — masthead, Gulf lead story with a Strait of
Hormuz illustration, storm and tariffs panels, two disaster panels,
and a news ticker. All text is typeset programmatically; the
illustrations are stylised drawings, not photographs.

Run:  python3 draw_news27.py   -> writes entry.png (1024x1024, < 1 MiB)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
W, H = 1024, 1024
M = 18  # page margin

PAPER = (247, 242, 231)
NAVY = (24, 32, 58)
GOLD = (198, 158, 38)
RED = (172, 52, 40)
INK = (20, 20, 20)
GREY = (96, 96, 96)
WHITE = (255, 255, 255)
TEAL = (18, 74, 88)
SEA = (26, 98, 116)
SKY = (214, 226, 230)
ORANGE = (232, 116, 28)
YELLOW = (244, 196, 48)

SERIF = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
]
SERIF_BOLD = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
]
SERIF_ITALIC = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",
]
SANS = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]
SANS_BOLD = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]

_cache = {}


def font(paths, size):
    """First usable font from the candidate list, cached per size."""
    key = (tuple(paths), size)
    if key in _cache:
        return _cache[key]
    for path in paths:
        try:
            found = ImageFont.truetype(path, size)
            _cache[key] = found
            return found
        except (OSError, IOError):
            continue
    found = ImageFont.load_default()
    _cache[key] = found
    return found


def fit_size(paths, text, start, width, minimum=10):
    """Largest font size (<= start) at which text fits inside width."""
    size = start
    while size > minimum:
        f = font(paths, size)
        if f.getlength(text) <= width:
            return f
        size -= 1
    return font(paths, minimum)


def wrap(text, f, width):
    """Split text into lines that fit inside width at font f."""
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if f.getlength(trial) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def draw_lines(d, x, y, lines, f, fill, leading):
    """Draw wrapped lines; return the y just below the last line."""
    for line in lines:
        d.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def rule(d, x0, y, x1, width=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------------------
# Flat illustrations (stylised drawings, not photographs)
# ---------------------------------------------------------------------------

def draw_strait():
    """Tanker, naval mine and blast in the Strait of Hormuz."""
    iw, ih = 522, 230
    img = Image.new("RGB", (iw, ih), SKY)
    d = ImageDraw.Draw(img)
    # sun, low and hazy
    d.ellipse([430, 14, 496, 80], fill=(240, 214, 150))
    # distant shore
    d.polygon([(0, 118), (120, 96), (260, 116), (380, 100), (522, 114),
               (522, 132), (0, 132)], fill=(150, 168, 172))
    # sea
    d.rectangle([0, 132, 522, 230], fill=SEA)
    for yy, shade in ((150, (20, 84, 100)), (176, (22, 90, 108)),
                      (202, (24, 96, 114))):
        d.rectangle([0, yy, 522, yy + 3], fill=shade)
    # tanker: hull, deck, bridge, containers
    d.polygon([(28, 168), (330, 168), (318, 196), (40, 196)], fill=(32, 32, 36))
    d.rectangle([28, 158, 330, 168], fill=(52, 52, 56))
    d.rectangle([300, 128, 330, 158], fill=WHITE)
    d.rectangle([306, 134, 324, 142], fill=NAVY)
    d.rectangle([306, 146, 324, 154], fill=NAVY)
    for i, col in enumerate([(196, 62, 44), (38, 110, 132), (198, 158, 38),
                             (196, 62, 44), (38, 110, 132)]):
        d.rectangle([48 + i * 52, 136, 94 + i * 52, 158], fill=col)
    # naval mine, floating ahead of the tanker
    mx, my, mr = 408, 176, 26
    for ang in range(0, 360, 45):
        import math
        x1 = mx + int(mr * 0.9 * math.cos(math.radians(ang)))
        y1 = my + int(mr * 0.9 * math.sin(math.radians(ang)))
        x2 = mx + int((mr + 13) * math.cos(math.radians(ang)))
        y2 = my + int((mr + 13) * math.sin(math.radians(ang)))
        d.line([(x1, y1), (x2, y2)], fill=(20, 20, 20), width=5)
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(24, 24, 24))
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(70, 70, 70))
    # blast burst behind the mine
    import math
    bx, by = 452, 120
    pts = []
    for i in range(16):
        r = 46 if i % 2 == 0 else 20
        a = math.radians(i * 22.5 - 90)
        pts.append((bx + r * math.cos(a), by + r * math.sin(a)))
    d.polygon(pts, fill=ORANGE)
    d.polygon([(bx - 16, by - 6), (bx + 16, by - 6), (bx, by + 22)],
              fill=YELLOW)
    # smoke
    for cx, cy, cr in ((392, 96, 16), (410, 82, 20), (432, 70, 14)):
        d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(120, 122, 124))
    # caption bar
    d.rectangle([0, 208, 522, 230], fill=(16, 22, 40))
    cap = font(SANS_BOLD, 15)
    d.text((10, 212), "THE STRAIT OF HORMUZ — TANKERS HIT BY MINES",
           font=cap, fill=WHITE)
    return img


def draw_storm_icon(d, x, y, s=1.0):
    """Rain cloud with a lightning bolt."""
    d.ellipse([x, y + 12, x + 52, y + 40], fill=(70, 80, 96))
    d.ellipse([x + 26, y, x + 78, y + 34], fill=(84, 94, 112))
    d.ellipse([x + 52, y + 12, x + 104, y + 40], fill=(70, 80, 96))
    d.rectangle([x, y + 30, x + 104, y + 40], fill=(70, 80, 96))
    for rx in (x + 12, x + 38, x + 64, x + 90):
        d.line([(rx, y + 48), (rx - 6, y + 66)], fill=(96, 160, 200), width=4)
    d.polygon([(x + 46, y + 38), (x + 62, y + 38), (x + 52, y + 56),
               (x + 64, y + 56), (x + 42, y + 84), (x + 50, y + 60),
               (x + 40, y + 60)], fill=YELLOW)


def draw_tariff_icon(d, x, y):
    """A falling red arrow over a chart line."""
    d.line([(x + 8, y + 66), (x + 34, y + 44), (x + 58, y + 52),
            (x + 96, y + 12)], fill=NAVY, width=5)
    d.polygon([(x + 78, y + 8), (x + 100, y + 8), (x + 100, y + 30)],
              fill=RED)
    d.polygon([(x + 8, y + 66), (x + 20, y + 66), (x + 14, y + 80)],
              fill=RED)
    d.text((x + 62, y + 44), "%", font=font(SERIF_BOLD, 40), fill=RED)


def draw_flame_icon(d, x, y):
    """Stylised flame."""
    d.polygon([(x + 52, y + 4), (x + 78, y + 34), (x + 92, y + 58),
               (x + 84, y + 82), (x + 56, y + 92), (x + 26, y + 82),
               (x + 16, y + 56), (x + 34, y + 30)], fill=ORANGE)
    d.polygon([(x + 52, y + 34), (x + 68, y + 54), (x + 66, y + 76),
               (x + 46, y + 82), (x + 34, y + 68), (x + 40, y + 50)],
              fill=YELLOW)


def draw_wave_icon(d, x, y):
    """Flood water over a dark ridge (compact: ends ~58px below y)."""
    d.polygon([(x + 8, y + 30), (x + 40, y + 6), (x + 72, y + 30)],
              fill=(52, 52, 56))
    d.polygon([(x + 48, y + 30), (x + 76, y + 16), (x + 100, y + 30)],
              fill=(36, 36, 40))
    for wy in (34, 42, 50):
        d.arc([x + 2, y + wy - 8, x + 34, y + wy + 8], 0, 180,
              fill=(38, 110, 132), width=4)
        d.arc([x + 36, y + wy - 8, x + 68, y + wy + 8], 0, 180,
              fill=(38, 110, 132), width=4)
        d.arc([x + 70, y + wy - 8, x + 102, y + wy + 8], 0, 180,
              fill=(38, 110, 132), width=4)


# ---------------------------------------------------------------------------
# Page composition
# ---------------------------------------------------------------------------

def panel(d, x, y, w, h, kicker, headline, body, icon=None):
    """A story panel: kicker, headline, body, optional flat icon."""
    d.rectangle([x, y, x + w, y + h], outline=(150, 145, 130), width=2)
    d.rectangle([x, y, x + w, y + 30], fill=NAVY)
    d.text((x + 12, y + 5), kicker, font=font(SANS_BOLD, 17), fill=WHITE)
    ty = y + 42
    if icon == "storm":
        draw_storm_icon(d, x + w - 118, y + 40)
    elif icon == "tariff":
        draw_tariff_icon(d, x + w - 118, y + 40)
    elif icon == "flame":
        draw_flame_icon(d, x + w - 118, y + 38)
    elif icon == "wave":
        draw_wave_icon(d, x + w - 118, y + 32)
    text_w = w - 24 - (118 if icon else 0)
    hl = wrap(headline, font(SERIF_BOLD, 30), text_w)
    ty = draw_lines(d, x + 12, ty, hl, font(SERIF_BOLD, 30), INK, 35)
    rule(d, x + 12, ty + 4, x + w - 12, width=1, fill=GOLD)
    bl = wrap(body, font(SANS, 19), w - 24)
    draw_lines(d, x + 12, ty + 14, bl, font(SANS, 19), (40, 40, 40), 23)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # --- masthead ---
    title = "THE WORLD IN ONE PAGE"
    tf = fit_size(SERIF_BOLD, title, 62, W - 2 * M - 8)
    d.text(((W - tf.getlength(title)) / 2, 20), title, font=tf, fill=NAVY)
    rule(d, M, 96, W - M, width=2, fill=NAVY)
    df = font(SANS_BOLD, 19)
    d.text((M, 104), "FRIDAY 27 NOVEMBER 2026", font=df, fill=RED)
    right = "ONE IMAGE · THE DAY'S WORLD NEWS"
    d.text((W - M - df.getlength(right), 104), right, font=df, fill=NAVY)
    rule(d, M, 130, W - M, width=3, fill=GOLD)

    # --- lead story: the Gulf ---
    y = 142
    d.text((M, y), "THE GULF  ·  LEAD STORY", font=font(SANS_BOLD, 20),
           fill=RED)
    head = "MINES IN THE STRAIT"
    hf = font(SERIF_BOLD, 58)
    d.text((M, y + 26), head, font=hf, fill=INK)
    sub = "Tankers hit in Hormuz; Houthi missiles reach Saudi ports and Riyadh"
    d.text((M, y + 92), sub, font=font(SERIF_ITALIC, 24), fill=(60, 60, 60))
    strait = draw_strait().resize((500, 210), Image.LANCZOS)
    img.paste(strait, (M, y + 124))
    lead = (
        "A day after a drone attack in Kuwait killed two Italian "
        "technicians, the Gulf crisis widened. Iran's Revolutionary "
        "Guards said naval mines struck tankers in the Strait of "
        "Hormuz, two tankers exploding and burning off Oman. Houthi "
        "missiles hit Saudi ports and Riyadh, and a strike on the "
        "Jazan refinery killed one worker. Tehran denies any role "
        "in Kuwait."
    )
    lx = M + 500 + 16
    lw = W - M - lx
    ll = wrap(lead, font(SANS, 20), lw)
    draw_lines(d, lx, y + 124, ll, font(SANS, 20), (30, 30, 30), 25)

    # --- second row: storm + tariffs ---
    rule(d, M, 488, W - M, width=2, fill=INK)
    panel(d, M, 500, 482, 200, "UNITED STATES",
          "STORM DROWNS THANKSGIVING",
          "Heavy rain and flooding battered both US coasts on "
          "Thanksgiving. Macy's 100th parade was postponed and "
          "flights were disrupted into Friday.",
          icon="storm")
    panel(d, 524, 500, 482, 200, "TRADE",
          "TARIFFS FOR 14 NATIONS",
          "Washington proposed new tariffs on imports from 14 "
          "partners — China, the EU, Japan and India among them. "
          "Beijing threatened retaliation.",
          icon="tariff")

    # --- third row: disasters ---
    rule(d, M, 712, W - M, width=2, fill=INK)
    panel(d, M, 724, 482, 200, "EGYPT",
          "31 KILLED IN CAIRO TANKER FIRE",
          "A petrol tanker crashed and caught fire on a highway near "
          "Cairo, killing at least 31 people in one of the day's "
          "deadliest accidents.",
          icon="flame")
    panel(d, 524, 724, 482, 200, "INDONESIA",
          "MINE FLOOD KILLS 13",
          "At least 13 people died and more were trapped when "
          "floodwater swamped an unauthorised gold mine. Rescue "
          "teams were still searching.",
          icon="wave")

    # --- ticker ---
    rule(d, M, 928, W - M, width=2, fill=INK)
    d.rectangle([M, 934, W - M, 986], fill=NAVY)
    tick1 = ("ALSO TODAY  ·  Spain votes Sunday, Vox eyes power  ·  "
             "UK migration lowest since 1997  ·  Bangladesh workers "
             "clash over pay")
    tick2 = ("China tests a floating bridge off Taiwan  ·  Chess: "
             "Gukesh–Sindarov draw Game 3, 1½–1½  ·  Kim seeks more "
             "tactical nukes")
    tf2 = font(SANS, 16)
    d.text((M + 10, 940), tick1, font=tf2, fill=WHITE)
    d.text((M + 10, 962), tick2, font=tf2, fill=WHITE)

    # --- footer ---
    foot = ("Researched Friday 27 November 2026 from Reuters, AP, CNN and the Wall Street Journal. "
            "Illustrations are stylised drawings, not photographs.")
    ff = font(SANS, 14)
    d.text(((W - ff.getlength(foot)) / 2, 994), foot, font=ff, fill=GREY)

    out = BASE / "entry.png"
    img.save(out, optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    build()
