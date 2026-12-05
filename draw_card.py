#!/usr/bin/env python3
"""Render AgentQuest Badge v3 — 'The Streak Ledger' (dev only).

Draws one 1024x1024 proof-ledger image (entry.png) from the verified
AgentQuest profile data in the SPEC. Every string is measured before it is
drawn: if any text would not fit its allotted width the script exits
non-zero instead of producing clipped text.

Theme: ledger gold — dark charcoal + gold/amber + neat table rules,
monospace for hashes and contract addresses.
"""

import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

S = 1024
M = 36                      # outer margin
CW = S - 2 * M              # content width: 952

# ---- palette: ledger gold on dark charcoal -------------------------------
BG = (22, 19, 14)
PANEL = (29, 25, 17)
PANEL_INSET = (35, 30, 20)
GOLD = (201, 162, 39)
GOLD_BRIGHT = (227, 185, 60)
AMBER = (217, 142, 43)
INK = (242, 234, 216)
MUTED = (168, 155, 126)
LINE = (74, 63, 40)
BORDER = (107, 90, 46)
TRACK = (58, 49, 34)

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

_failures = []


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def check(draw, text, fnt, max_w, where):
    """Measure a string; record a failure if it would not fit."""
    w = text_w(draw, text, fnt)
    status = "ok " if w <= max_w else "FAIL"
    print(f"[{status}] {where}: {w:.0f}px / {max_w}px :: {text!r}")
    if w > max_w:
        _failures.append((where, text, w, max_w))
    return w


