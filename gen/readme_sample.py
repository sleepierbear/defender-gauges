"""README sample images, night (green) and day (white), needles at typical running values:
  threeup-sample.png   the installed Three-up layout: engine and turbo gauges (glow in night mode only)
  subdials-sample.png  the alternate Sub-dials layout: water and EGT gauges

    python3 readme_sample.py EXPORTDIR OUTDIR

Needles are placed from EXPORTDIR/needle_settings.csv, exactly as the app places them. The area outside each
dial is transparent, so the image sits cleanly on light or dark pages."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from composite import build
from PIL import Image, ImageDraw

VALUES = {'Water temp': 88, 'Oil temp': 95, 'Oil pressure': 3.0, 'Boost': 0.8, 'EGT': 420, 'Battery volts': 14.2}
GAP = 24


def masked(img):
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, img.width - 1, img.height - 1), fill=255)
    img.putalpha(mask)
    return img


def threeup(folder, rows, gauge):
    # the glow is a dark-mode (green) layer only, as in the how-to
    return masked(build(folder, rows, 'Three-up', gauge, VALUES, f'threeup_{gauge}_disc_sheen.png',
                        glow=folder.endswith('green')))


def subdials(folder, rows, gauge):
    return masked(build(folder, rows, 'Sub-dials', gauge, VALUES))


def sheet(tiles, dest):
    w = tiles[0].width
    out = Image.new('RGBA', (len(tiles) * w + (len(tiles) - 1) * GAP, w), (0, 0, 0, 0))
    for i, t in enumerate(tiles):
        out.alpha_composite(t, (i * (w + GAP), 0))
    out.save(dest, optimize=True)
    print('wrote', dest)


def main(root, outdir):
    with open(os.path.join(root, 'needle_settings.csv'), newline='') as fh:
        rows = list(csv.DictReader(fh))
    os.makedirs(outdir, exist_ok=True)
    sets = [os.path.join(root, s) for s in ('green', 'white')]
    sheet([threeup(f, rows, g) for f in sets for g in ('engine', 'turbo')], os.path.join(outdir, 'threeup-sample.png'))
    sheet([subdials(f, rows, g) for f in sets for g in ('water', 'egt')], os.path.join(outdir, 'subdials-sample.png'))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
