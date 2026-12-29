"""Generate gauge-face SVG markup for the Defender gauge concept canvas.

Angle convention: 0 deg = 12 o'clock, positive = clockwise.
Original VDO faces (from the user's photo): 240 deg sweep, -120 .. +120.
"""
import math

LUM = "{{lum}}"        # luminous marking colour (tweakable)
NEEDLE = "{{needle}}"  # needle colour (tweakable)
# Arial Narrow ships with macOS (and Microsoft Office). Elsewhere install Liberation Sans Narrow 1.07.4 (fonts/),
# its open-source, metric-compatible equivalent: same widths, so labels land in the same places.
FONT = "font-family:'Arial Narrow','Liberation Sans Narrow','Barlow Condensed','Roboto Condensed',sans-serif;font-weight:600"


def pt(cx, cy, r, a):
    t = math.radians(a)
    return cx + r * math.sin(t), cy - r * math.cos(t)


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------- label fitting
LABEL_GAP = 5.0   # clear space between a numeral's ink and the inner tick ends (design units)
_INK = {}


def ink_box(txt, fs, weight=600):
    """Ink bounding box of txt relative to the point G.text() is given: (left, top, right, bottom).
    Measured by rendering with rsvg-convert, so it is exact for the exported PNGs."""
    key = (txt, fs, weight)
    if key in _INK:
        return _INK[key]
    import subprocess, io
    import numpy as np
    from PIL import Image
    S = 4
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{800 * S}" height="{400 * S}" viewBox="0 0 800 400">'
           f'<text x="400" y="{f(200 + fs * 0.35)}" fill="#ffffff" style="{FONT};font-weight:{weight};font-size:{fs}px;text-anchor:middle">{txt}</text></svg>')
    png = subprocess.run(['rsvg-convert'], input=svg.encode(), capture_output=True, check=True).stdout
    a = np.array(Image.open(io.BytesIO(png)).convert('RGBA'))[:, :, 3] > 60
    ys, xs = np.nonzero(a)
    box = (xs.min() / S - 400, ys.min() / S - 200, (xs.max() + 1) / S - 400, (ys.max() + 1) / S - 200)
    _INK[key] = box
    return box


def fit_radius(txt, fs, a, r_max_ink, r_pref):
    """Largest centre radius <= r_pref at angle a for which every corner of the label's ink
    box stays inside a circle of radius r_max_ink."""
    l, t, r_, b = ink_box(txt, fs)
    ux, uy = math.sin(math.radians(a)), -math.cos(math.radians(a))
    corners = [(l, t), (r_, t), (l, b), (r_, b)]

    def far(r):
        return max(math.hypot(r * ux + x, r * uy + y) for x, y in corners)
    if far(r_pref) <= r_max_ink:
        return r_pref
    lo, hi = 0.0, r_pref
    for _ in range(40):
        mid = (lo + hi) / 2
        if far(mid) <= r_max_ink:
            lo = mid
        else:
            hi = mid
    return round(lo, 1)


