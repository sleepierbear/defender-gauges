# Revv app setup (How To)

How to set up the Revv app for these faces, in the order of the app's menus. Every value the app needs is on
this page. `needle_settings.csv` holds the same per-meter values, under the same names, for the preview tools.

Conventions used throughout:
- Positions are in px on the 360 × 360 screen, measured from the dial centre: x to the right, y downwards.
- Angles are degrees clockwise from 12 o'clock. The needle images point straight up (0°).

# Meters

Set up one meter for each reading, and connect it to its sensor in `Attached sensor`.

Set these the same on every meter:

| Setting | Value | Why |
|---|---|---|
| Radius | 360 px | pushes the app's own meter graphic off the screen, so only the faces show |
| Arc Width | 0 | hides the app's arc |

Set these per meter (tables below):

| Setting | Where | What it means |
|---|---|---|
| Center X, Center Y | Meters → $NAME Positioning | where the needle pivots, from the dial centre. 0, 0 for every needle that pivots at the middle of the screen; the Sub-dials' small needles pivot at the centre of their sub-dial |
| Gauge Start Angle | Meters → $NAME Angles | needle angle at the lowest value on the scale |
| Gauge End Angle | Meters → $NAME Angles | needle angle at the highest value |
| Clockwise Direction | Meters → $NAME Settings | on if the needle moves clockwise as the value rises |

The app works out the sweep from the start and end angles, so there is nothing else to enter.

### Three-up (installed)

| Gauge | Meter | Center X | Center Y | Start Angle | End Angle | Clockwise |
|---|---|---|---|---|---|---|
| Engine | Water temp | 0 | 0 | 253 | 347 | on |
| Engine | Oil temp | 0 | 0 | 13 | 107 | on |
| Engine | Oil pressure | 0 | 0 | 227 | 133 | **off** |
| Turbo | Boost | 0 | 0 | 253 | 347 | on |
| Turbo | EGT | 0 | 0 | 13 | 107 | on |
| Turbo | Battery volts | 0 | 0 | 227 | 133 | **off** |

Each scale covers 94°. The bottom readings (oil pressure, volts) rise left to right, which is anticlockwise.

### Sub-dials

| Gauge | Meter | Center X | Center Y | Start Angle | End Angle | Clockwise |
|---|---|---|---|---|---|---|
| Water | Water temp (main) | 0 | 0 | 280 | 80 | on |
| Water | Oil temp (left sub-dial) | −70.2 | 70.2 | 240 | 120 | on |
| Water | Oil pressure (right sub-dial) | 70.2 | 70.2 | 240 | 120 | on |
| EGT | EGT (main) | 0 | 0 | 280 | 80 | on |
| EGT | Boost (left sub-dial) | −70.2 | 70.2 | 240 | 120 | on |
| EGT | Battery volts (right sub-dial) | 70.2 | 70.2 | 240 | 120 | on |

The main scale covers 160° and the sub-dials 240°, both passing through 12 o'clock. Center Y 70.2 means 70.2 px
below the dial centre; if a sub-dial needle shows above the middle instead, flip the sign.

# Gauge Colors

Nothing to configure here.

# Images

Light mode is the default config; toggle the moon icon to switch to the dark-mode config. Use `white/` images in
light mode and `green/` in dark mode. Both folders have the same file names, sizes and positions.

## 3-Up / Thirds
1. Upload the white and green bases (`threeup_<gauge>_base.png`). In light mode set "Show Image" on for the white
   one and off for the green; in dark mode, the reverse. Set both to "Flatten onto background".
2. Upload the two centre discs (`threeup_<gauge>_disc_sheen.png` or `_disc_flat.png`). Same "Show Image" setup as
   the bases, but set "Flatten onto background" to **No**, so the disc sits above the needles and hides their roots.
3. Optional: `threeup_glow.png` (216 × 216, centred) for a green glow around the disc in dark mode. It sits under
   the needles: set "Flatten onto background".

