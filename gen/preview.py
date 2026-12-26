"""Build a preview sheet from an export folder, placing needles exactly as needle_settings.csv says.

    python3 preview.py OUTDIR [water oiltemp oilpress boost egt volts]
Writes OUTDIR/preview.png (top row green, bottom row white)."""
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from composite import build
from PIL import Image
root = sys.argv[1]
vals = [float(v) for v in sys.argv[2:8]] or [105, 100, 2.8, 1.1, 720, 14.2]
V = dict(zip(['Water temp', 'Oil temp', 'Oil pressure', 'Boost', 'EGT', 'Battery volts'], vals))
rows = list(csv.DictReader(open(os.path.join(root, 'needle_settings.csv'))))
tiles = []
for s in ('green', 'white'):
    F = os.path.join(root, s)
    tiles += [build(F, rows, 'Three-up', 'engine', V, 'threeup_engine_disc_sheen.png'),
              build(F, rows, 'Three-up', 'turbo', V, 'threeup_turbo_disc_sheen.png'),
              build(F, rows, 'Sub-dials', 'water', V), build(F, rows, 'Sub-dials', 'egt', V)]
W = Image.new('RGB', (4 * 370 + 10, 2 * 370 + 10), (40, 40, 40))
for k, t in enumerate(tiles):
    W.paste(t.convert('RGB'), (10 + (k % 4) * 370, 10 + (k // 4) * 370))
W.save(os.path.join(root, 'preview.png'))
print('wrote', os.path.join(root, 'preview.png'))
