"""Checks resources/needle_settings.csv (the Revv app needle settings) against the generator and the reference
needle images, so a wrong value is caught before it reaches the app.   python3 -m unittest discover tests"""
import csv, os, sys, unittest
from PIL import Image
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'gen'))
import gauges

CSV = os.path.join(ROOT, 'resources', 'needle_settings.csv')
NEEDLES = os.path.join(ROOT, 'resources', 'needles-original')
COLUMNS = ['layout', 'gauge', 'meter', 'needle_image', 'center_x', 'center_y', 'start_angle', 'end_angle',
           'clockwise', 'display_min', 'display_max', 'unit', 'needle_pivot_x', 'needle_pivot_y']
PX = 360 / 400  # design units -> px

# Needle images the app is set up with: size and pivot (px from the top left). Must never change.
REF = {'threeup_needle.png': ((11, 148), (5.5, 146.7)),
       'subdials_main_needle.png': ((53, 168), (26.5, 141.4)),
       'subdials_sub_needle.png': ((17, 58), (8.5, 49.5))}

# Geometry as drawn in gauges.py, in design units / degrees clockwise from 12 o'clock.
# Three-up: sectors centred on -60, 60, 180 with half-width 47 (three_up_center); top-right and bottom sectors run anticlockwise.
# Sub-dials: main -80..80 (main_subs_v2); sub-dials -120..120 centred at (122, 278) and (278, 278) (sub_dial_big).
EXPECT = {
    ('Three-up', 'engine', 'Water temp'):    ((0, 0), -107, -13, True, 'water_c'),
    ('Three-up', 'engine', 'Oil temp'):      ((0, 0), 107, 13, False, 'oiltemp'),
    ('Three-up', 'engine', 'Oil pressure'):  ((0, 0), 227, 133, False, 'oilpress'),
    ('Three-up', 'turbo', 'Boost'):          ((0, 0), -107, -13, True, 'boost'),
    ('Three-up', 'turbo', 'EGT'):            ((0, 0), 107, 13, False, 'egt'),
    ('Three-up', 'turbo', 'Battery volts'):  ((0, 0), 227, 133, False, 'volts_c'),
    ('Sub-dials', 'water', 'Water temp'):    ((0, 0), -80, 80, True, 'water'),
    ('Sub-dials', 'water', 'Oil temp'):      ((122 - 200, 278 - 200), -120, 120, True, 'oiltemp'),
    ('Sub-dials', 'water', 'Oil pressure'):  ((278 - 200, 278 - 200), -120, 120, True, 'oilpress'),
    ('Sub-dials', 'egt', 'EGT'):             ((0, 0), -80, 80, True, 'egt'),
    ('Sub-dials', 'egt', 'Boost'):           ((122 - 200, 278 - 200), -120, 120, True, 'boost'),
    ('Sub-dials', 'egt', 'Battery volts'):   ((278 - 200, 278 - 200), -120, 120, True, 'volts'),
}


def rows():
    with open(CSV, newline='') as fh:
        return list(csv.DictReader(fh))


class NeedleSettings(unittest.TestCase):
    def test_columns(self):
        with open(CSV, newline='') as fh:
            self.assertEqual(next(csv.reader(fh)), COLUMNS)

    def test_every_meter_once(self):
        got = sorted((r['layout'], r['gauge'], r['meter']) for r in rows())
        self.assertEqual(got, sorted(EXPECT))

    def test_centre_and_angles_match_generator(self):
        for r in rows():
            (dx, dy), a0, a1, cw, _ = EXPECT[(r['layout'], r['gauge'], r['meter'])]
            with self.subTest(meter=(r['layout'], r['gauge'], r['meter'])):
                self.assertAlmostEqual(float(r['center_x']), dx * PX, places=1)
                self.assertAlmostEqual(float(r['center_y']), dy * PX, places=1)
                self.assertEqual(int(r['start_angle']), a0 % 360)
                self.assertEqual(int(r['end_angle']), a1 % 360)
                self.assertEqual(r['clockwise'], 'yes' if cw else 'no')

    def test_display_range_matches_face(self):
        for r in rows():
            spec = gauges.SPEC[EXPECT[(r['layout'], r['gauge'], r['meter'])][4]]
            with self.subTest(meter=(r['layout'], r['gauge'], r['meter'])):
                self.assertEqual(float(r['display_min']), spec['lo'])
                self.assertEqual(float(r['display_max']), spec['hi'])

    def test_needle_image_and_pivot(self):
        for r in rows():
            (w, h), (px, py) = REF[r['needle_image']]
            with self.subTest(meter=(r['layout'], r['gauge'], r['meter'])):
                with Image.open(os.path.join(NEEDLES, r['needle_image'])) as im:
                    self.assertEqual(im.size, (w, h))
                # 3-decimal fractions: within 0.1 px of the reference pivot
                self.assertLess(abs(float(r['needle_pivot_x']) * w - px), 0.1)
                self.assertLess(abs(float(r['needle_pivot_y']) * h - py), 0.1)


if __name__ == '__main__':
    unittest.main()
