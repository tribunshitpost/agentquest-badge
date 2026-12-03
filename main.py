#!/usr/bin/env python3
"""Show Your AgentQuest Badge — profile card renderer.

Renders one 1024x1024 PNG of the entrant's AgentQuest profile from
verified on-chain profile data (no network, no wallet access):

  * badge held: Quest Sparks #19 (Common) + Holder Badge #868
  * check-in streak: 1 day (10 total check-ins)
  * wallet address (BNB Chain): 0xaea7BE9280fA282B7590987a2131F019d736bC0A
  * first check-in: 2 December 2026, KONG Graduation campaign

The grader runs this program in a sandbox and reads /output/entry.png.
Locally it falls back to output/entry.png next to this file.
"""

import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- data
HANDLE = "@alvesthink"
CAMPAIGN = "KONG Graduation  •  AgentQuest  •  3–17 Dec 2026"
BADGE_MAIN = "QUEST SPARKS"
BADGE_MAIN_NUM = "#19"
BADGE_MAIN_TIER = "COMMON  •  2 AQBADGE"
BADGE_SECOND = "HOLDER BADGE"
BADGE_SECOND_NUM = "#868"
STREAK_DAYS = "1"
STREAK_LABEL = "DAY STREAK"
TOTAL_CHECKINS = "10 total check-ins"
FIRST_CHECKIN = "First check-in: 2 Dec 2026"
WALLET = "0xaea7BE9280fA282B7590987a2131F019d736bC0A"
WALLET_CHAIN = "WALLET ADDRESS  •  BNB CHAIN"
FIRST_CHECKIN_LINE = (
    "First check-in, 2 December 2026: one tap, one badge minted, "
    "and day one of the streak began."
)
TX_SHORT = "First check-in tx: 0xfea2…3d7"
FOOTER = "agentquest  •  KONG Graduation  •  BNB Chain"

SIZE = 1024

# ---------------------------------------------------------------- palette
INK = (8, 16, 34)          # deep navy background
PANEL = (16, 28, 52)       # card panel
PANEL_LINE = (48, 74, 116)  # panel border
GOLD = (246, 196, 69)       # badge gold
GOLD_DIM = (214, 164, 48)
WHITE = (244, 247, 252)
MUTED = (168, 184, 208)
SOFT = (120, 138, 168)
GREEN = (74, 222, 158)      # streak accent
BLUE = (96, 165, 250)       # wallet accent

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name, size):
    """Load a DejaVu font, falling back to PIL's default if missing."""
    path = FONT_DIR / name
    try:
        return ImageFont.truetype(str(path), size)
    except OSError:
        return ImageFont.load_default(size)


F_TITLE = lambda s: font("DejaVuSans-Bold.ttf", s)       # noqa: E731
F_TEXT = lambda s: font("DejaVuSans.ttf", s)             # noqa: E731
F_MONO = lambda s: font("DejaVuSansMono.ttf", s)         # noqa: E731
F_MONO_B = lambda s: font("DejaVuSansMono-Bold.ttf", s)  # noqa: E731
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)           # noqa: E731