class G:
    """Collects SVG for one gauge in a 400x400 viewBox.

    black = True draws the night set: face and centre disc exactly #000000, with no gradient, panel tint, bezel
    ring, sheen or glass highlight (Alex, 28 Dec 2026: on the gauge's screen even #2b2b2a visibly glows next to
    the VDO fuel gauge). export.export_set switches it on for green/."""
    black = False

    def __init__(self, gid, lum=LUM, needle=NEEDLE):
        self.gid, self.lum, self.needle = gid, lum, needle
        self.parts = []

    # ---- body -------------------------------------------------------------
    def body(self):
        g = self.gid
        if self.black:
            self.parts.append('<circle cx="200" cy="200" r="198" fill="#000000"></circle>')
            return
        self.parts.append(
            f'<defs>'
            f'<radialGradient id="{g}f" cx="50%" cy="45%" r="55%">'
            f'<stop offset="0%" style="stop-color:#1e2120"></stop>'
            f'<stop offset="100%" style="stop-color:#0b0c0c"></stop></radialGradient>'
            f'<linearGradient id="{g}gl" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0%" style="stop-color:#ffffff;stop-opacity:0.10"></stop>'
            f'<stop offset="45%" style="stop-color:#ffffff;stop-opacity:0"></stop></linearGradient>'
            f'</defs>'
            f'<circle cx="200" cy="200" r="198" fill="#050505"></circle>'
            f'<circle cx="200" cy="200" r="190" fill="none" stroke="#2b2b2a" style="stroke-width:3"></circle>'
            f'<circle cx="200" cy="200" r="184" fill="url(#{g}f)"></circle>'
        )

    def glass(self):
        if self.black:
            return
        self.parts.append(
            f'<path d="M 60 120 A 170 170 0 0 1 250 30 L 230 70 A 140 140 0 0 0 85 150 Z" fill="url(#{self.gid}gl)"></path>'
        )

    # ---- scale ------------------------------------------------------------
    def scale(self, cx, cy, a0, a1, n, majors, r_out, len_maj, len_min, w_maj, w_min,
              labels=None, r_lab=None, fs=40, gap=LABEL_GAP):
        """n = number of intervals; majors = set of tick indexes that are major;
        labels = {index: text}. Each label is pulled in from r_lab until its rendered ink
        clears the inner ends of the ticks by `gap` design units."""
        for i in range(n + 1):
            a = a0 + (a1 - a0) * i / n
            big = i in majors
            L = len_maj if big else len_min
            x1, y1 = pt(cx, cy, r_out, a)
            x2, y2 = pt(cx, cy, r_out - L, a)
            self.parts.append(
                f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{self.lum}" '
                f'style="stroke-width:{w_maj if big else w_min};stroke-linecap:butt"></line>')
        r_in = r_out - max(len_maj, len_min)
        for i, txt in (labels or {}).items():
            a = a0 + (a1 - a0) * i / n
            r = fit_radius(txt, fs, a, r_in - gap, r_lab) if gap is not None else r_lab
            x, y = pt(cx, cy, r, a)
            self.text(x, y, txt, fs)

    def text(self, x, y, txt, fs, extra=""):
        self.parts.append(
            f'<text x="{f(x)}" y="{f(y + fs * 0.35)}" fill="{self.lum}" '
            f'style="{FONT};font-size:{fs}px;text-anchor:middle;{extra}">{txt}</text>')

    def zone(self, cx, cy, r, a0, a1, lo, hi, v0, v1, w=8):
        """Red band at radius r between values v0..v1 on a scale lo..hi mapped to a0..a1."""
        b0 = a0 + (a1 - a0) * (v0 - lo) / (hi - lo)
        b1 = a0 + (a1 - a0) * (v1 - lo) / (hi - lo)
        if b1 < b0:
            b0, b1 = b1, b0
        x0, y0 = pt(cx, cy, r, b0)
        x1, y1 = pt(cx, cy, r, b1)
        large = 1 if b1 - b0 > 180 else 0
        self.parts.append(
            f'<path d="M {f(x0)} {f(y0)} A {r} {r} 0 {large} 1 {f(x1)} {f(y1)}" fill="none" stroke="#c8261b" '
            f'style="stroke-width:{w};stroke-linecap:butt"></path>')

    # ---- needle -----------------------------------------------------------
    def needle_at(self, cx, cy, a, L, w, tail=None, hub=None):
        tail = L * 0.16 if tail is None else tail
        pts = [(-w / 2, tail), (-w * 0.17, -L), (w * 0.17, -L), (w / 2, tail)]
        d = "M " + " L ".join(f"{f(x)} {f(y)}" for x, y in pts) + " Z"
        self.parts.append(
            f'<path d="{d}" fill="{self.needle}" transform="translate({f(cx)} {f(cy)}) rotate({f(a)})"></path>')
        if hub:
            self.parts.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{hub}" fill="#0a0a0a"></circle>'
                              f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{hub - 3}" fill="none" stroke="#262626" style="stroke-width:2"></circle>')

    def hub(self, r=30):
        self.parts.append(f'<circle cx="200" cy="200" r="{r}" fill="#0a0a0a"></circle>'
                          f'<circle cx="200" cy="200" r="{r - 4}" fill="none" stroke="#262626" style="stroke-width:2"></circle>')

    # ---- pictograms (simple ISO-2575-style line icons) ---------------------
    def icon(self, kind, x, y, s=1.0, col=None):
        col = col or self.lum
        st = f'fill="none" stroke="{col}" style="stroke-width:{f(3.2 / s)};stroke-linecap:round;stroke-linejoin:round"'
        fl = f'fill="{col}"'
        body = ICONS[kind](st, fl)
        self.parts.append(f'<g transform="translate({f(x)} {f(y)}) scale({s})">{body}</g>')

    def svg(self, size, label):
        return (f'<svg width="{size}" height="{size}" viewBox="0 0 400 400" role="img" aria-label="{label}">'
                + "".join(self.parts) + '</svg>')


