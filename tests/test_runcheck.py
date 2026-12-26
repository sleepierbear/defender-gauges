"""Unit tests for gen/runcheck.py's pass/fail logic. The measurement itself is stubbed, so these run in
under a second; `make check` runs the real measurement.   python3 -m unittest discover tests"""
import os, sys, unittest, contextlib, io
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen'))
import runcheck


def fake_cases(gaps):
    """One case per face; each face 'draws' nothing, and the stubbed check returns the given gaps."""
    return [(name, lambda *a: None, ()) for name in gaps]


class RunTests(unittest.TestCase):
    def setUp(self):
        self.orig_check, self.orig_mk = runcheck.C.check, runcheck.mk
        runcheck.mk = lambda fn, *a: None

    def tearDown(self):
        runcheck.C.check, runcheck.mk = self.orig_check, self.orig_mk

    def stub(self, gaps):
        it = iter(gaps.values())
        runcheck.C.check = lambda g, name: next(it)

    def test_all_clear_passes(self):
        gaps = {'a': [(4.25, '75'), (5.1, '2')], 'b': [(6.0, '0')]}
        self.stub(gaps)
        self.assertEqual(runcheck.run(4.0, fake_cases(gaps)), [])

    def test_gap_below_minimum_fails(self):
        gaps = {'a': [(4.25, '75')], 'b': [(3.9, '600'), (6.0, '0')]}
        self.stub(gaps)
        self.assertEqual(runcheck.run(4.0, fake_cases(gaps)), [('b', 3.9, '600')])

    def test_exactly_minimum_passes(self):
        gaps = {'a': [(4.0, '75')]}
        self.stub(gaps)
        self.assertEqual(runcheck.run(4.0, fake_cases(gaps)), [])

    def test_face_without_text_fails(self):
        gaps = {'a': []}
        self.stub(gaps)
        self.assertEqual(runcheck.run(4.0, fake_cases(gaps)), [('a', None, 'no text found')])

    def test_main_exit_codes(self):
        for worst, code in (([(4.25, '75')], 0), ([(1.0, '75')], 1)):
            runcheck.C.check = lambda g, name, w=worst: w
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(runcheck.main([], fake_cases({'a': None})), code)

if __name__ == '__main__':
    unittest.main()
