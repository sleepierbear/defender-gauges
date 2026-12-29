"""The green (night) faces have a pure black background: no gradient, tint, glass highlight or glow layer.
Renders the real export, so it needs rsvg-convert.   python3 -m unittest discover tests"""
import os, sys, tempfile, unittest
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen'))
import export
from gauges import G

FACES = ['threeup_engine_base', 'threeup_turbo_base', 'subdials_water_face', 'subdials_egt_face']


def dial_pixels(path):
    """RGB of the pixels inside the bezel ring (design radius 186 -> 167 px)."""
    a = np.array(Image.open(path).convert('RGBA'))
    y, x = np.mgrid[0:360, 0:360]
    inside = a[np.hypot(x - 179.5, y - 179.5) < 167]
    assert (inside[:, 3] == 255).all(), 'dial is not opaque'
    return inside[:, :3]


class NightFaces(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.green, cls.white = (os.path.join(cls.tmp.name, s) for s in ('green', 'white'))
        os.makedirs(cls.green)
        open(os.path.join(cls.green, 'threeup_glow.png'), 'w').close()  # stale layer from an older export
        for path, name in ((cls.green, 'green'), (cls.white, 'white')):
            export.export_set(path, *export.SETS[name])

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_green_background_is_pure_black(self):
        for n in FACES:
            px = dial_pixels(os.path.join(self.green, n + '.png'))
            black = (px == 0).all(axis=1).mean()
            self.assertGreater(black, 0.70, f'{n}: only {black:.0%} of the dial is #000000')

    def test_white_background_keeps_its_gradient(self):
        for n in FACES:
            px = dial_pixels(os.path.join(self.white, n + '.png'))
            self.assertLess((px == 0).all(axis=1).mean(), 0.01, n)

    def test_threeup_night_has_no_grey(self):
        """Every pixel of the Three-up night bases is black, green or red: nothing neutral that would glow."""
        for n in FACES[:2]:
            a = np.array(Image.open(os.path.join(self.green, n + '.png')).convert('RGBA')).astype(int)
            px = a[a[:, :, 3] == 255][:, :3]
            grey = (px.max(axis=1) > 8) & (px.max(axis=1) - px.min(axis=1) < 6)
            self.assertEqual(int(grey.sum()), 0, n)

    def test_night_disc_keeps_its_shading(self):
        """The centre disc stays domed dark grey at night (Alex: don't touch it): lit top left, darker bottom right."""
        for k in ('engine', 'turbo'):
            a = np.array(Image.open(os.path.join(self.green, f'threeup_{k}_disc_sheen.png')).convert('RGB')).astype(int)
            lit, dark = a[25:30, 40:50].mean(), a[105:110, 70:80].mean()  # clear of the emblem
            self.assertGreater(lit, 20, k)
            self.assertGreater(lit, dark + 8, k)

    def test_only_the_sheen_disc_is_exported(self):
        for d in (self.green, self.white):
            self.assertEqual(sorted(f for f in os.listdir(d) if '_disc_' in f),
                             ['threeup_engine_disc_sheen.png', 'threeup_turbo_disc_sheen.png'])

    def test_no_glow_layer_and_same_files_in_both_sets(self):
        self.assertNotIn('threeup_glow.png', os.listdir(self.green))
        self.assertEqual(sorted(os.listdir(self.green)), sorted(os.listdir(self.white)))

    def test_black_mode_does_not_leak(self):
        self.assertFalse(G.black)


if __name__ == '__main__':
    unittest.main()