# Icons drawn in a ~44x30 box centred on 0,0
ICONS = {
    # coolant: thermometer standing in waves
    "coolant": lambda st, fl: (
        f'<line x1="0" y1="-15" x2="0" y2="4" {st}></line>'
        f'<line x1="0" y1="-11" x2="6" y2="-11" {st}></line><line x1="0" y1="-5" x2="6" y2="-5" {st}></line>'
        f'<circle cx="0" cy="7" r="4" {fl}></circle>'
        f'<path d="M -20 7 q 5 -4 10 0" {st}></path><path d="M 10 7 q 5 -4 10 0" {st}></path>'
        f'<path d="M -20 14 q 5 -4 10 0 t 10 0 t 10 0 t 10 0" {st}></path>'),
    # oil can with drip
    "oil": lambda st, fl: (
        f'<path d="M -20 -2 L -14 -2 L -10 -6 L 6 -6 L 20 -12 L 8 6 L -10 6 L -10 -2" {st}></path>'
        f'<line x1="-2" y1="-6" x2="-2" y2="-11" {st}></line><line x1="-7" y1="-11" x2="3" y2="-11" {st}></line>'
        f'<path d="M 21 -6 q -2 4 0 6 q 2 -2 0 -6 Z" {fl}></path>'),
    # oil can + thermometer
    "oiltemp": lambda st, fl: (
        f'<path d="M -22 2 L -17 2 L -14 -1 L 0 -1 L 12 -6 L 3 9 L -14 9 L -14 2" {st}></path>'
        f'<line x1="18" y1="-16" x2="18" y2="2" {st}></line><circle cx="18" cy="5" r="3.5" {fl}></circle>'
        f'<line x1="18" y1="-11" x2="23" y2="-11" {st}></line>'),
    "battery": lambda st, fl: (
        f'<rect x="-18" y="-9" width="36" height="20" {st}></rect>'
        f'<line x1="-11" y1="-13" x2="-11" y2="-9" {st}></line><line x1="11" y1="-13" x2="11" y2="-9" {st}></line>'
        f'<line x1="-14" y1="1" x2="-7" y2="1" {st}></line>'
        f'<line x1="7" y1="1" x2="14" y2="1" {st}></line><line x1="10.5" y1="-2.5" x2="10.5" y2="4.5" {st}></line>'),
    "fuel": lambda st, fl: (
        f'<rect x="-12" y="-13" width="16" height="26" {st}></rect>'
        f'<rect x="-8" y="-9" width="8" height="7" {fl}></rect>'
        f'<path d="M 4 -6 L 9 -6 L 9 8 Q 9 11 12 11 Q 15 11 15 8 L 15 -7 L 11 -12" {st}></path>'),

    "turbo": lambda st, fl: (
        f'<path d="M 18 -13 L -4 -13 A 14 14 0 1 0 10 1 L 10 -6 L 18 -6" {st}></path>'
        f'<circle cx="-4" cy="1" r="6.5" {st}></circle>'
        f'<path d="M -4 1 Q -1 -3 -4 -5.5 M -4 1 Q 1 2 2.5 1 M -4 1 Q -2 5 -4 7.5 M -4 1 Q -9 0 -10.5 1" {st}></path>'
        f'<circle cx="-4" cy="1" r="1.8" {fl}></circle>'),
    "egt_flame": lambda st, fl: (
        f'<line x1="-9" y1="-15" x2="-9" y2="5" {st}></line><circle cx="-9" cy="8" r="4" {fl}></circle>'
        f'<line x1="-9" y1="-10" x2="-4" y2="-10" {st}></line><line x1="-9" y1="-4" x2="-4" y2="-4" {st}></line>'
        f'<path d="M 11 12 c -7 0 -9 -7 -5 -12 c 1 3 3 4 4 3 c -1 -5 1 -9 5 -12 c 0 5 5 8 5 14 c 0 4 -4 7 -9 7 Z" {st}></path>'),
}

