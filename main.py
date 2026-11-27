#!/usr/bin/env python3
"""Render 26 November 2026's world news as one 1024x1024 front-page image.

Reads news.json next to this script and writes entry.png to
$MAKEFUN_OUTPUT_DIR (default /output). Deterministic: fixed geometry,
fixed fonts, no clock, no randomness, no network.

Editorial concept — POSTCARDS FROM THE DAY: the day as 40 postcards
filed from around the world. Cream postcard paper, dark ink, red
postmark accent, stamp-perforation dividers. Every story card carries
a "postmark" line (PLACE - 26 NOV 2026 - OFFICIAL/REPORTED/CLAIM).
NOT map-first (23 Nov), NOT wire-feed timeline-first (24 Nov), NOT
ledger broadsheet (25 Nov). The density components are all present:
masthead spec strip, region chips, numbers band, 13 illustrated
stories, exact-time UTC timeline ("POSTMARKED"), locator map with 13
numbered pins, compact register grouped by region, red-bordered DATE
CHECK, full source footer.

The 40 stories and every fact are the verified ones in news.json /
verification.md (deduped pool, 10 genuinely independent ranking
passes). If Pillow cannot be imported, the bundled entry.png is
copied to the output path instead.
"""

import json
import math
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUTPUT = os.path.join(OUT_DIR, "entry.png")

W, H = 1024, 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952 content width

PAPER = (247, 242, 231)      # postcard cream
INK = (26, 26, 26)
MUTED = (96, 92, 84)
RED = (179, 38, 30)          # postmark red
RULE = (26, 26, 26)
CARD = (255, 253, 247)
CARD_LINE = (205, 196, 178)
TILE = (238, 231, 214)
SEA = (214, 224, 228)
LAND = (196, 186, 164)
LAND_LINE = (160, 148, 124)
TEAL = (13, 110, 110)
BLUE = (30, 80, 140)
AMBER = (178, 110, 10)
PANEL_DARK = (28, 38, 52)
PLUM = (74, 44, 78)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

LABEL_COLOR = {"OFFICIAL": BLUE, "REPORTED": TEAL, "CLAIM": AMBER}

# --- simplified continent outlines in (lon, lat) ---
NORTH_AMERICA = [(-168, 66), (-150, 70), (-130, 71), (-110, 72), (-95, 72),
                 (-85, 70), (-80, 73), (-70, 62), (-60, 55), (-55, 47),
                 (-65, 44), (-70, 41), (-75, 35), (-80, 32), (-84, 30),
                 (-90, 21), (-87, 13), (-83, 9), (-79, 8), (-86, 12),
                 (-92, 15), (-97, 20), (-105, 23), (-114, 29), (-120, 34),
                 (-124, 42), (-124, 48), (-130, 54), (-140, 60),
                 (-155, 58), (-165, 60)]
GREENLAND = [(-45, 60), (-35, 66), (-25, 70), (-20, 74), (-30, 80),
             (-45, 80), (-55, 76), (-58, 70), (-52, 64)]
SOUTH_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-79, -9), (-75, -15),
                 (-70, -20), (-70, -30), (-72, -38), (-73, -48),
                 (-68, -54), (-65, -45), (-60, -35), (-52, -32),
                 (-44, -23), (-39, -15), (-35, -8), (-38, -4), (-45, -2),
                 (-50, 0), (-54, 5), (-60, 8), (-68, 11), (-75, 10)]
