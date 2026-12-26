"""Battery volts calibration for the Revv app (two-point, linear).

    python3 volts_cal.py BATT1 PIN1 BATT2 PIN2

BATTn: battery voltage on a multimeter. PINn: voltage on the turbo gauge's pin 9 (AIN1) at the same moment, measured
with the gauge plugged in and powered. Prints the Range to enter on the Volts sensor: the battery voltage the input
would read at 0 V and at 5 V.

Why two points: the analog inputs pull up to 5 V through about 3.2 kOhm, which adds an offset to the divider
(R1 2.2 kOhm, R2 1.0 kOhm), so a single full-scale value is wrong. A straight line through two real readings
absorbs both the divider ratio and the offset."""
import sys


def calibrate(b1, p1, b2, p2):
    """Return (range_min, range_max, slope): battery volts at 0 V and 5 V on the pin, and volts per pin volt."""
    if abs(p2 - p1) < 1e-9:
        raise ValueError('the two pin voltages must differ: take one point engine off and one running')
    m = (b2 - b1) / (p2 - p1)
    return b1 - m * p1, b1 + m * (5.0 - p1), m


def main(argv):
    if len(argv) != 4:
        print(__doc__)
        return 2
    b1, p1, b2, p2 = map(float, argv)
    lo, hi, m = calibrate(b1, p1, b2, p2)
    print(f'Range min (0 V) = {lo:.2f} V')
    print(f'Range max (5 V) = {hi:.2f} V')
    print(f'{m:.3f} battery volts per pin volt; the input reaches 5 V (top of its range) at {hi:.1f} V battery')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
