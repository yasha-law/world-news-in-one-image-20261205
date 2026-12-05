#!/usr/bin/env python3
"""Render the world news of Saturday 5 December 2026 as one 1024x1024 image.

Reads stories.py in the same directory, writes $MAKEFUN_OUTPUT_DIR/entry.png
(default /output). Standard library only, plus Pillow: the vendored wheel in
vendor/pillow.whl is unpacked first when no usable PIL is importable, and it
is always preferred over any system Pillow. Deterministic: two runs on the
same input produce byte-identical PNGs (no clock, no randomness, no
environment-dependent layout).

Layout, top to bottom: masthead, six-number strip, three headliners with
drawn scenes, ten briefs, a world map with 36 numbered pins, a UTC
timeline, the remaining 23 stories, a DATE CHECK box, and a footer.
"""

import math
import os
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import stories  # noqa: E402  (needs the path fix above; works under -P -s too)


def _ensure_pil():
    """Return (Image, ImageDraw, ImageFont), preferring the vendored wheel.

    The wheel is extracted to a fresh temp dir and put first on sys.path,
    so the vendored Pillow wins even when a system Pillow exists. Only if
    the wheel cannot be loaded do we fall back to whatever PIL the
    interpreter can import.
    """
    wheel = HERE / "vendor" / "pillow.whl"
    if wheel.is_file():
        try:
            tmp = Path(tempfile.mkdtemp(prefix="mf_pil_"))
            with zipfile.ZipFile(wheel) as zf:
                zf.extractall(tmp)
            sys.path.insert(0, str(tmp))
            import PIL
            from PIL import Image, ImageDraw, ImageFont

            if str(tmp) in (PIL.__file__ or ""):
                return Image, ImageDraw, ImageFont
        except Exception:
            # A half-imported wheel must not poison the fallback: drop its
            # path and purge any PIL modules it managed to register.
            for mod in [m for m in sys.modules if m == "PIL" or m.startswith("PIL.")]:
                del sys.modules[mod]
            if "tmp" in dir() and str(tmp) in sys.path:
                sys.path.remove(str(tmp))
    from PIL import Image, ImageDraw, ImageFont

    return Image, ImageDraw, ImageFont


Image, ImageDraw, ImageFont = _ensure_pil()

# ---------------------------------------------------------------- constants

W, H = 1024, 1024
MARGIN = 24
CONTENT_W = W - 2 * MARGIN

PAPER = (247, 243, 234)
INK = (26, 26, 26)
MUTED = (90, 86, 76)
RULE = (26, 26, 26)
LIGHT_LINE = (180, 174, 160)
CARD = (255, 255, 255)
CARD_LINE = (200, 194, 178)
LAND = (214, 208, 188)
LAND_LINE = (150, 143, 122)
SEA = (232, 236, 232)

SERIF_B = "LiberationSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SERIF_B2 = "DejaVuSerif-Bold.ttf"
SERIF_I = "LiberationSerif-Italic.ttf"
SANS = "LiberationSans-Regular.ttf"
SANS_B = "LiberationSans-Bold.ttf"


def _font(name, size):
    """Load a font, preferring the vendored fonts/ directory."""
    for base in (HERE / "fonts", Path("/usr/share/fonts/truetype")):
        for hit in base.rglob(name):
            try:
                return ImageFont.truetype(str(hit), size)
            except Exception:
                continue
    return ImageFont.load_default()


def _measure(font, text):
    """Widest of three Pillow/FreeType width measurements for a string."""
    w_len = font.getlength(text)
    box = font.getbbox(text)
    w_box = box[2] - box[0] if box else 0
    mask = font.getmask(text)
    mb = mask.getbbox()
    w_mask = mb[2] - mb[0] if mb else 0
    return max(w_len, w_box, w_mask)


def _fit(font, text, max_w, where):
    """Guard: every constrained string keeps >= 5% slack under all measures."""
    w = _measure(font, text)
    if w > max_w * 0.95:
        raise SystemExit(
            "FIT FAIL %s: %r measures %.1fpx, box allows %.1fpx"
            % (where, text, w, max_w)
        )
    return w


