"""Label clearance test: every text element vs every other visible marking, in design units (400-unit dial).

    python3 runcheck.py [--min-gap N]

Prints the smallest gaps on each face and exits 1 if any face has a gap below MIN_GAP (default 4.0),
so `make check` fails when a label gets too close to a tick. LABEL_GAP in gauges.py is 5; the measured gap
comes out a little smaller because it is taken from anti-aliased pixels."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gauges as G, clearance as C

MIN_GAP = 4.0


def mk(fn, *a):
    cap = {}; orig = G.G.svg
    def grab(self, size, label): cap['g'] = self; return orig(self, size, label)
    G.G.svg = grab
    try:
        fn(*a)
    finally:
        G.G.svg = orig
    return cap['g']


CASES = [('3up engine', G.three_up_center, ('x', 360, 'engine', 'trace')), ('3up turbo', G.three_up_center, ('x', 360, 'turbo', 'front3')),
 ('subs water', G.main_subs_v2, ('x', 360, 'water', 'trace')), ('subs egt', G.main_subs_v2, ('x', 360, 'egt', 'front3')),
 ('single water', G.water, ('x', 360)), ('single egt', G.egt, ('x', 360)), ('single oiltemp', G.oiltemp, ('x', 360)),
 ('single oilpress', G.oilpress, ('x', 360)), ('single volts', G.volts, ('x', 360)), ('single boost', G.boost, ('x', 360)), ('fuel', G.fuel, ('x', 360))]


def run(min_gap=MIN_GAP, cases=CASES):
    """Check every case; return the list of (name, gap, label) that fall below min_gap."""
    failures = []
    for name, fn, a in cases:
        worst = C.check(mk(fn, *a), name)
        if not worst:
            failures.append((name, None, 'no text found'))
            continue
        gap, txt = worst[0]
        if gap < min_gap:
            failures.append((name, gap, txt))
    return failures


def main(argv, cases=CASES):
    min_gap = MIN_GAP
    if '--min-gap' in argv:
        min_gap = float(argv[argv.index('--min-gap') + 1])
    failures = run(min_gap, cases)
    if failures:
        print(f'FAIL: {len(failures)} face(s) below the {min_gap:g}-unit minimum gap:')
        for name, gap, txt in failures:
            print(f'  {name}: {txt}' + (f' = {gap:.2f}' if gap is not None else ''))
        return 1
    print(f'PASS: every label clears every other marking by >= {min_gap:g} design units')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