# ---------------------------------------------------------------- 300Tdi data
SPEC = {
    "water":    dict(lo=60, hi=115, zones=[(105, 115)], val=88),
    "oiltemp":  dict(lo=50, hi=150, zones=[(130, 150)], val=100),
    "oilpress": dict(lo=0, hi=6, zones=[(0, 0.5)], val=2.8),
    "volts":    dict(lo=10, hi=16, zones=[(10, 12), (15, 16)], val=14.2),
    "boost":    dict(lo=0, hi=1.5, zones=[(1.1, 1.5)], val=0.8),
    "egt":      dict(lo=0, hi=800, zones=[(720, 800)], val=420),
    "water_c":  dict(lo=60, hi=115, zones=[(105, 115)], val=88),
    "volts_c":  dict(lo=11, hi=17, zones=[(11, 12), (15, 17)], val=14.2),
}


def frac(k, v=None):
    d = SPEC[k]
    v = d["val"] if v is None else v
    return (v - d["lo"]) / (d["hi"] - d["lo"])


def zones(g, k, cx, cy, r, a0, a1, w=8):
    d = SPEC[k]
    for v0, v1 in d["zones"]:
        g.zone(cx, cy, r, a0, a1, d["lo"], d["hi"], v0, v1, w)


# ---------------------------------------------------------------- One at a time
SINGLE_ICON_Y = 140
def vdo_single(gid, size, label, k, n, majors, labels, icon, unit=None, fs=40):
    g = G(gid)
    g.body()
    zones(g, k, 200, 200, 175, -120, 120)
    g.scale(200, 200, -120, 120, n, majors, 168, 28, 16, 8, 5, labels, 122, fs)
    g.icon(icon, 200, SINGLE_ICON_Y, 1.15)
    if unit:
        g.text(200, 300, unit, 22, "font-weight:500;letter-spacing:1px")
    g.needle_at(200, 200, -120 + 240 * frac(k), 156, 13)
    g.hub(30)
    g.glass()
    return g.svg(size, label)


def fuel(gid, size):
    g = G(gid)
    g.body()
    g.scale(200, 200, -120, 120, 8, {0, 2, 4, 6, 8}, 168, 28, 16, 8, 5,
            {0: "E", 2: "1/4", 4: "1/2", 6: "3/4", 8: "F"}, 122, 40)
    g.icon("fuel", 200, SINGLE_ICON_Y, 1.15)
    g.needle_at(200, 200, -120 + 240 * 0.6, 156, 13)
    g.hub(30)
    g.glass()
    return g.svg(size, "Original fuel gauge")


def water(gid, size):
    return vdo_single(gid, size, "Water temperature", "water", 11, {0, 2, 4, 6, 8, 10, 11},
                      {0: "60", 2: "70", 4: "80", 6: "90", 8: "100", 10: "110"}, "coolant", unit="°C", fs=34)


def oiltemp(gid, size):
    return vdo_single(gid, size, "Oil temperature", "oiltemp", 10, {0, 2, 4, 6, 8, 10},
                      {0: "50", 2: "70", 4: "90", 6: "110", 8: "130", 10: "150"}, "oiltemp", unit="°C")


def oilpress(gid, size):
    return vdo_single(gid, size, "Oil pressure", "oilpress", 12, {0, 2, 4, 6, 8, 10, 12},
                      {0: "0", 2: "1", 4: "2", 6: "3", 8: "4", 10: "5", 12: "6"}, "oil", unit="bar")


def volts(gid, size):
    return vdo_single(gid, size, "Battery voltage", "volts", 6, {0, 2, 4, 6},
                      {0: "10", 2: "12", 4: "14", 6: "16"}, "battery", unit="V")


def boost(gid, size):
    return vdo_single(gid, size, "Boost pressure", "boost", 6, {0, 2, 4, 6},
                      {0: "0", 2: ".5", 4: "1.0", 6: "1.5"}, "turbo", unit="bar")


def egt(gid, size):
    return vdo_single(gid, size, "Exhaust gas temperature", "egt", 8, {0, 2, 4, 6, 8},
                      {0: "0", 2: "200", 4: "400", 6: "600", 8: "800"}, "egt_flame", unit="°C", fs=34)


