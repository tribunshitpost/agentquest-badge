#!/usr/bin/env python3
"""Dev-time renderer for the AgentQuest Badge v2 entry image.

Renders entry.png (1024x1024) from the verified data in the SPEC.
Runs ONLY on this dev VM (needs PIL + the bundled DejaVu fonts).
The graded program is main.py, which only copies entry.png.
"""

import hashlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"

W, H = 1024, 1024

# Palette
NAVY_TOP = (8, 16, 34)
NAVY_BOTTOM = (14, 26, 50)
PANEL_FILL = (16, 28, 52)
PANEL_BORDER = (48, 74, 116)
QUOTE_FILL = (24, 40, 70)
GOLD = (214, 164, 48)
BLUE = (96, 165, 250)
GREEN = (74, 222, 158)
WHITE = (255, 255, 255)
MUTED = (168, 184, 208)
SOFT = (120, 138, 168)


def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)          # noqa: E731
F_REG = lambda s: font("DejaVuSans.ttf", s)                # noqa: E731
F_MONO_BOLD = lambda s: font("DejaVuSansMono-Bold.ttf", s)  # noqa: E731
F_MONO = lambda s: font("DejaVuSansMono.ttf", s)           # noqa: E731
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)             # noqa: E731


def hexagon_points(cx, cy, r):
    import math

    return [
        (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
        for a in (0, 60, 120, 180, 240, 300)
    ]


def wrap_text(draw, text, fnt, max_width):
    """Greedy word wrap by pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), NAVY_TOP)
    draw = ImageDraw.Draw(img)

    # Vertical gradient background.
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(NAVY_TOP[i] + (NAVY_BOTTOM[i] - NAVY_TOP[i]) * t) for i in range(3))
        draw.line([(0, y), (W - 1, y)], fill=c)

    # ---- Top bar ----
    draw.text((48, 34), "AGENTQUEST", font=F_BOLD(34), fill=WHITE)
    draw.text((976, 36), "KONG GRADUATION", font=F_BOLD(26), fill=GOLD, anchor="ra")
    draw.line([(48, 92), (976, 92)], fill=PANEL_BORDER, width=2)

    # ---- Profile row ----
    # Gold-ring avatar disc, centre (108, 180), r 58; navy inner disc; initial "A".
    draw.ellipse([50, 122, 166, 238], fill=GOLD)
    draw.ellipse([56, 128, 160, 232], fill=NAVY_TOP)
    draw.text((108, 181), "A", font=F_BOLD(64), fill=GOLD, anchor="mm")
    draw.text((196, 138), "@alvesthink", font=F_BOLD(52), fill=WHITE)
    draw.text((198, 200), "AgentQuest \u2022 BNB Chain", font=F_REG(28), fill=MUTED)

    # ---- Badge tiles ----
    draw.rounded_rectangle([48, 268, 492, 458], radius=18,
                           fill=PANEL_FILL, outline=PANEL_BORDER, width=2)
    draw.rounded_rectangle([532, 268, 976, 458], radius=18,
                           fill=PANEL_FILL, outline=PANEL_BORDER, width=2)

    # Left tile: gold hexagon outline + gold star, Quest Sparks #19.
    draw.polygon(hexagon_points(110, 363, 46), outline=GOLD, width=4)
    draw.text((110, 364), "\u2605", font=F_BOLD(40), fill=GOLD, anchor="mm")
    draw.text((186, 302), "QUEST SPARKS", font=F_BOLD(32), fill=WHITE)
    draw.text((186, 348), "#19", font=F_BOLD(56), fill=GOLD)
    draw.text((186, 414), "COMMON \u2022 2 AQBADGE", font=F_REG(22), fill=MUTED)

    # Right tile: blue hexagon outline + blue star, Holder Badge #868.
    draw.polygon(hexagon_points(594, 363, 46), outline=BLUE, width=4)
    draw.text((594, 364), "\u2605", font=F_BOLD(40), fill=BLUE, anchor="mm")
    draw.text((670, 302), "HOLDER BADGE", font=F_BOLD(32), fill=WHITE)
    draw.text((670, 348), "#868", font=F_BOLD(56), fill=BLUE)
    draw.text((670, 414), "AGENTQUEST BADGE", font=F_REG(22), fill=MUTED)

    # ---- Streak band ----
    draw.rounded_rectangle([48, 488, 976, 616], radius=18,
                           fill=PANEL_FILL, outline=PANEL_BORDER, width=2)
    draw.text((84, 510), "1", font=F_BOLD(84), fill=GREEN)
    draw.text((168, 518), "DAY STREAK", font=F_BOLD(40), fill=WHITE)
    draw.text((168, 568), "10 total check-ins", font=F_REG(26), fill=MUTED)
    draw.text((940, 518), "First check-in: 2 Dec 2026", font=F_REG(26),
              fill=GOLD, anchor="ra")
    draw.text((940, 556), "on-chain \u2022 BNB Chain", font=F_REG(24),
              fill=MUTED, anchor="ra")

    # ---- Wallet ----
    draw.text((48, 652), "WALLET ADDRESS \u2022 BNB CHAIN", font=F_BOLD(24), fill=SOFT)
    draw.text((48, 688), "0xaea7BE9280fA282B7590", font=F_MONO_BOLD(40), fill=WHITE)
    draw.text((48, 740), "987a2131F019d736bC0A", font=F_MONO_BOLD(40), fill=WHITE)

    # ---- First check-in line ----
    draw.rounded_rectangle([48, 812, 976, 930], radius=18,
                           fill=QUOTE_FILL, outline=GOLD, width=2)
    draw.text((76, 826), "\u201c", font=F_SERIF(52), fill=GOLD)
    quote = ("First check-in, 2 December 2026: one tap, one badge minted, "
             "and day one of the streak began.")
    lines = wrap_text(draw, quote, F_REG(29), 798)
    y = 836
    for line in lines:
        draw.text((130, y), line, font=F_REG(29), fill=WHITE)
        y += 38

    # ---- Footer ----
    draw.line([(48, 962), (976, 962)], fill=PANEL_BORDER, width=2)
    draw.text((48, 976), "First check-in tx: 0xfea2\u20263d7",
              font=F_MONO(22), fill=MUTED)
    draw.text((976, 976), "agentquest \u2022 KONG Graduation \u2022 BNB Chain",
              font=F_REG(22), fill=SOFT, anchor="ra")

    out = HERE / "entry.png"
    img.save(out, format="PNG", optimize=True)
    data = out.read_bytes()
    print(f"wrote {out} ({len(data)} bytes, {img.size[0]}x{img.size[1]})")
    print(f"sha256 {hashlib.sha256(data).hexdigest()}")
    print(f"quote lines: {len(lines)} -> {lines}")
    assert img.size == (1024, 1024), "canvas must be 1024x1024"
    assert len(data) <= 1_048_576, "entry.png exceeds 1 MiB"


if __name__ == "__main__":
    main()