AFRICA = [(-6, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
          (40, 18), (43, 12), (48, 11), (51, 10), (45, 2), (41, -5),
          (39, -13), (35, -20), (32, -28), (27, -34), (20, -35),
          (15, -28), (12, -18), (9, -1), (9, 4), (-8, 5), (-13, 8),
          (-17, 15), (-17, 22), (-15, 28), (-10, 31)]
EUROPE = [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (2, 51), (5, 53),
          (8, 57), (10, 59), (18, 56), (21, 55), (24, 59), (28, 60),
          (30, 62), (30, 66), (35, 66), (40, 68), (42, 66), (45, 60),
          (40, 55), (35, 50), (30, 46), (28, 44), (23, 40), (19, 42),
          (15, 44), (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37),
          (-6, 36), (-9, 38)]
ASIA = [(30, 62), (40, 68), (55, 68), (68, 73), (80, 73), (95, 76),
        (110, 76), (125, 72), (140, 72), (155, 70), (165, 69), (175, 66),
        (178, 64), (170, 60), (162, 56), (158, 52), (150, 59), (142, 54),
        (140, 45), (135, 42), (130, 40), (127, 38), (122, 37), (120, 32),
        (115, 28), (110, 21), (108, 18), (105, 10), (100, 8), (97, 12),
        (94, 17), (91, 22), (88, 22), (85, 19), (80, 13), (77, 8),
        (75, 12), (72, 20), (68, 23), (62, 25), (57, 26), (54, 27),
        (50, 29), (48, 30), (44, 29), (40, 32), (36, 36), (33, 36),
        (30, 36), (28, 40), (30, 44), (32, 48), (35, 52), (38, 58),
        (36, 62), (32, 64)]
AUSTRALIA = [(114, -22), (114, -30), (115, -35), (120, -34), (125, -33),
             (130, -32), (135, -35), (138, -35), (140, -38), (145, -38),
             (150, -37), (153, -32), (153, -27), (150, -23), (146, -19),
             (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
             (130, -13), (126, -14), (122, -17), (118, -20)]
NEW_ZEALAND = [(167, -45), (170, -43), (174, -41), (177, -38), (175, -37),
               (173, -35), (172, -41), (168, -44)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
      (-2, 50)]
CONTINENTS = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EUROPE,
              ASIA, AUSTRALIA, NEW_ZEALAND, UK]


def draw_wrapped(d, x, y, s, f, width, fill, spacing=3, max_lines=None):
    """Draw text wrapped to width; return the y after the last line."""
    words = s.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textbbox((0, 0), t, font=f)[2] <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        # truncate the last line with an ellipsis so nothing overflows
        while lines and d.textbbox((0, 0), lines[-1] + "…", font=f)[2] > width:
            lines[-1] = lines[-1][:-1]
        if lines:
            lines[-1] = lines[-1] + "…"
        print("WARN truncated text to", max_lines, "lines:",
              s[:60], file=sys.stderr)
    for line in lines:
        d.text((x, y), line, font=f, fill=fill)
        y += f.size + spacing
    return y


def main():
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        src = os.path.join(HERE, "entry.png")
        os.makedirs(OUT_DIR, exist_ok=True)
        shutil.copyfile(src, OUTPUT)
        return 0

    with open(os.path.join(HERE, "news.json"), encoding="utf-8") as f:
        data = json.load(f)

    def font(path, size):
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            return ImageFont.load_default()

    F = {
        "kicker": font(SANS_BOLD, 11),
        "title": font(SERIF_BOLD, 42),
        "spec": font(SANS, 11),
        "subhead": font(SERIF_ITALIC, 13),
        "chip": font(SANS_BOLD, 10),
        "tl_head": font(SANS_BOLD, 10),
        "tl_time": font(SANS_BOLD, 10),
        "tl_event": font(SANS, 10),
        "tag": font(SANS_BOLD, 9),
        "src": font(SANS, 9),
        "lead_h": font(SERIF_BOLD, 16),
        "lead_s": font(SANS, 11),
        "card_h": font(SERIF_BOLD, 11),
        "card_tag": font(SANS_BOLD, 9),
        "card_src": font(SANS, 8),
        "num_v": font(SERIF_BOLD, 19),
        "num_l": font(SANS, 9),
        "map_t": font(SANS_BOLD, 10),
        "reg_h": font(SANS_BOLD, 10),
        "reg_i": font(SANS, 10),
        "dc_t": font(SANS_BOLD, 11),
        "dc": font(SANS, 11),
        "foot": font(SANS, 9),
        "pin": font(SANS_BOLD, 9),
    }

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    def text_w(s, f):
        return d.textbbox((0, 0), s, font=f)[2]

    def wrap(s, f, width):
        words = s.split()
        lines, cur = [], ""
        for w_ in words:
            t = (cur + " " + w_).strip()
            if text_w(t, f) <= width:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w_
        if cur:
            lines.append(cur)
        return lines

    # ---------- masthead ----------
    d.text((MARGIN, 16), data["kicker"], font=F["kicker"], fill=RED)
    d.text((MARGIN, 32), data["title"], font=F["title"], fill=INK)
    d.text((MARGIN, 82), data["spec"], font=F["spec"], fill=MUTED)
    d.text((MARGIN, 99), data["subhead"], font=F["subhead"], fill=RED)
    d.line([(MARGIN, 118), (W - MARGIN, 118)], fill=RULE, width=2)
    # perforation dots under the rule (postcard stamp edge)
    for px in range(MARGIN + 6, W - MARGIN, 14):
        d.ellipse([px, 122, px + 3, 125], fill=(180, 170, 150))

    # ---------- region chips ----------
    chip_y = 130
    chip_h = 20
    chips = [(name, n) for name, n in data["regions"]]
    chip_texts = ["%s %d" % (name, n) for name, n in chips]
    widths = [text_w(t, F["chip"]) + 16 for t in chip_texts]
    total_w = sum(widths)
    gap = (CW - total_w) // (len(chips) - 1)
    cx = MARGIN
    for t, w_ in zip(chip_texts, widths):
        d.rectangle([cx, chip_y, cx + w_, chip_y + chip_h], outline=RED,
                    width=1)
        d.text((cx + 8, chip_y + 4), t, font=F["chip"], fill=RED)
        cx += w_ + gap

    # ---------- POSTMARKED timeline strip ----------
    tl_y = 184  # the spine line
    d.text((MARGIN, 152), "POSTMARKED — THE DAY IN UTC",
           font=F["tl_head"], fill=MUTED)
    d.line([(MARGIN, tl_y), (W - MARGIN, tl_y)], fill=RULE, width=1)
    # 00:00 / 24:00 sit on the odd time row, clear of every time label
    d.text((MARGIN, 172), "00:00", font=F["tl_event"], fill=MUTED)
    d.text((W - MARGIN - text_w("24:00", F["tl_event"]), 172), "24:00",
           font=F["tl_event"], fill=MUTED)
    short = ["BOK 3.25%", "UK migration", "ECB picks De Cos",
             "Football kicks off", "Mexico blasts DEA", "836,000 out"]
    for i, m in enumerate(data["timeline"]):
        hh, mm = m["time"].split(":")
        frac = (int(hh) + int(mm) / 60.0) / 24.0
        x = MARGIN + frac * CW
        d.ellipse([x - 4, tl_y - 4, x + 4, tl_y + 4], fill=RED)
        # stagger rows so the 17:00 / 17:30 pair cannot collide; nudge
        # that pair apart horizontally with leader lines back to the dot
        dx = [0, 0, -34, 34, 0, 0][i]
        ty = 164 if i % 2 == 0 else 172
        ey = 190 if i % 2 == 0 else 199
        tw = text_w(m["time"], F["tl_time"])
        tx = max(MARGIN, min(W - MARGIN - tw, x + dx - tw / 2))
        d.text((tx, ty), m["time"], font=F["tl_time"], fill=RED)
        ew = text_w(short[i], F["tl_event"])
        ex = max(MARGIN, min(W - MARGIN - ew, x + dx - ew / 2))
        d.text((ex, ey), short[i], font=F["tl_event"], fill=INK)
        if dx:
            d.line([(x, tl_y - 5), (tx + tw / 2, ty + 11)],
                   fill=(200, 120, 110), width=1)

    # ---------- illustrated leads (3 columns) ----------
    lead_y = 210
    lead_h = 170
    col_w = 301
    gap = (CW - 3 * col_w) // 2
    cols = [MARGIN + i * (col_w + gap) for i in range(3)]
    for cx, story in zip(cols, data["featured"][:3]):
        draw_lead(d, F, cx, lead_y, col_w, story, wrap)

    # ---------- small illustrated cards (2 rows x 5) ----------
    card_w = (CW - 4 * 8) // 5
    card_h = 58
    card_y0 = lead_y + lead_h + 8
    for row in range(2):
        for col in range(5):
            story = data["featured"][3 + row * 5 + col]
            cx = MARGIN + col * (card_w + 8)
            cy = card_y0 + row * (card_h + 8)
            draw_card(d, F, cx, cy, card_w, card_h, story, wrap)

    # ---------- numbers band ----------
    num_y = card_y0 + 2 * card_h + 8 + 8
    num_h = 42
    d.rectangle([MARGIN, num_y, W - MARGIN, num_y + num_h], fill=TILE)
    cell_w = CW // 6
    for i, n in enumerate(data["numbers"]):
        x = MARGIN + i * cell_w
        if i:
            d.line([(x, num_y + 7), (x, num_y + num_h - 7)], fill=CARD_LINE)
        vx = x + 10
        d.text((vx, num_y + 5), n["value"], font=F["num_v"], fill=INK)
        draw_wrapped(d, vx, num_y + 26, n["label"], F["num_l"],
                     cell_w - 18, MUTED, spacing=1)

    # ---------- map + register ----------
    mr_y = num_y + num_h + 8
    # measure the register first so the band fits both columns exactly
    reg_w = CW - 320 - 16
    reg_lines = measure_register(d, F, data, reg_w, wrap)
    mr_h = max(210, 18 + reg_lines * 11 + 8)
    draw_map(d, F, data, MARGIN, mr_y, 320, mr_h)
    draw_register(d, F, data, MARGIN + 320 + 16, mr_y, reg_w, mr_h, wrap)

    # ---------- DATE CHECK ----------
    dc_y = mr_y + mr_h + 8
    dc_lines = wrap(data["datecheck"], F["dc"], CW - 20)
    dc_h = 24 + len(dc_lines) * 14 + 6
    d.rectangle([MARGIN, dc_y, W - MARGIN, dc_y + dc_h],
                fill=(253, 240, 238), outline=RED, width=2)
    d.text((MARGIN + 10, dc_y + 6), "DATE CHECK", font=F["dc_t"], fill=RED)
    draw_wrapped(d, MARGIN + 10, dc_y + 23, data["datecheck"], F["dc"],
                 CW - 20, INK, spacing=3)

    # ---------- footer ----------
    foot_y = dc_y + dc_h + 8
    fy = draw_wrapped(d, MARGIN, foot_y, data["sources"], F["foot"], CW,
                      MUTED, spacing=2)
    d.text((MARGIN, fy + 2), data["legend"], font=F["foot"], fill=INK)
    final_y = fy + 2 + 12
    print("final y:", final_y, "of", H)
    if final_y > H:
        print("WARN content overflows page by", final_y - H, "px",
              file=sys.stderr)

    os.makedirs(OUT_DIR, exist_ok=True)
    img.save(OUTPUT, "PNG", optimize=True)
    print("wrote", OUTPUT, os.path.getsize(OUTPUT), "bytes")
    return 0


def draw_lead(d, F, x, y, w, story, wrap):
    """One large lead postcard: picture + postmark tag/source + headline + summary."""
    ph = 60
    draw_scene(d, story["scene"], x, y, w, ph)
    ty = y + ph + 6
    tag = story["label"]
    col = LABEL_COLOR[tag]
    tw = d.textbbox((0, 0), tag, font=F["tag"])[2]
    d.rectangle([x, ty, x + tw + 12, ty + 15], fill=col)
    d.text((x + 6, ty + 2), tag, font=F["tag"], fill=(255, 255, 255))
    sx = x + tw + 20
    postmark = story["place"] + " · 26 NOV 2026 · " + story["source"]
    d.text((sx, ty + 2), postmark, font=F["src"], fill=MUTED)
    hy = ty + 21
    hy = draw_wrapped(d, x, hy, story["headline"], F["lead_h"], w, INK,
                      spacing=2, max_lines=2)
    draw_wrapped(d, x, hy + 2, story["summary"], F["lead_s"], w,
                 (60, 68, 78), spacing=2, max_lines=3)


def draw_card(d, F, x, y, w, h, story, wrap):
    """One small postcard: picture square + tag + headline + 2 outlets."""
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=CARD_LINE)
    px, py, ps = x + 5, y + 5, 48
    draw_scene(d, story["scene"], px, py, ps, ps)
    tx = x + 5 + ps + 6
    tw_ = w - (5 + ps + 6) - 5
    tag = story["label"]
    d.text((tx, y + 5), tag, font=F["card_tag"], fill=LABEL_COLOR[tag])
    hy = draw_wrapped(d, tx, y + 18, story["headline"], F["card_h"], tw_,
                      INK, spacing=1, max_lines=2)
    d.text((tx, y + h - 13), story["source"], font=F["card_src"],
           fill=MUTED)


