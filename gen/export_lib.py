import sys, os, subprocess, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gauges
from gauges import G

def to_png(svg_markup, path, lum, needle='#f2503f', size=None, viewbox=None):
    s = svg_markup.replace('{{lum}}', lum).replace('{{needle}}', needle)
    s = s.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    subprocess.run(['rsvg-convert', '-o', path], input=s.encode(), check=True)

class face_only:
    """Context manager: suppress needles, hubs and the centre disc so only the base face is drawn.
    black=True draws it on a pure black background (the green night set)."""
    def __init__(self, black=False):
        self.black = black
    def __enter__(self):
        self.saved = (G.needle_at, G.hub, gauges.disc_top, G.black)
        G.black = self.black
        G.needle_at = lambda *a, **k: None
        G.hub = lambda *a, **k: None
        gauges.disc_top = lambda *a, **k: None
    def __exit__(self, *e):
        G.needle_at, G.hub, gauges.disc_top, G.black = self.saved