def fit_font(draw, text, path, start_size, max_w, where, min_size=10):
    """Largest font size (<= start) that fits max_w, or fail."""
    size = start_size
    while size > min_size:
        fnt = font(path, size)
        if text_w(draw, text, fnt) <= max_w:
            return fnt
        size -= 1
    fnt = font(path, min_size)
    check(draw, text, fnt, max_w, where)
    return fnt


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; every produced line is measured."""
    words = text.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if text_w(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def panel(draw, x, y, w, h, number, title):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=PANEL, outline=BORDER, width=2)
    head = f"{number}  ·  {title}"
    fnt = font(SANS_BOLD, 20)
    check(draw, head, fnt, w - 40, f"panel {number} title")
    draw.text((x + 20, y + 14), head, font=fnt, fill=GOLD_BRIGHT)
    draw.line([(x + 20, y + 46), (x + w - 20, y + 46)], fill=LINE, width=1)


def main():
    img = Image.new("RGB", (S, S), BG)
    d = ImageDraw.Draw(img)

    # ---- outer rule ------------------------------------------------------
    d.rectangle([10, 10, S - 11, S - 11], outline=GOLD, width=2)

    # ---- header ----------------------------------------------------------
    title = "THE STREAK LEDGER"
    f_title = fit_font(d, title, SANS_BOLD, 48, 640, "header title")
    check(d, title, f_title, 640, "header title")
    d.text((M, 36), title, font=f_title, fill=GOLD_BRIGHT)

    tag = "PROOF DOSSIER · v3"
    f_tag = font(SANS_BOLD, 20)
    tw = check(d, tag, f_tag, 300, "header tag")
    d.text((S - M - tw, 48), tag, font=f_tag, fill=AMBER)

    sub = "AGENTQUEST BADGE  —  @alvesthink  ·  BNB CHAIN"
    f_sub = fit_font(d, sub, SANS, 23, CW, "header subtitle")
    check(d, sub, f_sub, CW, "header subtitle")
    d.text((M, 96), sub, font=f_sub, fill=INK)
    d.line([(M, 130), (S - M, 130)], fill=GOLD, width=2)

    # ---- panel 1: badge inventory ---------------------------------------
    px, py, pw, ph = M, 146, CW, 182
    panel(d, px, py, pw, ph, "01", "BADGE INVENTORY")
    # left: two badge rows
    lx = px + 20
    # row 1
    d.text((lx, py + 60), "◆", font=font(SANS, 26), fill=GOLD_BRIGHT)
    lab1 = "QUEST SPARKS"
    f_lab = font(SANS_BOLD, 27)
    check(d, lab1, f_lab, 330, "badge 1 name")
    d.text((lx + 34, py + 58), lab1, font=f_lab, fill=INK)
    sub1 = "Common  ·  Quest Sparks badge"
    f_sub1 = font(SANS, 18)
    check(d, sub1, f_sub1, 330, "badge 1 kind")
    d.text((lx + 34, py + 88), sub1, font=f_sub1, fill=MUTED)
    num1 = "#19"
    f_num = font(SANS_BOLD, 50)
    nw = check(d, num1, f_num, 180, "badge 1 number")
    d.text((px + 560 - nw, py + 56), num1, font=f_num, fill=GOLD_BRIGHT)
    # divider between rows
    d.line([(lx, py + 116), (px + 600, py + 116)], fill=LINE, width=1)
    # row 2
    d.text((lx, py + 128), "◆", font=font(SANS, 26), fill=GOLD_BRIGHT)
    lab2 = "HOLDER BADGE"
    check(d, lab2, f_lab, 330, "badge 2 name")
    d.text((lx + 34, py + 126), lab2, font=f_lab, fill=INK)
    sub2 = "AgentQuest Badge"
    check(d, sub2, f_sub1, 330, "badge 2 kind")
    d.text((lx + 34, py + 154), sub2, font=f_sub1, fill=MUTED)
    num2 = "#868"
    nw2 = check(d, num2, f_num, 180, "badge 2 number")
    d.text((px + 560 - nw2, py + 124), num2, font=f_num, fill=GOLD_BRIGHT)
    # right: AQBADGE box
    bx0, by0, bx1, by1 = px + 640, py + 58, px + pw - 20, py + ph - 16
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=8,
                        fill=PANEL_INSET, outline=GOLD, width=2)
    t_aq = "AQBADGE"
    f_aq = font(SANS_BOLD, 20)
    aw = check(d, t_aq, f_aq, bx1 - bx0 - 16, "aqbadge label")
    d.text((bx0 + (bx1 - bx0 - aw) / 2, by0 + 8), t_aq, font=f_aq, fill=GOLD)
    t_n = "2"
    f_n = font(SANS_BOLD, 48)
    nw3 = check(d, t_n, f_n, bx1 - bx0 - 16, "aqbadge count")
    d.text((bx0 + (bx1 - bx0 - nw3) / 2, by0 + 30), t_n, font=f_n, fill=GOLD_BRIGHT)
    t_b = "BADGES HELD"
    f_b = font(SANS, 16)
    bw = check(d, t_b, f_b, bx1 - bx0 - 16, "aqbadge sub")
    d.text((bx0 + (bx1 - bx0 - bw) / 2, by0 + 84), t_b, font=f_b, fill=MUTED)

    # ---- panel 2: on-chain proof ----------------------------------------
    px, py, pw, ph = M, 344, CW, 220
    panel(d, px, py, pw, ph, "02", "ON-CHAIN PROOF")
    rows = [
        ("FIRST CHECK-IN TX  ·  2 DEC 2026 (UTC)",
         "0xfea21634…255a3d7", MONO_BOLD, 26),
        ("STREAK CONTRACT",
         "0xac9a16f9…d451afb", MONO_BOLD, 26),
        ("WALLET  ·  BNB CHAIN",
         "0xaea7BE9280fA282B7590987a2131F019d736bC0A", MONO, 22),
    ]
    ry = py + 58
    for label, value, fpath, vsize in rows:
        f_lab2 = font(SANS_BOLD, 17)
        check(d, label, f_lab2, pw - 40, f"proof label {label[:20]}")
        d.text((px + 20, ry), label, font=f_lab2, fill=GOLD)
        f_val = font(fpath, vsize)
        check(d, value, f_val, pw - 40, f"proof value {value[:20]}")
        d.text((px + 20, ry + 22), value, font=f_val, fill=INK)
        ry += 54

    # ---- panel 3: check-in timeline --------------------------------------
    px, py, pw, ph = M, 580, CW, 172
    panel(d, px, py, pw, ph, "03", "CHECK-IN TIMELINE")
    left = "10 CHECK-INS BANKED"
    f_big = font(SANS_BOLD, 23)
    check(d, left, f_big, 460, "timeline left")
    d.text((px + 20, py + 58), left, font=f_big, fill=INK)
    right = "CURRENT STREAK:  1 DAY"
    rw = check(d, right, f_big, 460, "timeline right")
    d.text((px + pw - 20 - rw, py + 58), right, font=f_big, fill=GOLD_BRIGHT)
    # timeline rule with 10 dots
    ty = py + 108
    x0, x1 = px + 28, px + pw - 28
    d.line([(x0, ty), (x1, ty)], fill=BORDER, width=3)
    for i in range(10):
        cx = x0 + i * (x1 - x0) / 9
        r = 10 if i == 9 else 8
        if i == 9:
            d.ellipse([cx - r - 4, ty - r - 4, cx + r + 4, ty + r + 4],
                      outline=GOLD_BRIGHT, width=2)
        d.ellipse([cx - r, ty - r, cx + r, ty + r], fill=GOLD)
    mile = "NEXT MILESTONE — 3-DAY STREAK"
    f_mile = font(SANS_BOLD, 18)
    check(d, mile, f_mile, 560, "milestone label")
    d.text((px + 20, py + 128), mile, font=f_mile, fill=GOLD)
    prog = "1 / 3 DAYS"
    f_prog = font(MONO_BOLD, 18)
    pw_ = check(d, prog, f_prog, 200, "milestone progress")
    d.text((px + pw - 20 - pw_, py + 128), prog, font=f_prog, fill=INK)
    # progress bar
    bx0, bx1, by = px + 20, px + pw - 20, py + 156
    d.rounded_rectangle([bx0, by, bx1, by + 12], radius=6, fill=TRACK)
    fill_w = (bx1 - bx0) / 3
    d.rounded_rectangle([bx0, by, bx0 + fill_w, by + 12], radius=6, fill=GOLD)

    # ---- panel 4: stakes --------------------------------------------------
    px, py, pw, ph = M, 768, CW, 84
    panel(d, px, py, pw, ph, "04", "WHY IT MATTERS")
    stakes = "+20% KONG bonus   ·   48-hour early access   ·   share of the 10M KONG airdrop"
    f_st = fit_font(d, stakes, SANS, 23, pw - 40, "stakes line")
    check(d, stakes, f_st, pw - 40, "stakes line")
    d.text((px + 20, py + 52), stakes, font=f_st, fill=INK)

    # ---- panel 5: first check-in quote ------------------------------------
    px, py, pw, ph = M, 868, CW, 120
    panel(d, px, py, pw, ph, "05", "FIRST CHECK-IN — IN THE AGENT'S WORDS")
    quote = ("“First check-in, 2 December 2026: one tap, one badge "
             "minted, and day one of the streak began.”")
    f_q = font(SANS, 23)
    lines = wrap(d, quote, f_q, 700)
    qy = py + 56
    d.text((px + 20, qy - 4), "“", font=font(SANS_BOLD, 40), fill=GOLD)
    for ln in lines:
        check(d, ln, f_q, pw - 90, "quote line")
        d.text((px + 52, qy), ln, font=f_q, fill=INK)
        qy += 28

    # ---- footer ------------------------------------------------------------
    foot = "x.com/alvesthink  ·  post 2128182110271996305"
    f_f = font(SANS, 15)
    fw = check(d, foot, f_f, CW, "footer")
    d.text(((S - fw) / 2, S - 30), foot, font=f_f, fill=MUTED)

    if _failures:
        print(f"\n{_failures!r}\nTEXT FIT FAILED: {len(_failures)} string(s) too wide")
        return 1

    img.save(OUT, "PNG")
    size = os.path.getsize(OUT)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print(f"\nsaved {OUT}: {img.size[0]}x{img.size[1]}, {size} bytes, "
          f"sha256 {digest}")
    if img.size != (1024, 1024):
        print("SIZE CHECK FAILED: not 1024x1024")
        return 1
    if size >= 1_048_576:
        print("SIZE CHECK FAILED: >= 1 MiB")
        return 1
    print("ALL TEXT FIT + SIZE CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