def draw_scene(d, scene, x, y, w, h):
    """Flat PIL vector scene, drawn relative to (x, y, w, h) so the same
    artwork scales from a 60px lead panel to a 48px card square."""
    fx = lambda v: x + v * w
    fy = lambda v: y + v * h
    if scene == "ebola":
        d.rectangle([x, y, x + w, y + h], fill=(18, 78, 78))
        # virus cluster: spiked circles, radius scaled to the SHORTER
        # side so a wide lead panel cannot blow the artwork out
        m = min(w, h)
        for cxr, cyr, r in [(0.30, 0.38, 0.16), (0.62, 0.30, 0.12),
                            (0.72, 0.62, 0.14), (0.38, 0.68, 0.11)]:
            cx, cy, rr = fx(cxr), fy(cyr), r * m
            for a in range(0, 360, 45):
                dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
                d.line([(cx + dx * rr, cy + dy * rr),
                        (cx + dx * rr * 1.5, cy + dy * rr * 1.5)],
                       fill=(245, 200, 90), width=2)
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                      fill=(200, 60, 50))
        d.rectangle([fx(0.84), fy(0.70), fx(0.98), fy(0.94)], fill=RED)
    elif scene == "kyiv":
        d.rectangle([x, y, x + w, y + h], fill=(52, 58, 78))
        # mall block with lit windows
        d.rectangle([fx(0.08), fy(0.42), fx(0.92), fy(1.0)],
                    fill=(120, 118, 110))
        d.rectangle([fx(0.08), fy(0.42), fx(0.92), fy(0.50)],
                    fill=(70, 70, 84))
        for i in range(6):
            wx = fx(0.14 + i * 0.13)
            d.rectangle([wx, fy(0.58), wx + w * 0.07, fy(0.72)],
                        fill=(240, 200, 90))
        # missile streak + burst
        d.line([(fx(0.62), fy(0.06)), (fx(0.78), fy(0.30))], fill=RED,
               width=3)
        d.ellipse([fx(0.74), fy(0.24), fx(0.86), fy(0.40)], fill=(245, 180, 60))
    elif scene == "gaza":
        d.rectangle([x, y, x + w, y + h], fill=(24, 26, 40))
        base = fy(1.0)
        for bx, bw, bh in [(0.05, 0.16, 0.45), (0.25, 0.14, 0.62),
                           (0.43, 0.18, 0.38), (0.65, 0.15, 0.55),
                           (0.84, 0.13, 0.42)]:
            d.rectangle([fx(bx), base - bh * h, fx(bx + bw), base],
                        fill=(52, 54, 66))
            d.rectangle([fx(bx + 0.04), base - bh * h + 6,
                         fx(bx + 0.07), base - bh * h + 12],
                        fill=(240, 200, 90))
        d.ellipse([fx(0.55), fy(0.10), fx(0.63), fy(0.24)], fill=RED)
        d.ellipse([fx(0.18), fy(0.14), fx(0.22), fy(0.20)], fill=(245, 180, 60))
    elif scene == "storm":
        d.rectangle([x, y, x + w, y + h], fill=(96, 104, 116))
        d.ellipse([fx(0.10), fy(0.08), fx(0.55), fy(0.42)], fill=(52, 58, 68))
        d.ellipse([fx(0.45), fy(0.02), fx(0.90), fy(0.36)], fill=(44, 50, 60))
        # rain
        for i in range(7):
            rx = fx(0.10 + i * 0.12)
            d.line([(rx, fy(0.48)), (rx - w * 0.03, fy(0.72))],
                   fill=(200, 210, 220), width=2)
        # leaning power pole
        d.line([(fx(0.82), fy(0.55)), (fx(0.74), fy(1.0))], fill=INK, width=3)
        d.line([(fx(0.70), fy(0.62)), (fx(0.86), fy(0.58))], fill=INK, width=2)
    elif scene == "kuwait":
        d.rectangle([x, y, x + w, y + h], fill=(232, 196, 140))
        d.ellipse([fx(0.72), fy(0.08), fx(0.88), fy(0.32)], fill=(245, 180, 60))
        d.rectangle([x, fy(0.72), x + w, y + h], fill=(190, 150, 100))
        d.polygon([(fx(0.05), fy(0.72)), (fx(0.35), fy(0.55)),
                   (fx(0.62), fy(0.72))], fill=(170, 130, 85))
        # drone
        d.ellipse([fx(0.42), fy(0.28), fx(0.58), fy(0.40)], fill=INK)
        d.line([(fx(0.38), fy(0.30)), (fx(0.62), fy(0.30))], fill=INK, width=2)
        d.line([(fx(0.42), fy(0.44)), (fx(0.58), fy(0.44))], fill=INK, width=2)
    elif scene == "degrees":
        d.rectangle([x, y, x + w, y + h], fill=(232, 228, 216))
        cx, cy, r = fx(0.38), fy(0.52), 0.30 * min(w, h)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 170, 200))
        d.ellipse([cx - r * 0.55, cy - r * 0.7, cx + r * 0.4, cy + r * 0.1],
                  fill=(90, 140, 90))
        d.ellipse([cx - r * 0.2, cy + r * 0.25, cx + r * 0.6, cy + r * 0.75],
                  fill=(90, 140, 90))
        # thermometer
        tx0 = fx(0.76)
        d.rectangle([tx0 - 3, fy(0.14), tx0 + 3, fy(0.78)], fill=(255, 255, 255),
                    outline=INK)
        d.rectangle([tx0 - 3, fy(0.48), tx0 + 3, fy(0.78)], fill=RED)
        d.ellipse([tx0 - 8, fy(0.74), tx0 + 8, fy(0.94)], fill=RED)
    elif scene == "ecb":
        d.rectangle([x, y, x + w, y + h], fill=(38, 68, 110))
        # bank facade with columns
        d.rectangle([fx(0.10), fy(0.30), fx(0.90), fy(0.92)], fill=(232, 228, 216))
        d.polygon([(fx(0.06), fy(0.30)), (fx(0.50), fy(0.10)),
                   (fx(0.94), fy(0.30))], fill=(210, 204, 188))
        for i in range(4):
            cx0 = fx(0.20 + i * 0.20)
            d.rectangle([cx0 - 4, fy(0.36), cx0 + 4, fy(0.86)],
                        fill=(180, 172, 152))
        d.ellipse([fx(0.44), fy(0.52), fx(0.56), fy(0.72)], outline=RED, width=3)
        d.line([(fx(0.46), fy(0.62)), (fx(0.54), fy(0.62))], fill=RED, width=2)
    elif scene == "bok":
        d.rectangle([x, y, x + w, y + h], fill=(232, 228, 216))
        # rising chart arrow over bank steps
        d.rectangle([fx(0.08), fy(0.78), fx(0.92), fy(0.86)], fill=(120, 118, 110))
        d.rectangle([fx(0.16), fy(0.66), fx(0.84), fy(0.78)], fill=(150, 148, 140))
        d.rectangle([fx(0.24), fy(0.54), fx(0.76), fy(0.66)], fill=(180, 178, 170))
        pts = [(fx(0.12), fy(0.44)), (fx(0.32), fy(0.38)),
               (fx(0.48), fy(0.40)), (fx(0.66), fy(0.24)),
               (fx(0.86), fy(0.14))]
        d.line(pts, fill=RED, width=3)
        d.polygon([(fx(0.86), fy(0.14)), (fx(0.78), fy(0.14)),
                   (fx(0.86), fy(0.24))], fill=RED)
    elif scene == "jazan":
        d.rectangle([x, y, x + w, y + h], fill=(44, 48, 58))
        # refinery towers + flame
        for tx0, th in [(0.12, 0.55), (0.30, 0.68), (0.52, 0.48)]:
            d.rectangle([fx(tx0), fy(1.0 - th), fx(tx0 + 0.10), fy(1.0)],
                        fill=(140, 140, 132))
        d.polygon([(fx(0.68), fy(1.0)), (fx(0.76), fy(0.42)),
                   (fx(0.84), fy(1.0))], fill=(120, 120, 112))
        d.ellipse([fx(0.70), fy(0.18), fx(0.82), fy(0.42)], fill=(245, 150, 40))
        d.ellipse([fx(0.73), fy(0.26), fx(0.79), fy(0.40)], fill=(250, 220, 120))
        d.rectangle([fx(0.05), fy(0.88), fx(0.95), fy(1.0)], fill=(90, 88, 80))
    elif scene == "bangkok":
        d.rectangle([x, y, x + w, y + h], fill=(232, 200, 160))
        d.rectangle([fx(0.08), fy(0.55), fx(0.55), fy(1.0)], fill=(120, 118, 110))
        d.rectangle([fx(0.60), fy(0.70), fx(0.92), fy(1.0)], fill=(100, 98, 92))
        d.polygon([(fx(0.30), fy(0.55)), (fx(0.36), fy(0.30)),
                   (fx(0.42), fy(0.55))], fill=(140, 138, 130))
        # smoke plume
        d.ellipse([fx(0.28), fy(0.08), fx(0.44), fy(0.26)], fill=(90, 88, 84))
        d.ellipse([fx(0.38), fy(0.02), fx(0.56), fy(0.20)], fill=(70, 68, 64))
        d.ellipse([fx(0.52), fy(0.10), fx(0.66), fy(0.26)], fill=(90, 88, 84))
        d.ellipse([fx(0.34), fy(0.30), fx(0.44), fy(0.44)], fill=(245, 150, 40))
    elif scene == "guinea":
        d.rectangle([x, y, x + w, y + h], fill=(38, 88, 88))
        # ballot box + ballot + check
        d.rectangle([fx(0.14), fy(0.42), fx(0.62), fy(0.92)], fill=(232, 228, 216))
        d.line([(fx(0.14), fy(0.42)), (fx(0.62), fy(0.42))], fill=INK, width=3)
        d.rectangle([fx(0.32), fy(0.36), fx(0.44), fy(0.44)], fill=INK)
        d.rectangle([fx(0.30), fy(0.16), fx(0.46), fy(0.36)], fill=(255, 255, 255),
                    outline=INK)
        pts = [(fx(0.64), fy(0.72)), (fx(0.74), fy(0.86)), (fx(0.92), fy(0.52))]
        d.line(pts, fill=(245, 200, 90), width=4)
    elif scene == "nfl":
        d.rectangle([x, y, x + w, y + h], fill=(30, 110, 60))
        d.line([(x, fy(0.5)), (x + w, fy(0.5))], fill=(255, 255, 255), width=2)
        for i in range(5):
            lx = fx(0.10 + i * 0.20)
            d.line([(lx, y), (lx, y + h)], fill=(255, 255, 255), width=1)
        # goalpost + ball
        d.line([(fx(0.78), fy(0.30)), (fx(0.78), fy(0.75))], fill=(245, 200, 90),
               width=3)
        d.line([(fx(0.66), fy(0.30)), (fx(0.90), fy(0.30))], fill=(245, 200, 90),
               width=3)
        d.ellipse([fx(0.14), fy(0.62), fx(0.26), fy(0.82)], fill=(120, 70, 30),
                  outline=(255, 255, 255))
    elif scene == "venezuela":
        d.rectangle([x, y, x + w, y + h], fill=(245, 200, 40))
        d.rectangle([x, fy(0.33), x + w, fy(0.66)], fill=(30, 80, 160))
        d.rectangle([x, fy(0.66), x + w, y + h], fill=(200, 40, 40))
        # stars arc on the blue band
        for i in range(5):
            sx, sy = fx(0.30 + i * 0.10), fy(0.50)
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
        # parliament steps
        d.rectangle([fx(0.62), fy(0.78), fx(0.95), fy(0.86)], fill=(232, 228, 216))
        d.rectangle([fx(0.68), fy(0.68), fx(0.89), fy(0.78)], fill=(232, 228, 216))