## Sub-dials
Upload the white and green faces (`subdials_<gauge>_face.png`). In light mode set "Show Image" on for the white
one and off for the green; in dark mode, the reverse. Set both to "Flatten onto background". The hubs are drawn
into the needle images, so there is no disc layer.

# Fonts

Nothing to configure here.

# Sensors

## Sensor Type
ADC hardware channel:

| Gauge | Reading | Channel | Type |
|---|---|---|---|
| Engine | Water temp | AIN1 (pin 9) | NTC, Revv sensor curve |
| Engine | Oil temp | AIN2 (pin 1) | NTC, Revv sensor curve |
| Engine | Oil pressure | AIN3 (pin 2) | Linear |
| Turbo | Battery volts | AIN1 (pin 9) | Linear (battery divider) |
| Turbo | EGT | AIN2 (pin 1) | Linear (thermocouple amplifier) |
| Turbo | Boost | AIN3 (pin 2) | Linear |

## Settings
- Units: as in the table below
- Request Interval: 50 ms

## Range
- **Range** (min, max): the sensor's calibration, i.e. the value at the bottom and top of its voltage span.
- **Display range** (min, max): the value at the needle's start and end angle. It must match the printed scale,
  or the needle won't line up with the numbers.

| Reading | Units | Range | Display range min | Display range max |
|---|---|---|---|---|
| Water temp | °C | Revv sensor curve | 60 | 115 |
| Oil temp | °C | Revv sensor curve | 50 | 150 |
| Oil pressure | bar | 0.5 V = 0, 4.5 V = 10.34 (150 psi) | 0 | 6 |
| Boost | bar | 0.5 V = −1, 4.5 V = 3 (relative; zero it with the engine off) | 0 | 1.5 |
| EGT | °C | 0 V = 0, 5 V = 1000 | 0 | 800 |
| Battery volts, Three-up | V | 0 V = −1.6, 5 V = 16.0 (two-point calibration) | 11 | 17 |
| Battery volts, Sub-dials | V | same | 10 | 16 |

## Warnings
Set these where the red zones start on the faces:

| Reading | High Warning | Low Warning |
|---|---|---|
| Water temp | 105 °C | — |
| Oil temp | 130 °C | — |
| Oil pressure | — | 0.5 bar |
| Boost | 1.1 bar | — |
| EGT | 720 °C | — |
| Battery volts | 15 V | 12 V |

# Needle Configuration

| Setting | Value | What it means |
|---|---|---|
| Needle X Offset, Needle Y Offset | 0 | the pivot is already placed by the meter's Center X/Y |
| Needle Scale | 1 (100 %) | the images are made at the gauge's native size; scaling in the app softens them |
| Needle Angle Offset | 0 | the images point straight up |
| Needle Pivot X, Needle Pivot Y | per image, below | the point the needle turns about, as a fraction of the image's width and height from its top left |

| Needle image | Size (px) | Used by | Needle Pivot X | Needle Pivot Y |
|---|---|---|---|---|
| `threeup_needle.png` | 11 × 148 | all six Three-up meters | 0.5 | 0.991 |
| `subdials_main_needle.png` | 53 × 168 | Sub-dials main: water temp, EGT | 0.5 | 0.842 |
| `subdials_sub_needle.png` | 17 × 58 | Sub-dials sub-dials: oil temp, oil pressure, boost, volts | 0.5 | 0.853 |

The Three-up pivot is almost at the bottom of the image (146.7 px down) because that needle has no hub: its root
hides under the centre disc. The Sub-dials needles have their hub drawn in, so the pivot is the hub's centre.

Example, EGT on the Sub-dials (main needle): Center X 0, Center Y 0, Start Angle 280, End Angle 80, Clockwise on,
Display range 0–800 °C, Needle Pivot X 0.5, Needle Pivot Y 0.84.