# ---------------------------------------------------------------- Sub-dials
def sub_dial_big(g, cx, cy, r, icon, k, unit, labs, n=8):
    g.parts.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{r}" fill="{'#000000' if g.black else '#090a0a'}" stroke="#2b2b2a" style="stroke-width:2"></circle>')
    zones(g, k, cx, cy, r - 6, -120, 120, 6)
    g.scale(cx, cy, -120, 120, n, set(range(0, n + 1, 2)), r - 10, 13, 8, 5.5, 3.5, labs, r - 32, 14)
    g.icon(icon, cx, cy + r * 0.50, 0.56)
    g.parts.append(
        f'<text x="{f(cx)}" y="{f(cy + r * 0.86)}" fill="{g.lum}" style="{FONT};font-size:15px;font-weight:500;text-anchor:middle">{unit}</text>')
    g.needle_at(cx, cy, -120 + 240 * frac(k), r - 14, 7, tail=7, hub=8)


SUB_ICON_Y, SUB_UNIT_Y = 118, 157


def main_subs_v2(gid, size, kind, emblem=None):
    g = G(gid)
    g.body()
    if kind == "water":
        zones(g, "water", 200, 200, 175, -80, 80)
        g.scale(200, 200, -80, 80, 11, {0, 2, 4, 6, 8, 10, 11}, 168, 26, 15, 8, 5,
                {0: "60", 2: "70", 4: "80", 6: "90", 8: "100", 10: "110"}, 124, 28)
        g.icon("coolant", 200, SUB_ICON_Y, 1.15)
        g.text(200, SUB_UNIT_Y, "°C", 18, "font-weight:500")
        k = "water"
        sub_dial_big(g, 122, 278, 68, "oiltemp", "oiltemp", "°C", {0: "50", 2: "70", 4: "90", 6: "110", 8: "130", 10: "150"}, n=10)
        sub_dial_big(g, 278, 278, 68, "oil", "oilpress", "bar", {0: "0", 2: "2", 4: "4", 6: "6"}, n=6)
        label = "Water temperature with oil temperature and oil pressure sub-dials"
    else:
        zones(g, "egt", 200, 200, 175, -80, 80)
        g.scale(200, 200, -80, 80, 8, {0, 2, 4, 6, 8}, 168, 26, 15, 8, 5,
                {0: "0", 2: "200", 4: "400", 6: "600", 8: "800"}, 124, 28)
        g.icon("egt_flame", 200, SUB_ICON_Y, 1.15)
        g.text(200, SUB_UNIT_Y, "°C", 18, "font-weight:500")
        k = "egt"
        sub_dial_big(g, 122, 278, 68, "turbo", "boost", "bar", {0: "0", 2: ".5", 4: "1.0", 6: "1.5"}, n=6)
        sub_dial_big(g, 278, 278, 68, "battery", "volts", "V", {0: "10", 2: "12", 4: "14", 6: "16"}, n=6)
        label = "Exhaust gas temperature with boost and voltage sub-dials"
    if emblem == "trace":
        emblem_trace(g, 200, 353, 58)
    elif emblem == "front3":
        emblem_front3(g, 200, 349, 38)
    g.needle_at(200, 200, -80 + 160 * frac(k), 156, 13, tail=20)
    g.hub(28)
    g.glass()
    return g.svg(size, label)


# ---------------------------------------------------------------- Three-up (centre pivot)
DISC_R = 66
ICON_R = 96
# Section panels (Alex, 27 Dec 2026): each 120° section is a faintly tinted panel with a dark gap between panels,
# in place of the old divider lines. Gap and radii in design units.
PANEL_R0, PANEL_R1 = 72, 183
PANEL_GAP = 7
PANEL_FILL_OP = 0.07
PANEL_EDGE_W = 1.2
PANEL_EDGE_OP = 0.35