def draw_map(d, F, data, x, y, w, h):
    """Locator map with numbered pins for the 13 illustrated stories."""
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=CARD_LINE)
    d.text((x + 10, y + 8), "WHERE IT HAPPENED", font=F["map_t"], fill=INK)
    mx, my, mw, mh = x + 8, y + 26, w - 16, h - 88
    d.rectangle([mx, my, mx + mw, my + mh], fill=SEA)
    for gx in range(1, 6):
        lx = mx + gx * mw / 6
        d.line([(lx, my), (lx, my + mh)], fill=(205, 214, 220))
    for gy in range(1, 4):
        ly = my + gy * mh / 4
        d.line([(mx, ly), (mx + mw, ly)], fill=(205, 214, 220))
    for poly in CONTINENTS:
        pts = []
        for lon, lat in poly:
            px = mx + (lon + 180) / 360.0 * mw
            py = my + (90 - lat) / 180.0 * mh
            pts.append((px, py))
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    # Pixel offsets separate pins that sit on top of each other.
    # The Europe/Middle-East cluster (Kyiv, Gaza, Kuwait, Reading,
    # Brussels, Jazan) is spread so every 16px pin disc clears its
    # neighbours (min centre distance 17.5px); the leader line still
    # anchors each pin to its true lat/lon spot. No dot is drawn at the
    # true spot: the dots read as stray marks, notably the Detroit /
    # Cape May pair on the US east coast.
    offsets = {1: (0, 0), 2: (12, -8), 3: (-14, 10), 4: (10, 6), 5: (0, 0),
               6: (-12, -12), 7: (-4, 14), 8: (0, 0), 9: (10, 8), 10: (0, 0),
               11: (0, 0), 12: (-10, -8), 13: (0, 0)}
    placed = {}
    for story in data["featured"]:
        tx = mx + (story["lon"] + 180) / 360.0 * mw
        ty = my + (90 - story["lat"]) / 180.0 * mh
        ox, oy = offsets[story["num"]]
        placed[story["num"]] = (tx + ox, ty + oy, tx, ty, ox, oy)
    # leader lines first, so no line ever crosses a pin face
    for num in placed:
        px, py, tx, ty, ox, oy = placed[num]
        if (ox, oy) != (0, 0):
            d.line([(tx, ty), (px, py)], fill=RED, width=1)
    for story in data["featured"]:
        px, py, tx, ty, ox, oy = placed[story["num"]]
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        num = str(story["num"])
        nw = d.textbbox((0, 0), num, font=F["pin"])[2]
        d.text((px - nw / 2, py - 6), num, font=F["pin"],
               fill=(255, 255, 255))
    key1 = "1 EBOLA · 2 KYIV · 3 GAZA · 4 STORM · 5 KUWAIT"
    key2 = "6 2°C · 7 ECB · 8 KOREA · 9 JAZAN · 10 BANGKOK"
    key3 = "11 BISSAU · 12 NFL · 13 CARACAS"
    d.text((x + 10, y + h - 56), key1, font=F["map_t"], fill=INK)
    d.text((x + 10, y + h - 42), key2, font=F["map_t"], fill=INK)
    d.text((x + 10, y + h - 28), key3, font=F["map_t"], fill=INK)
    d.text((x + 10, y + h - 14), "PINS ARE THE 13 ILLUSTRATED POSTCARDS",
           font=F["map_t"], fill=MUTED)


