"""README sample image: the Three-up gauges, night (green, with glow) and day (white, no glow), needles at typical running values.

    python3 readme_sample.py EXPORTDIR DEST.png

Needles are placed from EXPORTDIR/needle_settings.csv, exactly as the app places them. The area outside each
dial is transparent, so the image sits cleanly on light or dark pages."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from composite import build
from PIL import Image, ImageDraw

VALUES = {'Water temp': 88, 'Oil temp': 95, 'Oil pressure': 3.0, 'Boost': 0.8, 'EGT': 420, 'Battery volts': 14.2}
GAP = 24


def dial(folder, rows, gauge):
    # the glow is a dark-mode (green) layer only, as in the how-to
    img = build(folder, rows, 'Three-up', gauge, VALUES, f'threeup_{gauge}_disc_sheen.png', glow=folder.endswith('green'))
    mask = Image.new('L', img.size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0, img.width - 1, img.height - 1), fill=255)
    img.putalpha(mask)
    return img


def main(root, dest):
    with open(os.path.join(root, 'needle_settings.csv'), newline='') as fh:
        rows = list(csv.DictReader(fh))
    tiles = [dial(os.path.join(root, s), rows, g) for s in ('green', 'white') for g in ('engine', 'turbo')]
    w = tiles[0].width
    sheet = Image.new('RGBA', (4 * w + 3 * GAP, w), (0, 0, 0, 0))
    for i, t in enumerate(tiles):
        sheet.alpha_composite(t, (i * (w + GAP), 0))
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    sheet.save(dest, optimize=True)
    print('wrote', dest)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