def section_panel(g, a0, a1, gap=PANEL_GAP, r0=PANEL_R0, r1=PANEL_R1):
    """Annular sector between the boundaries at a0 and a1 (degrees clockwise from 12), inset gap/2 each side."""
    d0, d1 = math.degrees(gap / 2 / r0), math.degrees(gap / 2 / r1)
    x0, y0 = pt(200, 200, r1, a0 + d1)
    x1, y1 = pt(200, 200, r1, a1 - d1)
    x2, y2 = pt(200, 200, r0, a1 - d0)
    x3, y3 = pt(200, 200, r0, a0 + d0)
    large = 1 if a1 - a0 > 180 else 0
    g.parts.append(
        f'<path d="M {f(x0)} {f(y0)} A {r1} {r1} 0 {large} 1 {f(x1)} {f(y1)} L {f(x2)} {f(y2)} '
        f'A {r0} {r0} 0 {large} 0 {f(x3)} {f(y3)} Z" fill="{g.lum}" fill-opacity="{0 if g.black else PANEL_FILL_OP}" stroke="{g.lum}" '
        f'style="stroke-width:{PANEL_EDGE_W};stroke-opacity:{PANEL_EDGE_OP}"></path>')


def disc_top(g, emblem=None, r=DISC_R, sheen=True):
    gid = g.gid
    if g.black:  # night: plain black disc, so sheen and flat are the same image
        g.parts.append(f'<circle cx="200" cy="200" r="{r + 2}" fill="#000000"></circle>')
        if emblem == "trace":
            emblem_trace(g, 199, 206, 94)
        elif emblem == "front3":
            emblem_front3(g, 200, 207, 70)
        return
    g.parts.append(
        f'<defs><radialGradient id="{gid}dk" cx="38%" cy="32%" r="75%">'
        f'<stop offset="0%" style="stop-color:#1b1e1d"></stop>'
        f'<stop offset="55%" style="stop-color:#121514"></stop>'
        f'<stop offset="100%" style="stop-color:#070808"></stop></radialGradient>'
        f'<radialGradient id="{gid}sp" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0%" style="stop-color:#ffffff;stop-opacity:0.045"></stop>'
        f'<stop offset="100%" style="stop-color:#ffffff;stop-opacity:0"></stop></radialGradient></defs>')
    g.parts.append(f'<circle cx="200" cy="200" r="{r + 2}" fill="#050505"></circle>')
    if not sheen:
        g.parts.append(f'<circle cx="200" cy="200" r="{r}" fill="#111413" stroke="#2b2b2a" style="stroke-width:2"></circle>')
        if emblem == "trace":
            emblem_trace(g, 199, 206, 94)
        elif emblem == "front3":
            emblem_front3(g, 200, 207, 70)
        return
    g.parts.append(f'<circle cx="200" cy="200" r="{r}" fill="url(#{gid}dk)"></circle>')
    g.parts.append(f'<path d="M {f(200 - (r - 1.5))} 200 A {r - 1.5} {r - 1.5} 0 0 1 200 {f(200 - (r - 1.5))}" fill="none" stroke="#5a5f5d" style="stroke-width:2;stroke-linecap:round;stroke-opacity:0.35"></path>')
    g.parts.append(f'<path d="M {f(200 + (r - 1.5))} 200 A {r - 1.5} {r - 1.5} 0 0 1 200 {f(200 + (r - 1.5))}" fill="none" stroke="#000000" style="stroke-width:2.5;stroke-linecap:round;stroke-opacity:0.8"></path>')
    if emblem == "trace":
        emblem_trace(g, 199, 206, 94)
    elif emblem == "front3":
        emblem_front3(g, 200, 207, 70)
    g.parts.append(f'<ellipse cx="{f(200 - r * 0.28)}" cy="{f(200 - r * 0.36)}" rx="{f(r * 0.55)}" ry="{f(r * 0.32)}" fill="url(#{gid}sp)" transform="rotate(-30 {f(200 - r * 0.28)} {f(200 - r * 0.36)})"></ellipse>')


