# Revv app setup (How To)

How to configure the Revv app for these faces. Section names follow the app's menus. Values come from
`resources/needle_settings.csv` and the calibrated channel settings in `CLAUDE.md`. Alex's worked example was
EGT on the Sub-dials layout.

Items marked **(confirm)** are inferred from the project data, not read off the app. Check them against your
working setup and correct this page.

# Meters

Set up a meter for each sensor, and connect it to that sensor in `Attached sensor`.

## Positioning
Set the radius to 360 px so the app's own meter is pushed off the screen and doesn't show.

- Center X: `pivot_from_dial_centre` x
- Center Y: `pivot_from_dial_centre` y (the CSV counts y downwards; flip the sign if the app counts upwards)

## Arc
Set Arc Width to 0 to hide it.

## Angles and direction
- Meters → $NAME Angles → Gauge Start Angle
- Meters → $NAME Angles → Gauge End Angle
- Meters → $NAME Settings → Clockwise Direction (on/off)

Angles are degrees clockwise from 12 o'clock, as in the CSV **(confirm the app uses the same zero)**.

### Three-up (installed)

| Gauge | Meter | Center X, Y | Start angle | End angle | Clockwise |
|---|---|---|---|---|---|
| Engine | Water temp | 0, 0 | 253 | 347 | on |
| Engine | Oil temp | 0, 0 | 13 | 107 | on |
| Engine | Oil pressure | 0, 0 | 227 | 133 | **off** |
| Turbo | Boost | 0, 0 | 253 | 347 | on |
| Turbo | EGT | 0, 0 | 13 | 107 | on |
| Turbo | Volts | 0, 0 | 227 | 133 | **off** |

Each meter sweeps 94°. The bottom readings (oil pressure, volts) run anticlockwise so their values rise left to right.

### Sub-dials

| Gauge | Meter | Center X, Y | Start angle | End angle | Clockwise |
|---|---|---|---|---|---|
| Water | Water temp (main) | 0, 0 | 280 | 80 | on |
| Water | Oil temp (left sub) | −70.2, 70.2 | 240 | 120 | on |
| Water | Oil pressure (right sub) | 70.2, 70.2 | 240 | 120 | on |
| EGT | EGT (main) | 0, 0 | 280 | 80 | on |
| EGT | Boost (left sub) | −70.2, 70.2 | 240 | 120 | on |
| EGT | Volts (right sub) | 70.2, 70.2 | 240 | 120 | on |

The main scale sweeps 160° through 12 o'clock and the sub-dials sweep 240°, both through 0°.

# Gauge Colors

Nothing to configure here.

# Images

Light mode is the default config; toggle the moon icon to switch to the dark-mode config. Images go in
`white/` for light mode and `green/` for dark mode, with the same file names, sizes and positions.

## 3-Up / Thirds
1. Upload the white and green bases (`threeup_<gauge>_base.png`). In light mode set "Show Image" on for the white
   one and off for the green; in dark mode, the reverse. Set both to "Flatten onto background".
2. Upload the two centre discs (`threeup_<gauge>_disc_sheen.png` or `_disc_flat.png`). Same "Show Image" setup as
   the bases, but set "Flatten onto background" to **No**, so the disc sits above the needles and hides their roots.
3. Optional: `threeup_glow.png` (216 × 216, centred) for the green glow around the disc in dark mode. It sits
   under the needles, so "Flatten onto background" **(confirm)**.

## Sub-dials
Upload the white and green faces (`subdials_<gauge>_face.png`). In light mode set "Show Image" on for the white
one and off for the green; in dark mode, the reverse. Set both to "Flatten onto background". The hubs are drawn
into the needle images, so there is no disc layer.

# Fonts

Nothing to configure here.

# Sensors

## Sensor type
ADC hardware channel:

| Gauge | Reading | Channel | Type |
|---|---|---|---|
| Engine | Water temp | AIN1 (pin 9) | NTC, Revv sensor curve |
| Engine | Oil temp | AIN2 (pin 1) | NTC, Revv sensor curve |
| Engine | Oil pressure | AIN3 (pin 2) | Linear |
| Turbo | Volts | AIN1 (pin 9) | Linear (battery divider) |
| Turbo | EGT | AIN2 (pin 1) | Linear (thermocouple amplifier) |
| Turbo | Boost | AIN3 (pin 2) | Linear |

## Settings
- Units: °C, bar or V (below)
- Request Interval: 50 ms

## Range
- **Range**: what the sensor reads across its voltage span. For linear sensors that is the calibration below
  **(confirm this is the field the calibration goes in)**.
- **Display range**: the ends of the printed scale. It must match the face, or the needle won't line up with the
  numbers.

| Reading | Unit | Range (sensor) | Display range (face) |
|---|---|---|---|
| Water temp | °C | Revv sensor curve | 60–115 |
| Oil temp | °C | Revv sensor curve | 50–150 |
| Oil pressure | bar | 0.5 V = 0, 4.5 V = 10.34 (150 psi) | 0–6 |
| Boost | bar | 0.5 V = −1, 4.5 V = 3 (relative; zero it with the engine off) | 0–1.5 |
| EGT | °C | 0 V = 0, 5 V = 1000 | 0–800 |
| Volts, Three-up | V | 0 V = −1.6, 5 V = 16.0 (two-point calibration) | 11–17 |
| Volts, Sub-dials | V | same | 10–16 |

## Warnings
Set these to where the red zones start on the faces:

| Reading | High warning | Low warning |
|---|---|---|
| Water temp | 105 °C | — |
| Oil temp | 130 °C | — |
| Oil pressure | — | 0.5 bar |
| Boost | 1.1 bar | — |
| EGT | 720 °C | — |
| Volts | 15 V | 12 V |

# Needle Configuration

| Setting | Three-up (`threeup_needle.png`, 11 × 148) | Sub-dials main (53 × 168) | Sub-dials sub (17 × 58) |
|---|---|---|---|
| Needle X Offset | 0 **(confirm)** | 0 **(confirm)** | 0 **(confirm)** |
| Needle Y Offset | 0 **(confirm)** | 0 **(confirm)** | 0 **(confirm)** |
| Needle Scale | 1 (100 %): images are at native size | 1 | 1 |
| Needle Angle Offset | 0 (images point straight up) | 0 | 0 |
| Needle Pivot X | 0.5 | 0.5 | 0.5 |
| Needle Pivot Y | 0.991 | 0.842 | 0.853 |

Needle Pivot X/Y are fractions of the image width and height, measured from the top left:
Pivot Y = (height / 2 + pivot y from the image centre) / height. For example, the Three-up needle's pivot is
72.7 px below its centre: (74 + 72.7) / 148 = 0.991.

Example, EGT on the Sub-dials (main needle): Needle Pivot X 0.5, Needle Pivot Y 0.84, Angle Offset 0, Center
X 0, Center Y 0, Start Angle 280, End Angle 80, Clockwise on.
