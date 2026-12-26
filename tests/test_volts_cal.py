"""Tests for gen/volts_cal.py (two-point battery volts calibration).   python3 -m unittest discover tests"""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen'))
from volts_cal import calibrate


class Calibrate(unittest.TestCase):
    def test_installed_calibration(self):
        # Points recorded in CLAUDE.md: 12.5 V -> 4.0 V (engine off), 13.91 V -> 4.4 V (running); app set -1.6 / 16.0
        lo, hi, m = calibrate(12.5, 4.0, 13.91, 4.4)
        self.assertAlmostEqual(lo, -1.6, places=2)
        self.assertAlmostEqual(round(hi, 1), 16.0)
        self.assertAlmostEqual(m, 3.525, places=3)

    def test_line_passes_through_both_points(self):
        lo, hi, _ = calibrate(12.62, 4.03, 14.18, 4.47)
        for b, p in ((12.62, 4.03), (14.18, 4.47)):
            self.assertAlmostEqual(lo + (hi - lo) * p / 5, b, places=9)

    def test_order_of_points_does_not_matter(self):
        self.assertEqual([round(v, 9) for v in calibrate(12.5, 4.0, 13.91, 4.4)],
                         [round(v, 9) for v in calibrate(13.91, 4.4, 12.5, 4.0)])

    def test_same_pin_voltage_rejected(self):
        with self.assertRaises(ValueError):
            calibrate(12.5, 4.0, 13.9, 4.0)

    def test_sensitivity_note(self):
        # README/how-to claim: 0.01 V on pin 9 shifts the 0 V setting by about 0.35 V
        lo1, _, _ = calibrate(12.5, 4.0, 13.91, 4.4)
        lo2, _, _ = calibrate(12.5, 4.0, 13.91, 4.41)
        self.assertAlmostEqual(abs(lo2 - lo1), 0.35, delta=0.02)


if __name__ == '__main__':
    unittest.main()