def three_up_center(gid, size, kind, emblem=None):
    g = G(gid)
    g.body()
    if kind == "engine":
        subs = [(-60, "coolant", "water_c", 11, {0: "60", 4: "80", 8: "100", 11: "115"}, "°C"),
                (60, "oiltemp", "oiltemp", 10, {0: "50", 2: "70", 4: "90", 6: "110", 8: "130", 10: "150"}, "°C"),
                (180, "oil", "oilpress", 6, {0: "0", 2: "2", 4: "4", 6: "6"}, "bar")]
        label = "Engine gauge: water temp, oil temp, oil pressure"
    else:
        subs = [(-60, "turbo", "boost", 6, {0: "0", 2: ".5", 4: "1.0", 6: "1.5"}, "bar"),
                (60, "egt_flame", "egt", 8, {0: "0", 2: "200", 4: "400", 6: "600", 8: "800"}, "°C"),
                (180, "battery", "volts_c", 6, {0: "11", 2: "13", 4: "15", 6: "17"}, "V")]
        label = "Turbo gauge: boost, exhaust gas temp, volts"
    HALF, R = 47, 170
    for d in (0, 120, 240):
        section_panel(g, d, d + 120)
    for c, icon, k, n, labs, unit in subs:
        # low to high: top-left rises clockwise, top-right and bottom rise anticlockwise,
        # so both top scales peak at 12 o'clock and the bottom one rises left to right
        a0, a1 = (c - HALF, c + HALF) if c == -60 else (c + HALF, c - HALF)
        zones(g, k, 200, 200, R + 6, a0, a1, 7)
        g.scale(200, 200, a0, a1, n, set(labs) | {0, n}, R, 24, 13, 7, 4.5, labs, 134, 22)
        # icon on the upper side of each top sector (mirror images left/right), icon left of unit at the bottom
        off = {-60: -24, 60: 24, 180: -24}[c]
        ix, iy = pt(200, 200, ICON_R, c - off)
        g.icon(icon, ix, iy, 0.78)
        ux, uy = pt(200, 200, ICON_R, c + off)
        g.parts.append(
            f'<text x="{f(ux)}" y="{f(uy + 6)}" fill="{g.lum}" style="{FONT};font-size:{16 if len(unit) > 3 else 18}px;font-weight:500;text-anchor:middle">{unit}</text>')
        g.needle_at(200, 200, a0 + (a1 - a0) * frac(k), R - 8, 9, tail=0)
    disc_top(g, emblem)
    g.glass()
    return g.svg(size, label)


# ---------------------------------------------------------------- emblems
import json as _json, os as _os
_raw = _json.load(open(_os.path.join(_os.path.dirname(__file__), "trace_raw.json")))
TRACE_110 = {"d": _raw["d"], "w": 1221, "h": 551}


def emblem_trace(g, cx, cy, width):
    t = TRACE_110
    s = width / t["w"]
    g.parts.append(f'<g transform="translate({f(cx - t["w"] * s / 2)} {f(cy - t["h"] * s / 2)}) scale({s:.4f})">'
                   f'<path d="{t["d"]}" fill="{g.lum}" style="fill-rule:evenodd"></path></g>')


