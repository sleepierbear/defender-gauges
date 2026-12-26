"""Generate gauge-face SVG markup for the Defender gauge concept canvas.

Angle convention: 0 deg = 12 o'clock, positive = clockwise.
Original VDO faces (from the user's photo): 240 deg sweep, -120 .. +120.
"""
import math

LUM = "{{lum}}"        # luminous marking colour (tweakable)
NEEDLE = "{{needle}}"  # needle colour (tweakable)
FONT = "font-family:'Barlow Condensed','Roboto Condensed','Arial Narrow',sans-serif;font-weight:600"


def pt(cx, cy, r, a):
    t = math.radians(a)
    return cx + r * math.sin(t), cy - r * math.cos(t)


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


class G:
    """Collects SVG for one gauge in a 400x400 viewBox."""

    def __init__(self, gid, lum=LUM, needle=NEEDLE):
        self.gid, self.lum, self.needle = gid, lum, needle
        self.parts = []

    # ---- body -------------------------------------------------------------
    def body(self):
        g = self.gid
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
        self.parts.append(
            f'<path d="M 60 120 A 170 170 0 0 1 250 30 L 230 70 A 140 140 0 0 0 85 150 Z" fill="url(#{self.gid}gl)"></path>'
        )

    # ---- scale ------------------------------------------------------------
    def scale(self, cx, cy, a0, a1, n, majors, r_out, len_maj, len_min, w_maj, w_min,
              labels=None, r_lab=None, fs=40):
        """n = number of intervals; majors = set of tick indexes that are major;
        labels = {index: text}."""
        for i in range(n + 1):
            a = a0 + (a1 - a0) * i / n
            big = i in majors
            L = len_maj if big else len_min
            x1, y1 = pt(cx, cy, r_out, a)
            x2, y2 = pt(cx, cy, r_out - L, a)
            self.parts.append(
                f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{self.lum}" '
                f'style="stroke-width:{w_maj if big else w_min};stroke-linecap:butt"></line>')
        for i, txt in (labels or {}).items():
            a = a0 + (a1 - a0) * i / n
            x, y = pt(cx, cy, r_lab, a)
            self.text(x, y, txt, fs)

    def text(self, x, y, txt, fs, extra=""):
        self.parts.append(
            f'<text x="{f(x)}" y="{f(y + fs * 0.35)}" fill="{self.lum}" '
            f'style="{FONT};font-size:{fs}px;text-anchor:middle;{extra}">{txt}</text>')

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
    # turbo: compressor housing spiral
    "turbo": lambda st, fl: (
        f'<path d="M 0 -2 m -3 0 a 3 3 0 1 0 6 0 a 6 6 0 1 0 -12 0 a 10 10 0 1 0 20 0 a 13 13 0 0 0 -4 -10 L 20 -14" {st}></path>'),
    # EGT: thermometer + exhaust puffs
    "egt": lambda st, fl: (
        f'<line x1="-8" y1="-15" x2="-8" y2="4" {st}></line><circle cx="-8" cy="7" r="4" {fl}></circle>'
        f'<line x1="-8" y1="-10" x2="-3" y2="-10" {st}></line>'
        f'<path d="M 2 -4 L 12 -4" {st}></path><circle cx="16" cy="-4" r="3" {st}></circle>'
        f'<circle cx="16" cy="6" r="3" {st}></circle><path d="M 2 6 L 12 6" {st}></path>'),
}


def vdo_single(gid, size, label, lo, hi, n, majors, labels, icon, value, unit=None, alert=False,
               icon_col=None, fs=40):
    """A faithful single-scale face: 240 deg sweep like the originals."""
    g = G(gid)
    g.body()
    g.scale(200, 200, -120, 120, n, majors, 168, 28, 16, 8, 5, labels, 122, fs)
    g.icon(icon, 200, 112, 1.25, icon_col)
    if unit:
        g.text(200, 300, unit, 22, "font-weight:500;letter-spacing:1px")
    a = -120 + 240 * (value - lo) / (hi - lo)
    g.needle_at(200, 200, a, 156, 13)
    g.hub(30)
    g.glass()
    return g.svg(size, label)


# ---------------------------------------------------------------- the faces

def fuel(gid, size):
    return vdo_single(gid, size, "Original fuel gauge", 0, 1, 8, {0, 2, 4, 6, 8},
                      {0: "E", 2: "1/4", 4: "1/2", 6: "3/4", 8: "F"}, "fuel", 0.6)


def water(gid, size, value=86, **kw):
    return vdo_single(gid, size, "Water temperature", 40, 120, 8, {0, 2, 4, 6, 8},
                      {0: "40", 2: "60", 4: "80°C", 6: "100", 8: "120"}, "coolant", value, **kw)