REGION_ORDER = ["Middle East", "Europe", "North America", "East Asia",
                "Southeast Asia", "South Asia", "Africa", "Latin America",
                "Oceania", "Global"]


def register_groups(data):
    """Register items grouped by region in a fixed order; split into
    two columns (first 5 regions / last 5 regions)."""
    by_region = {}
    for s in data["secondary"]:
        by_region.setdefault(s["region"], []).append(s)
    col1 = [(g, by_region.get(g, [])) for g in REGION_ORDER[:5]]
    col2 = [(g, by_region.get(g, [])) for g in REGION_ORDER[5:]]
    return col1, col2


def measure_register(d, F, data, reg_w, wrap):
    """Count wrapped lines per column so the band height fits exactly."""
    col_w = reg_w // 2
    worst = 0
    for col in register_groups(data):
        lines = 0
        for gname, items in col:
            if not items:
                continue
            lines += 1  # region header
            for s in items:
                text = "%d. [%s] %s — %s" % (s["num"], s["label"],
                                             s["headline"], s["sources"])
                lines += len(wrap(text, F["reg_i"], col_w - 8))
        worst = max(worst, lines)
    return worst


def draw_register(d, F, data, x, y, w, h, wrap):
    """Compact register grouped by region, two columns."""
    d.text((x, y), "THE REST OF THE DAY — BY REGION", font=F["map_t"],
           fill=INK)
    col_w = w // 2
    for col_i, col in enumerate(register_groups(data)):
        cx = x + col_i * col_w
        cy = y + 18
        for gname, items in col:
            if not items:
                continue
            d.text((cx, cy), gname.upper(), font=F["reg_h"], fill=RED)
            cy += 11
            for s in items:
                text = "%d. [%s] %s — %s" % (s["num"], s["label"],
                                             s["headline"], s["sources"])
                cy = draw_wrapped(d, cx, cy, text, F["reg_i"], col_w - 8,
                                  INK, spacing=1)
            cy += 1


if __name__ == "__main__":
    sys.exit(main())
