"""Export the Revv gauge layers (360x360 native) for the Three-up and Sub-dials layouts.

    python3 export.py OUTDIR            -> OUTDIR/green, OUTDIR/white, needle_settings.csv, README.md, HOW-TO.md
    python3 export.py OUTDIR --zip      -> also OUTDIR/defender-gauge-faces.zip

Needles are NOT re-rendered: the installed needle PNGs (resources/needles-original, red) are the
reference, because the Revv app is already set up with their exact sizes and pivots. green/ gets
them unchanged; white/ gets them recoloured to off-white (#f4f1e8). Needs rsvg-convert, numpy, Pillow."""
import sys, os, shutil, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, '..', 'resources')
sys.path.insert(0, HERE)
from export_lib import to_png, face_only
from recolour import recolour
import gauges
from gauges import G

SETS = {'green': ('#4fe36a', '#f2503f'),   # night: green markings, red needles
        'white': ('#e9eee6', '#f4f1e8')}   # day/unlit: white markings, white needles
NEEDLES = ['threeup_needle', 'subdials_main_needle', 'subdials_sub_needle']


def svg_wrap(inner, w, h, vb):
    return f'<svg width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'


def export_set(out, lum, needle):
    G.black = os.path.basename(out.rstrip('/')) == 'green'  # night set: pure black face and disc
    try:
        _export_set(out, lum, needle)
    finally:
        G.black = False


def _export_set(out, lum, needle):
    os.makedirs(out, exist_ok=True)
    for fn in os.listdir(out):  # a layer that is no longer exported must not linger into the zip
        if fn.endswith('.png'):
            os.remove(os.path.join(out, fn))
    with face_only():
        to_png(gauges.three_up_center('te', 360, 'engine', 'trace'), f'{out}/threeup_engine_base.png', lum, needle)
        to_png(gauges.three_up_center('tt', 360, 'turbo', 'front3'), f'{out}/threeup_turbo_base.png', lum, needle)
        to_png(gauges.main_subs_v2('sw', 360, 'water', 'trace'), f'{out}/subdials_water_face.png', lum, needle)
        to_png(gauges.main_subs_v2('se', 360, 'egt', 'front3'), f'{out}/subdials_egt_face.png', lum, needle)
    for n in NEEDLES:
        src = os.path.join(RES, 'needles-original', n + '.png')
        if needle.lower() == '#f2503f':
            shutil.copy(src, f'{out}/{n}.png')
        else:
            recolour(src, f'{out}/{n}.png', needle)
    for kind, em in (('engine', 'trace'), ('turbo', 'front3')):
        for sheen in (True, False):
            g = G('d' + kind[0] + ('s' if sheen else 'f'))
            gauges.disc_top(g, em, sheen=sheen)
            to_png(svg_wrap(''.join(g.parts), 126, 126, '130 130 140 140'),
                   f'{out}/threeup_{kind}_disc_{"sheen" if sheen else "flat"}.png', lum, needle)


if __name__ == '__main__':
    root = sys.argv[1]
    for name, (lum, needle) in SETS.items():
        export_set(os.path.join(root, name), lum, needle)
    shutil.copy(os.path.join(RES, 'needle_settings.csv'), os.path.join(root, 'needle_settings.csv'))
    shutil.copy(os.path.join(RES, 'export_README.md'), os.path.join(root, 'README.md'))
    shutil.copy(os.path.join(HERE, '..', 'docs', 'how-to.md'), os.path.join(root, 'HOW-TO.md'))
    if '--zip' in sys.argv:
        zp = os.path.join(root, 'defender-gauge-faces.zip')
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
            for base in ('README.md', 'HOW-TO.md', 'needle_settings.csv'):
                z.write(os.path.join(root, base), base)
            for name in SETS:
                for fn in sorted(os.listdir(os.path.join(root, name))):
                    z.write(os.path.join(root, name, fn), f'{name}/{fn}')
        print('wrote', zp)