def oiltemp(gid, size, value=98, **kw):
    return vdo_single(gid, size, "Oil temperature", 50, 150, 10, {0, 2, 4, 6, 8, 10},
                      {0: "50", 2: "70", 4: "90", 6: "110", 8: "130", 10: "150"}, "oiltemp", value,
                      unit="°C", **kw)


def oilpress(gid, size, value=3.1, **kw):
    return vdo_single(gid, size, "Oil pressure", 0, 6, 12, {0, 2, 4, 6, 8, 10, 12},
                      {0: "0", 2: "1", 4: "2", 6: "3", 8: "4", 10: "5", 12: "6"}, "oil", value,
                      unit="bar", **kw)


def volts(gid, size, value=14.1, **kw):
    return vdo_single(gid, size, "Battery voltage", 8, 16, 8, {0, 2, 4, 6, 8},
                      {0: "8", 2: "10", 4: "12", 6: "14", 8: "16"}, "battery", value, unit="V", **kw)


def boost(gid, size, value=0.8, **kw):
    return vdo_single(gid, size, "Boost pressure", 0, 1.5, 6, {0, 2, 4, 6},
                      {0: "0", 2: ".5", 4: "1.0", 6: "1.5"}, "turbo", value, unit="bar", **kw)


def egt(gid, size, value=420, **kw):
    return vdo_single(gid, size, "Exhaust gas temperature", 100, 900, 8, {0, 2, 4, 6, 8},
                      {0: "1", 2: "3", 4: "5", 6: "7", 8: "9"}, "egt", value,
                      unit="×100 °C", **kw)


def quad_engine(gid, size):
    """Concept A left gauge: four readings, needles share the hub.
    Each scale spans 64 deg centred on a diagonal; normal sits mid-scale so
    a healthy engine reads as a clean X."""
    g = G(gid)
    g.body()
    quads = [  # centre angle, icon, labels lo/mid/hi, unit, value fraction (0..1)
        (-45, "coolant", ("40", "80", "120"), "°C", 0.56),
        (45, "oiltemp", ("50", "100", "150"), "°C", 0.47),
        (135, "oil", ("0", "3", "6"), "bar", 0.53),
        (225, "battery", ("12", "14", "16"), "V", 0.52),
    ]
    for c, icon, (lo, mid, hi), unit, fr in quads:
        a0, a1 = c - 32, c + 32
        # labels read left-to-right on the lower quadrants: reverse direction there
        if c in (135, 225):
            a0, a1 = c + 32, c - 32
        g.scale(200, 200, a0, a1, 4, {0, 2, 4}, 170, 26, 15, 7, 4.5,
                {0: lo, 2: mid, 4: hi}, 128, 28)
        ix, iy = pt(200, 200, 78, c)
        g.icon(icon, ix, iy, 0.95)
        ux, uy = pt(200, 200, 100, c + (20 if c in (-45, 225) else -20))
        g.parts.append(
            f'<text x="{f(ux)}" y="{f(uy + 6)}" fill="{g.lum}" style="{FONT};font-size:17px;font-weight:500;text-anchor:middle">{unit}</text>')
        g.needle_at(200, 200, a0 + (a1 - a0) * fr, 150, 10)
    g.hub(26)
    g.glass()
    return g.svg(size, "Engine quad gauge: water temp, oil temp, oil pressure, volts")


def turbo_split(gid, size):
    """Concept A middle gauge: boost on the upper arc, EGT on the lower arc."""
    g = G(gid)
    g.body()
    # upper: boost 0-1.5 bar, -75..+75
    g.scale(200, 200, -75, 75, 6, {0, 2, 4, 6}, 170, 28, 16, 8, 5,
            {0: "0", 2: ".5", 4: "1.0", 6: "1.5"}, 126, 34)
    g.icon("turbo", 200, 108, 1.15)
    g.text(200, 148, "bar", 18, "font-weight:500")
    # lower: EGT 100-900, reads left to right: 255 -> 105
    g.scale(200, 200, 255, 105, 8, {0, 2, 4, 6, 8}, 170, 28, 16, 8, 5,
            {0: "1", 2: "3", 4: "5", 6: "7", 8: "9"}, 126, 34)
    g.icon("egt", 200, 286, 1.15)
    g.text(200, 252, "×100 °C", 18, "font-weight:500")
    g.needle_at(200, 200, -75 + 150 * (0.8 / 1.5), 152, 12)
    g.needle_at(200, 200, 255 - 150 * ((420 - 100) / 800), 152, 12)
    g.hub(28)
    g.glass()
    return g.svg(size, "Turbo split gauge: boost above, exhaust gas temperature below")