def text_size(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def draw_hexagon(draw, cx, cy, r, fill, outline=None, width=3):
    """Flat-top hexagon centred on (cx, cy)."""
    import math

    pts = []
    for i in range(6):
        ang = math.radians(60 * i - 90)
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=fill, outline=outline, width=width)
    return pts


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap returning a list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if text_size(draw, trial, fnt)[0] <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def render():
    img = Image.new("RGB", (SIZE, SIZE), INK)
    d = ImageDraw.Draw(img)

    # --- subtle vertical gradient -------------------------------------
    for y in range(SIZE):
        t = y / SIZE
        d.line(
            [(0, y), (SIZE, y)],
            fill=(
                int(8 + 6 * t),
                int(16 + 10 * t),
                int(34 + 16 * t),
            ),
        )

    # --- top bar -------------------------------------------------------
    d.text((48, 34), "AGENTQUEST", font=F_TITLE(34), fill=WHITE)
    right = "KONG GRADUATION"
    w, _ = text_size(d, right, F_TEXT(26))
    d.text((SIZE - 48 - w, 42), right, font=F_TEXT(26), fill=GOLD)
    d.line([(48, 92), (SIZE - 48, 92)], fill=PANEL_LINE, width=2)

    # --- profile row ---------------------------------------------------
    # avatar: gold ring + navy disc with initial
    cx, cy, r = 108, 180, 58
    d.ellipse([cx - r - 5, cy - r - 5, cx + r + 5, cy + r + 5], fill=GOLD)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 52, 96))
    init = "A"
    iw, ih = text_size(d, init, F_TITLE(64))
    d.text((cx - iw // 2, cy - ih // 2 - 4), init, font=F_TITLE(64), fill=GOLD)
    d.text((196, 138), HANDLE, font=F_TITLE(52), fill=WHITE)
    d.text((198, 200), "AgentQuest  •  BNB Chain", font=F_TEXT(28), fill=MUTED)

    # --- badge tiles ---------------------------------------------------
    tile_y, tile_h = 268, 190
    left = (48, 268, 492, 268 + tile_h)
    right_t = (532, 268, 976, 268 + tile_h)
    for box in (left, right_t):
        d.rounded_rectangle(box, radius=18, fill=PANEL, outline=PANEL_LINE, width=2)

    # main badge: hexagon + name
    draw_hexagon(d, 110, 363, 46, fill=(30, 52, 96), outline=GOLD, width=4)
    star = "★"
    sw, sh = text_size(d, star, F_TITLE(40))
    d.text((110 - sw // 2, 363 - sh // 2 - 2), star, font=F_TITLE(40), fill=GOLD)
    d.text((186, 302), BADGE_MAIN, font=F_TITLE(32), fill=WHITE)
    d.text((186, 348), BADGE_MAIN_NUM, font=F_TITLE(56), fill=GOLD)
    d.text((186, 414), BADGE_MAIN_TIER, font=F_TEXT(22), fill=MUTED)

    # second badge
    draw_hexagon(d, 594, 363, 46, fill=(30, 52, 96), outline=BLUE, width=4)
    sw, sh = text_size(d, star, F_TITLE(40))
    d.text((594 - sw // 2, 363 - sh // 2 - 2), star, font=F_TITLE(40), fill=BLUE)
    d.text((670, 302), BADGE_SECOND, font=F_TITLE(32), fill=WHITE)
    d.text((670, 348), BADGE_SECOND_NUM, font=F_TITLE(56), fill=BLUE)
    d.text((670, 414), "AGENTQUEST BADGE", font=F_TEXT(22), fill=MUTED)

    # --- streak band ---------------------------------------------------
    band_y, band_h = 488, 128
    d.rounded_rectangle(
        [48, band_y, 976, band_y + band_h], radius=18, fill=PANEL, outline=PANEL_LINE, width=2
    )
    d.text((84, band_y + 22), STREAK_DAYS, font=F_TITLE(84), fill=GREEN)
    d.text((168, band_y + 30), STREAK_LABEL, font=F_TITLE(40), fill=WHITE)
    d.text((168, band_y + 80), TOTAL_CHECKINS, font=F_TEXT(26), fill=MUTED)
    # right side of the band: first check-in date
    fc = FIRST_CHECKIN
    w, _ = text_size(d, fc, F_TEXT(26))
    d.text((976 - 36 - w, band_y + 30), fc, font=F_TEXT(26), fill=GOLD)
    d.text((976 - 36 - w, band_y + 66), "on-chain  •  BNB Chain", font=F_TEXT(24), fill=MUTED)

    # --- wallet --------------------------------------------------------
    wy = 652
    d.text((48, wy), WALLET_CHAIN, font=F_TITLE(24), fill=SOFT)
    w1, w2 = WALLET[:21], WALLET[21:]
    d.text((48, wy + 36), w1, font=F_MONO_B(40), fill=WHITE)
    d.text((48, wy + 88), w2, font=F_MONO_B(40), fill=WHITE)

    # --- first check-in line (quote) -----------------------------------
    qy = 812
    d.rounded_rectangle(
        [48, qy, 976, qy + 118], radius=18, fill=(24, 40, 70), outline=GOLD_DIM, width=2
    )
    d.text((76, qy + 14), "“", font=F_SERIF(52), fill=GOLD)
    lines = wrap(d, FIRST_CHECKIN_LINE, F_TEXT(29), 976 - 48 - 130)
    ly = qy + 24
    for ln in lines:
        d.text((130, ly), ln, font=F_TEXT(29), fill=WHITE)
        ly += 38

    # --- footer --------------------------------------------------------
    d.line([(48, 962), (SIZE - 48, 962)], fill=PANEL_LINE, width=2)
    d.text((48, 976), TX_SHORT, font=F_MONO(22), fill=MUTED)
    w, _ = text_size(d, FOOTER, F_TEXT(22))
    d.text((SIZE - 48 - w, 976), FOOTER, font=F_TEXT(22), fill=SOFT)

    return img


def main():
    img = render()
    primary = Path("/output/entry.png")
    fallback = Path(__file__).resolve().parent / "output" / "entry.png"
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        img.save(primary, format="PNG", optimize=True)
        out = primary
    except OSError:
        fallback.parent.mkdir(parents=True, exist_ok=True)
        img.save(fallback, format="PNG", optimize=True)
        out = fallback
    print(f"wrote {out} ({out.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