def emblem_front3(g, cx, cy, height=68.0, sw=1.8):
    H0, H1 = 28.0, 484.0
    W0, W1 = 58.0, 502.0
    s = height / (H1 - H0)
    ox = cx - (W0 + W1) / 2 * s
    oy = cy - (H0 + H1) / 2 * s
    lum, dark = g.lum, "#000000" if g.black else "#0d0e0e"
    w = sw / s
    wt = sw * 0.72 / s
    st = f'fill="none" stroke="{lum}" style="stroke-width:{f(w)};stroke-linejoin:round;stroke-linecap:round"'
    stt = f'fill="none" stroke="{lum}" style="stroke-width:{f(wt)};stroke-linejoin:round;stroke-linecap:round"'
    box = f'fill="{dark}" stroke="{lum}" style="stroke-width:{f(w)};stroke-linejoin:round"'
    p = []
    for x0 in (90, 428):
        p.append(f'<rect x="{x0}" y="370" width="58" height="112" rx="9" fill="{lum}"></rect>')
        for yy in (392, 418, 444, 468):
            p.append(f'<path d="M {x0 + 10} {yy - 8} L {x0 + 29} {yy} L {x0 + 48} {yy - 8}" fill="none" stroke="{dark}" style="stroke-width:{f(wt)};stroke-linecap:round;stroke-linejoin:round"></path>')
    p.append(f'<rect x="148" y="380" width="280" height="16" fill="{lum}"></rect>')
    p.append(f'<circle cx="240" cy="404" r="24" fill="{lum}"></circle>')
    p.append(f'<path d="M 112 215 L 126 60 Q 128 45 145 45 L 427 45 Q 444 45 446 60 L 460 215" {box}></path>')
    p.append(f'<line x1="124" y1="80" x2="448" y2="80" {stt}></line>')
    p.append(f'<rect x="132" y="88" width="308" height="80" rx="7" fill="{lum}" fill-opacity="0.22" stroke="{lum}" style="stroke-width:{f(w)}"></rect>')
    p.append(f'<path d="M 202 170 L 240 153 L 290 153" {stt}></path>')
    p.append(f'<path d="M 326 170 L 364 153 L 416 153" {stt}></path>')
    p.append(f'<rect x="132" y="180" width="146" height="18" rx="5" {stt}></rect>')
    p.append(f'<rect x="292" y="180" width="148" height="18" rx="5" {stt}></rect>')
    p.append(f'<path d="M 100 238 Q 108 212 150 208 L 422 208 Q 464 212 472 238 L 478 345 L 94 345 Z" {box}></path>')
    for hx, sx, fx in ((160, 122, 125), (412, 452, 412)):
        p.append(f'<circle cx="{hx}" cy="280" r="21" {st}></circle>')
        p.append(f'<circle cx="{hx}" cy="280" r="8" fill="{lum}"></circle>')
        p.append(f'<circle cx="{sx}" cy="262" r="7" fill="{lum}"></circle>')
        p.append(f'<circle cx="{sx}" cy="300" r="7" fill="{lum}"></circle>')
        p.append(f'<rect x="{fx}" y="325" width="42" height="18" rx="5" fill="{lum}"></rect>')
    p.append(f'<rect x="208" y="250" width="158" height="72" fill="{dark}" stroke="{lum}" style="stroke-width:{f(wt)}"></rect>')
    for yy in (266, 286, 306):
        p.append(f'<line x1="220" y1="{yy}" x2="354" y2="{yy}" {stt}></line>')
    p.append(f'<path d="M 204 345 L 204 240 Q 204 212 240 212 L 334 212 Q 370 212 370 240 L 370 345" {st}></path>')
    p.append(f'<path d="M 204 244 L 104 244 Q 84 244 84 264 L 84 300 Q 84 320 104 320 L 204 320" {st}></path>')
    p.append(f'<path d="M 370 244 L 470 244 Q 490 244 490 264 L 490 300 Q 490 320 470 320 L 370 320" {st}></path>')
    for gx in (128, 192, 382, 446):
        p.append(f'<line x1="{gx}" y1="246" x2="{gx}" y2="318" {stt}></line>')
    p.append(f'<rect x="88" y="345" width="398" height="26" rx="3" {box}></rect>')
    p.append(f'<rect x="266" y="350" width="42" height="16" rx="7" fill="{lum}"></rect>')
    p.append(f'<path d="M 76 197 L 100 212 L 112 212" {st}></path>')
    p.append(f'<path d="M 496 197 L 472 212 L 460 212" {st}></path>')
    p.append(f'<rect x="58" y="148" width="34" height="52" rx="5" fill="{lum}"></rect>')
    p.append(f'<rect x="480" y="148" width="34" height="52" rx="5" fill="{lum}"></rect>')
    p.append(f'<path d="M 106 230 L 114 42" fill="none" stroke="{lum}" style="stroke-width:{f(w * 1.5)};stroke-linecap:round"></path>')
    p.append(f'<rect x="96" y="28" width="38" height="30" rx="9" fill="{lum}"></rect>')
    g.parts.append(f'<g transform="translate({f(ox)} {f(oy)}) scale({s:.5f})">{"".join(p)}</g>')


# ---------------------------------------------------------------- kit helpers
def checker(g):
    g.parts.append('<rect x="0" y="0" width="400" height="400" fill="#1a1a1a"></rect>')
    for i in range(0, 400, 40):
        for j in range(0, 400, 40):
            if (i + j) // 40 % 2 == 0:
                g.parts.append(f'<rect x="{i}" y="{j}" width="40" height="40" fill="#222222"></rect>')


def icon_tile(gid, size, kind):
    g = G(gid)
    g.parts.append('<rect x="0" y="0" width="400" height="400" rx="40" fill="#141615"></rect>')
    g.icon(kind, 200, 200, 5.0)
    return g.svg(size, f"{kind} pictogram")