def _wrap(draw, font, text, max_w, where):
    """Greedy-wrap text to lines that each pass the fit guard."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if _measure(font, trial) <= max_w * 0.95:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    for line in lines:
        _fit(font, line, max_w, where)
    return lines


def _text(draw, xy, text, font, fill=INK, anchor="la"):
    draw.text(xy, text, font=font, fill=fill, anchor=anchor)


def _centered(draw, cx, y, text, font, fill=INK):
    _text(draw, (cx, y), text, font, fill=fill, anchor="ma")

# ---------------------------------------------------------------- sections

def _masthead(draw):
    title_f = _font(SERIF_B, 46)
    _fit(title_f, stories.EDITION, CONTENT_W, "masthead title")
    _centered(draw, W // 2, 10, stories.EDITION, title_f)
    date_f = _font(SANS_B, 16)
    _fit(date_f, stories.DATE_LINE + "  ·  36 STORIES", CONTENT_W, "masthead date")
    _centered(draw, W // 2, 62, stories.DATE_LINE + "  ·  36 STORIES", date_f)
    draw.line([(MARGIN, 88), (W - MARGIN, 88)], fill=RULE, width=2)
    draw.line([(MARGIN, 92), (W - MARGIN, 92)], fill=RULE, width=1)


def _numbers(draw):
    y0, y1 = 100, 142
    cell = CONTENT_W // 6
    big_f = _font(SERIF_B, 24)
    cap_f = _font(SANS_B, 8)
    for i, (big, cap) in enumerate(stories.TOP_NUMBERS):
        x = MARGIN + i * cell
        _fit(big_f, big, cell - 8, "top number %d" % i)
        _fit(cap_f, cap, cell - 8, "top caption %d" % i)
        _centered(draw, x + cell // 2, y0, big, big_f)
        _centered(draw, x + cell // 2, y0 + 28, cap, cap_f, fill=MUTED)
        if i:
            draw.line([(x, y0 + 2), (x, y1 - 2)], fill=LIGHT_LINE, width=1)
    draw.line([(MARGIN, y1), (W - MARGIN, y1)], fill=RULE, width=1)


def _draw_mine(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(233, 220, 196))
    draw.polygon([(x0, y0 + h), (x0 + w * 0.3, y0 + h * 0.25),
                  (x0 + w * 0.6, y0 + h)], fill=(176, 138, 84))
    draw.polygon([(x0 + w * 0.45, y0 + h), (x0 + w * 0.75, y0 + h * 0.15),
                  (x0 + w, y0 + h)], fill=(150, 112, 62))
    # Headframe over a shaft.
    draw.rectangle([x0 + w * 0.62, y0 + h * 0.35, x0 + w * 0.72, y0 + h],
                   fill=(60, 48, 36))
    draw.line([(x0 + w * 0.58, y0 + h * 0.35), (x0 + w * 0.76, y0 + h * 0.35)],
              fill=(60, 48, 36), width=3)
    draw.line([(x0 + w * 0.60, y0 + h * 0.35), (x0 + w * 0.67, y0 + h * 0.12),
               (x0 + w * 0.74, y0 + h * 0.35)], fill=(60, 48, 36), width=2)
    # Warning triangle.
    cx, cy = x0 + w * 0.2, y0 + h * 0.55
    draw.polygon([(cx, cy - 14), (cx - 13, cy + 10), (cx + 13, cy + 10)],
                 fill=(200, 60, 40), outline=(26, 26, 26))
    _text(draw, (cx, cy - 7), "!", _font(SANS_B, 13), fill=(255, 255, 255),
          anchor="ma")


def _draw_scales(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(228, 230, 238))
    cx = x0 + w // 2
    draw.line([(cx, y0 + 8), (cx, y0 + h - 14)], fill=(60, 58, 52), width=3)
    draw.line([(cx - 52, y0 + 18), (cx + 52, y0 + 18)], fill=(60, 58, 52),
              width=3)
    draw.polygon([(cx, y0 + 6), (cx - 8, y0 + 16), (cx + 8, y0 + 16)],
                 fill=(60, 58, 52))
    for sx in (cx - 52, cx + 52):
        draw.line([(sx, y0 + 18), (sx, y0 + 40)], fill=(60, 58, 52), width=2)
        draw.arc([sx - 16, y0 + 34, sx + 16, y0 + 52], 0, 180,
                 fill=(120, 90, 40), width=3)
    draw.rectangle([cx - 30, y0 + h - 14, cx + 30, y0 + h - 8],
                   fill=(60, 58, 52))
    _text(draw, (x0 + w - 8, y0 + h - 22), "19:00", _font(SANS_B, 12),
          fill=(120, 30, 30), anchor="ra")


def _draw_jet(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(206, 224, 236))
    # Sea.
    draw.rectangle([x0, y0 + h * 0.72, x0 + w, y0 + h], fill=(70, 110, 150))
    for wy in (0.78, 0.88):
        for k in range(5):
            sx = x0 + 12 + k * 60
            draw.arc([sx, y0 + h * wy, sx + 34, y0 + h * wy + 12], 180, 360,
                     fill=(255, 255, 255), width=2)
    # Jet silhouette: a slim dart, not a filled diamond.
    jx, jy = x0 + w * 0.5, y0 + h * 0.34
    draw.polygon([(jx - 78, jy + 4), (jx + 8, jy - 3), (jx + 78, jy - 9),
                  (jx + 8, jy + 7)], fill=(40, 44, 52))
    draw.polygon([(jx - 8, jy - 2), (jx + 6, jy - 20), (jx + 16, jy - 2)],
                 fill=(40, 44, 52))
    draw.polygon([(jx - 52, jy + 4), (jx - 42, jy + 18), (jx - 30, jy + 4)],
                 fill=(40, 44, 52))
    # Rescue boat.
    bx, by = x0 + w * 0.68, y0 + h * 0.80
    draw.polygon([(bx - 22, by), (bx + 22, by), (bx + 14, by + 10),
                  (bx - 14, by + 10)], fill=(200, 70, 40))
    draw.line([(bx, by), (bx, by - 14)], fill=(40, 40, 40), width=2)
    draw.polygon([(bx, by - 14), (bx + 14, by - 4), (bx, by - 4)],
                 fill=(255, 255, 255))


ART = {"mine": _draw_mine, "scales": _draw_scales, "jet": _draw_jet}


def _headliners(draw):
    y0 = 148
    col_w = (CONTENT_W - 2 * 14) // 3
    title_f = _font(SERIF_B, 15)
    stand_f = _font(SERIF_I, 11)
    body_f = _font(SANS, 11)
    for i, (n, title, stand, body, art, region, _la, _lo, outlet) in enumerate(
            stories.HEADLINERS):
        x0 = MARGIN + i * (col_w + 14)
        ART[art](draw, x0, y0, col_w, 44)
        _fit(title_f, title, col_w, "headliner %d title" % n)
        title_lines = _wrap(draw, title_f, title, col_w, "headliner %d title" % n)
        if len(title_lines) > 1:
            raise SystemExit("HEADLINER %d title wraps to 2 lines" % n)
        ty = y0 + 48
        _text(draw, (x0, ty), title_lines[0], title_f)
        ty += 17
        _fit(stand_f, stand, col_w, "headliner %d standfirst" % n)
        _text(draw, (x0, ty), stand, stand_f, fill=MUTED)
        ty += 16
        for line in body:
            _fit(body_f, line, col_w, "headliner %d body" % n)
            _text(draw, (x0, ty), line, body_f)
            ty += 13
        if ty > 309:
            raise SystemExit("HEADLINER %d body overflows to y=%d" % (n, ty))
    draw.line([(MARGIN, 310), (W - MARGIN, 310)], fill=RULE, width=1)


def _briefs(draw):
    label_f = _font(SANS_B, 11)
    _text(draw, (MARGIN, 318), "IN BRIEF", label_f)
    draw.line([(MARGIN + 74, 324), (W - MARGIN, 324)], fill=LIGHT_LINE, width=1)
    col_w = (CONTENT_W - 16) // 2
    title_f = _font(SANS_B, 12)
    sum_f = _font(SANS, 10)
    row_h = 37
    for i, (n, title, summary, region, _la, _lo, outlet) in enumerate(stories.BRIEFS):
        col = i % 2
        row = i // 2
        x0 = MARGIN + col * (col_w + 16)
        y0 = 332 + row * row_h
        color = stories.REGION_COLORS[region]
        draw.ellipse([x0, y0, x0 + 20, y0 + 20], fill=color)
        num_f = _font(SANS_B, 11)
        _centered(draw, x0 + 10, y0 + 4, str(n), num_f, fill=(255, 255, 255))
        tx = x0 + 26
        _fit(title_f, title, col_w - 26, "brief %d title" % n)
        _text(draw, (tx, y0), title, title_f)
        lines = _wrap(draw, sum_f, summary, col_w - 26, "brief %d summary" % n)
        sy = y0 + 15
        for line in lines[:2]:
            _text(draw, (tx, sy), line, sum_f, fill=MUTED)
            sy += 12
    draw.line([(MARGIN, 522), (W - MARGIN, 522)], fill=RULE, width=1)


# Rough continent outlines (lon, lat) for the equirectangular map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 62),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 30), (-125, 40), (-125, 50), (-150, 60), (-168, 66)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -45), (-70, -55), (-73, -40), (-75, -20), (-80, -5),
     (-80, 10)],
    [(-10, 36), (-5, 44), (0, 50), (5, 58), (10, 58), (18, 56), (24, 60),
     (30, 70), (40, 68), (45, 60), (35, 50), (28, 45), (20, 40), (10, 38),
     (0, 36), (-10, 36)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (48, 11), (51, 10), (44, 0), (40, -10), (35, -20), (32, -28),
     (25, -34), (18, -32), (12, -18), (8, 4), (-8, 5), (-17, 15)],
    [(40, 68), (60, 70), (80, 73), (110, 76), (140, 72), (160, 66),
     (170, 60), (158, 52), (142, 45), (135, 35), (127, 33), (120, 25),
     (108, 10), (105, 2), (98, 8), (92, 15), (80, 8), (75, 20), (65, 25),
     (58, 26), (50, 30), (43, 35), (40, 45), (40, 68)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38), (147, -39),
     (150, -37), (153, -27), (146, -19), (142, -11), (135, -12), (130, -13),
     (122, -14), (113, -22)],
]

MAP_X0, MAP_Y0, MAP_X1, MAP_Y1 = MARGIN, 548, W - MARGIN, 656
LAT_TOP, LAT_BOT = 80.0, -60.0


def _project(lon, lat):
    x = MAP_X0 + (lon + 180.0) / 360.0 * (MAP_X1 - MAP_X0)
    y = MAP_Y0 + (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * (MAP_Y1 - MAP_Y0)
    return x, y


def _map(draw):
    label_f = _font(SANS_B, 11)
    _text(draw, (MARGIN, 530), "THE WORLD — 36 STORIES, NUMBERED", label_f)
    draw.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], fill=SEA)
    for poly in CONTINENTS:
        pts = [_project(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=LAND_LINE)
    # Cluster pins closer than 24 px: one compact grid callout beside the
    # true spot, with a leader line from each chip to its dot.
    pts = []
    for (n, _t, region, lat, lon) in stories.ALL_STORIES:
        x, y = _project(lon, lat)
        pts.append([n, region, x, y])
    groups, used = [], set()
    for i, p in enumerate(pts):
        if i in used:
            continue
        group = [p]
        used.add(i)
        for j, q in enumerate(pts):
            if j in used:
                continue
            if ((q[2] - p[2]) ** 2 + (q[3] - p[3]) ** 2) ** 0.5 < 24:
                group.append(q)
                used.add(j)
        groups.append(group)
    num_f = _font(SANS_B, 8)
    for group in groups:
        if len(group) == 1:
            n, region, x, y = group[0]
            draw.ellipse([x - 9, y - 9, x + 9, y + 9],
                         fill=stories.REGION_COLORS[region],
                         outline=(255, 255, 255), width=1)
            _centered(draw, x, y - 5, str(n), num_f, fill=(255, 255, 255))
            continue
        cx = sum(p[2] for p in group) / len(group)
        cy = sum(p[3] for p in group) / len(group)
        chip, gap = 16, 3
        cols = math.ceil(math.sqrt(len(group)))
        rows = math.ceil(len(group) / cols)
        bw = cols * chip + (cols - 1) * gap
        bh = rows * chip + (rows - 1) * gap
        bx = min(max(cx + 16, MAP_X0 + 4), MAP_X1 - bw - 4)
        by = min(max(cy - bh - 12, MAP_Y0 + 4), MAP_Y1 - bh - 4)
        for k, (n, region, x, y) in enumerate(group):
            gx = bx + (k % cols) * (chip + gap)
            gy = by + (k // cols) * (chip + gap)
            draw.line([(x, y), (gx + chip // 2, gy + chip // 2)],
                      fill=(120, 116, 104), width=1)
            draw.ellipse([x - 2, y - 2, x + 2, y + 2],
                         fill=stories.REGION_COLORS[region])
            draw.ellipse([gx, gy, gx + chip, gy + chip],
                         fill=stories.REGION_COLORS[region],
                         outline=(255, 255, 255), width=1)
            _centered(draw, gx + chip // 2, gy + 3, str(n), num_f,
                      fill=(255, 255, 255))
    draw.rectangle([MAP_X0, MAP_Y0, MAP_X1, MAP_Y1], outline=LAND_LINE, width=1)
    # Legend.
    lx = MAP_X0 + 6
    leg_f = _font(SANS_B, 8)
    for region in stories.REGIONS:
        color = stories.REGION_COLORS[region]
        draw.rectangle([lx, MAP_Y1 - 14, lx + 8, MAP_Y1 - 6], fill=color)
        _text(draw, (lx + 11, MAP_Y1 - 15), region.upper(), leg_f)
        lx += 11 + _measure(leg_f, region.upper()) + 10
    draw.line([(MARGIN, 662), (W - MARGIN, 662)], fill=RULE, width=1)


def _timeline(draw):
    label_f = _font(SANS_B, 11)
    _text(draw, (MARGIN, 670), "5 DECEMBER IN UTC", label_f)
    y_line = 708
    x0, x1 = MARGIN + 10, W - MARGIN - 10
    draw.line([(x0, y_line), (x1, y_line)], fill=RULE, width=2)
    time_f = _font(SANS_B, 10)
    lab_f = _font(SANS, 9)
    n = len(stories.TIMELINE)
    for i, (t, lab) in enumerate(stories.TIMELINE):
        x = x0 + (x1 - x0) * i / (n - 1)
        draw.ellipse([x - 4, y_line - 4, x + 4, y_line + 4], fill=INK)
        level = i % 2
        ty = y_line - 26 if level == 0 else y_line + 8
        _fit(time_f, t, 60, "timeline time %s" % t)
        _fit(lab_f, lab, 120, "timeline label %s" % lab)
        # Keep centred labels inside the page: the end ticks sit near the
        # margins, so clamp the text centre, not the tick itself.
        label_cx = min(max(x, MARGIN + 60), W - MARGIN - 60)
        _centered(draw, label_cx, ty, t, time_f)
        _centered(draw, label_cx, ty + 12, lab, lab_f, fill=MUTED)
    draw.line([(MARGIN, 744), (W - MARGIN, 744)], fill=RULE, width=1)


def _list(draw):
    label_f = _font(SANS_B, 11)
    _text(draw, (MARGIN, 752), "THE REST OF THE DAY", label_f)
    col_w = (CONTENT_W - 2 * 14) // 3
    title_f = _font(SANS_B, 10)
    det_f = _font(SANS, 9)
    for i, (n, title, detail, region, _la, _lo) in enumerate(stories.LIST):
        col = i % 3
        row = i // 3
        x0 = MARGIN + col * (col_w + 14)
        y0 = 772 + row * 20
        color = stories.REGION_COLORS[region]
        head = "%d. %s" % (n, title)
        _fit(title_f, head, col_w, "list %d title" % n)
        _text(draw, (x0, y0), head, title_f, fill=color)
        _fit(det_f, detail, col_w, "list %d detail" % n)
        _text(draw, (x0 + 14, y0 + 11), detail, det_f, fill=MUTED)
    # 23 items in 3 columns = 8 rows; the last row ends at 772 + 7*20 + 22.
    draw.line([(MARGIN, 940), (W - MARGIN, 940)], fill=RULE, width=1)


def _date_check(draw):
    label_f = _font(SANS_B, 11)
    _text(draw, (MARGIN, 948), "DATE CHECK — CHECKED, LEFT OUT", label_f,
          fill=(150, 40, 30))
    item_f = _font(SANS, 9)
    col_w = (CONTENT_W - 2 * 14) // 3
    for i, item in enumerate(stories.DATE_CHECK):
        col = i % 3
        row = i // 3
        x0 = MARGIN + col * (col_w + 14)
        y0 = 964 + row * 12
        _fit(item_f, "×  " + item, col_w, "date check %d" % i)
        _text(draw, (x0, y0), "×  " + item, item_f, fill=MUTED)
    draw.line([(MARGIN, 1000), (W - MARGIN, 1000)], fill=RULE,
              width=1)


def _footer(draw):
    foot_f = _font(SANS_B, 8)
    line = stories.FOOTER_SOURCES + "  —  " + stories.FOOTER_NOTE
    _fit(foot_f, line, CONTENT_W, "footer")
    _centered(draw, W // 2, 1006, line, foot_f, fill=MUTED)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    _masthead(draw)
    _numbers(draw)
    _headliners(draw)
    _briefs(draw)
    _map(draw)
    _timeline(draw)
    _list(draw)
    _date_check(draw)
    _footer(draw)
    return img


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    img = render()
    img.save(out_dir / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