def sub_dial(g, cx, cy, r, icon, lo, hi, unit, frac):
    g.parts.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{r}" fill="#090a0a" stroke="#2b2b2a" style="stroke-width:2"></circle>')
    g.scale(cx, cy, -120, 120, 4, {0, 2, 4}, r - 5, 11, 7, 4, 3, {0: lo, 4: hi}, r - 24, 15)
    g.icon(icon, cx, cy - r * 0.42, 0.55)
    g.parts.append(
        f'<text x="{f(cx)}" y="{f(cy + r * 0.62)}" fill="{g.lum}" style="{FONT};font-size:13px;font-weight:500;text-anchor:middle">{unit}</text>')
    g.needle_at(cx, cy, -120 + 240 * frac, r - 10, 6, tail=6, hub=7)


def main_plus_subs(gid, size, kind):
    """Concept B: a faithful main scale with two small sub-dials in the bottom gap."""
    g = G(gid)
    g.body()
    if kind == "water":
        g.scale(200, 200, -120, 120, 8, {0, 2, 4, 6, 8}, 168, 28, 16, 8, 5,
                {0: "40", 2: "60", 4: "80°C", 6: "100", 8: "120"}, 124, 36)
        g.icon("coolant", 200, 112, 1.2)
        sub_dial(g, 138, 300, 46, "oiltemp", "50", "150", "°C", 0.48)
        sub_dial(g, 262, 300, 46, "oil", "0", "6", "bar", 0.52)
        main = -120 + 240 * (86 - 40) / 80
        label = "Water temperature with oil temperature and oil pressure sub-dials"
    else:
        g.scale(200, 200, -120, 120, 6, {0, 2, 4, 6}, 168, 28, 16, 8, 5,
                {0: "0", 2: ".5", 4: "1.0", 6: "1.5"}, 124, 36)
        g.icon("turbo", 200, 112, 1.2)
        g.text(200, 150, "bar", 18, "font-weight:500")
        sub_dial(g, 138, 300, 46, "egt", "1", "9", "×100°C", 0.40)
        sub_dial(g, 262, 300, 46, "battery", "8", "16", "V", 0.76)
        main = -120 + 240 * (0.8 / 1.5)
        label = "Boost with exhaust gas temperature and voltage sub-dials"
    g.needle_at(200, 200, main, 156, 13)
    g.hub(30)
    g.glass()
    return g.svg(size, label)


# ---------------------------------------------------------------- kit layers

def layer_face(gid, size):
    g = G(gid)
    g.body()
    g.scale(200, 200, -120, 120, 8, {0, 2, 4, 6, 8}, 168, 28, 16, 8, 5,
            {0: "40", 2: "60", 4: "80°C", 6: "100", 8: "120"}, 122, 40)
    g.icon("coolant", 200, 112, 1.25)
    return g.svg(size, "Layer 1: face")


def layer_needle(gid, size):
    g = G(gid)
    g.parts.append('<rect x="0" y="0" width="400" height="400" fill="#1a1a1a"></rect>')
    # checkerboard hint for transparency
    for i in range(0, 400, 40):
        for j in range(0, 400, 40):
            if (i + j) // 40 % 2 == 0:
                g.parts.append(f'<rect x="{i}" y="{j}" width="40" height="40" fill="#222222"></rect>')
    g.needle_at(200, 200, 0, 156, 13)
    g.parts.append('<circle cx="200" cy="200" r="5" fill="none" stroke="#ffffff" style="stroke-width:2"></circle>'
                   '<line x1="185" y1="200" x2="215" y2="200" stroke="#ffffff" style="stroke-width:1.5"></line>'
                   '<line x1="200" y1="185" x2="200" y2="215" stroke="#ffffff" style="stroke-width:1.5"></line>')
    return g.svg(size, "Layer 2: needle on transparent background, pivot at centre")


def layer_hub(gid, size):
    g = G(gid)
    g.parts.append('<rect x="0" y="0" width="400" height="400" fill="#1a1a1a"></rect>')
    for i in range(0, 400, 40):
        for j in range(0, 400, 40):
            if (i + j) // 40 % 2 == 0:
                g.parts.append(f'<rect x="{i}" y="{j}" width="40" height="40" fill="#222222"></rect>')
    g.parts.append(f'<defs><linearGradient id="{gid}gl" x1="0" y1="0" x2="1" y2="1">'
                   f'<stop offset="0%" style="stop-color:#ffffff;stop-opacity:0.10"></stop>'
                   f'<stop offset="45%" style="stop-color:#ffffff;stop-opacity:0"></stop></linearGradient></defs>')
    g.hub(30)
    g.glass()
    return g.svg(size, "Layer 3: hub cap and glass glare")


def icon_tile(gid, size, kind):
    g = G(gid)
    g.parts.append('<rect x="0" y="0" width="400" height="400" rx="40" fill="#141615"></rect>')
    g.icon(kind, 200, 200, 5.0)
    return g.svg(size, f"{kind} pictogram")
