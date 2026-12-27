# How To

The complete guide: get the faces, optionally change them, set them up in the Revv app, and calibrate the battery
volts. Every step can be done two ways.

## Two ways to work

**Claude-assisted.** Use [Claude Code](https://claude.com/claude-code) in a copy of this repo. It reads `CLAUDE.md`
(ranges, wiring, calibration, design rules), so it can change the faces, run the checks, export, and work out any
app setting for you. Setup ([quickstart](https://code.claude.com/docs/en/quickstart)):

```
git clone https://github.com/sleepierbear/defender-gauges
cd defender-gauges
claude
```

Claude can't operate the Revv app: you enter the settings in the app yourself, from the values it gives you.

**Manual.** Everything Claude would do is on this page: the commands to run, the files to edit, and a table of
values for every app setting.

Conventions used throughout:
- Positions are in px on the 360 × 360 screen, measured from the dial centre: x to the right, y downwards.
- Angles are degrees clockwise from 12 o'clock. The needle images point straight up (0°).

## 1. Get the faces

**Manual:** download [`export/defender-gauge-faces.zip`](../export/defender-gauge-faces.zip). It has `green/`
(night) and `white/` (day) folders with every layer for both layouts, plus `needle_settings.csv` and this guide.
To build it yourself instead, install the tools listed in the [README](../README.md#what-to-install-macos), then:

```
make venv       # once: Python packages into .venv
make check      # every label must clear every marking (PASS)
make export     # writes out/ and out/defender-gauge-faces.zip
```

**Claude-assisted:** *"Set this machine up to build the faces, run the checks and export them."* Claude installs
what's missing, runs the checks and the export, and compares the result with the delivered zip.

## 2. Customise the faces (optional)

**Manual:**
- **Ranges and red zones:** `SPEC` in `gen/gauges.py` (`lo`, `hi`, `zones`). The Three-up uses `water_c` and
  `volts_c`; the Sub-dials use `water` and `volts`.
- **Ticks and labels:** the scale definitions in `three_up_center()` (Three-up) and `main_subs_v2()` (Sub-dials):
  number of intervals and the label at each tick. Keep each tick a round step.
- **Colours:** `SETS` in `gen/export.py` (marking colour and needle colour per set).
- If you change a range, change `display_min`/`display_max` in `resources/needle_settings.csv` to match (`make test`
  checks this), and the Display range in the app.
- Never redraw or resize the needle images: the app's pivot settings depend on them. Recolour only.
- Then run `make check` (must PASS), `make test`, `make export`, and `make preview` to look at the result.

**Claude-assisted:** describe the change, e.g. *"Start the water temp red zone at 108 °C, re-export, and show me a
preview"* or *"Add an amber night set alongside the green one."* Claude edits the generator and the CSV, runs the
tests and the label check, and shows you a preview before you load anything.

## 3. Set up the Revv app

Enter these settings in the Revv app, in the order of its menus. `needle_settings.csv` holds the same per-meter
values under the same names.

**Claude-assisted:** ask for the values for one meter, e.g. *"Give me every Revv setting for the oil pressure meter
on the Sub-dials water gauge"*, or ask what a setting does. You still type them into the app.

**Manual:** follow the sections below.

### Meters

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

#### Three-up (installed)

| Gauge | Meter | Center X | Center Y | Start Angle | End Angle | Clockwise |
|---|---|---|---|---|---|---|
| Engine | Water temp | 0 | 0 | 253 | 347 | on |
| Engine | Oil temp | 0 | 0 | 107 | 13 | **off** |
| Engine | Oil pressure | 0 | 0 | 227 | 133 | **off** |
| Turbo | Boost | 0 | 0 | 253 | 347 | on |
| Turbo | EGT | 0 | 0 | 107 | 13 | **off** |
| Turbo | Battery volts | 0 | 0 | 227 | 133 | **off** |

Each scale covers 94°. Both top scales rise towards 12 o'clock, so the top-left (water temp, boost) runs
clockwise and the top-right (oil temp, EGT) anticlockwise. The bottom readings (oil pressure, volts) rise left to
right, which is also anticlockwise.

#### Sub-dials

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

### Gauge Colors

Nothing to configure here.

### Images

Light mode is the default config; toggle the moon icon to switch to the dark-mode config. Use `white/` images in
light mode and `green/` in dark mode. Both folders have the same file names, sizes and positions.

#### 3-Up / Thirds
Layers from the bottom: base, glow (dark mode only), the needles, then the centre disc on top.

1. **Base.** Upload the white and green bases (`threeup_<gauge>_base.png`). In light mode set "Show Image" on for
   the white one and off for the green; in dark mode, the reverse. Set both to "Flatten onto background".
2. **Dark mode glow.** Upload `green/threeup_glow.png` (216 × 216, centred: offset 0, 0). It's the green light
   spilling out from under the disc, and the same file serves both gauges. There is no white glow: the daylight set has
   no light ring. Set "Show Image" on in dark mode and
   off in light mode, and set "Flatten onto background", so it sits on the base, under the needles.
3. **Centre disc.** Upload the two discs (`threeup_<gauge>_disc_sheen.png` or `_disc_flat.png`), 126 × 126,
   centred. Same "Show Image" setup as the bases, but set "Flatten onto background" to **No**, so the disc sits
   above the needles and hides their roots.

#### Sub-dials
Upload the white and green faces (`subdials_<gauge>_face.png`). In light mode set "Show Image" on for the white
one and off for the green; in dark mode, the reverse. Set both to "Flatten onto background". The hubs are drawn
into the needle images, so there is no disc layer.

### Fonts

Nothing to configure here.

### Sensors

#### Sensor Type
ADC hardware channel:

| Gauge | Reading | Channel | Type |
|---|---|---|---|
| Engine | Water temp | AIN1 (pin 9) | NTC, Revv sensor curve |
| Engine | Oil temp | AIN2 (pin 1) | NTC, Revv sensor curve |
| Engine | Oil pressure | AIN3 (pin 2) | Linear |
| Turbo | Battery volts | AIN1 (pin 9) | Linear (battery divider) |
| Turbo | EGT | AIN2 (pin 1) | Linear (thermocouple amplifier) |
| Turbo | Boost | AIN3 (pin 2) | Linear |

#### Settings
- Units: as in the table below
- Request Interval: 50 ms

#### Range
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
| Battery volts, Three-up | V | 0 V = −1.6, 5 V = 16.0 (two-point calibration, see step 4) | 11 | 17 |
| Battery volts, Sub-dials | V | same | 10 | 16 |

#### Warnings
Set these where the red zones start on the faces:

| Reading | High Warning | Low Warning |
|---|---|---|
| Water temp | 105 °C | — |
| Oil temp | 130 °C | — |
| Oil pressure | — | 0.5 bar |
| Boost | 1.1 bar | — |
| EGT | 720 °C | — |
| Battery volts | 15 V | 12 V |

### Needle Configuration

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

## 4. Calibrate battery volts

The gauge can't take 12 V on an input, so the battery reaches the turbo gauge's AIN1 (pin 9) through a resistor
divider, and the app turns the pin voltage back into battery volts.

### The divider (as installed)

| Part | From | To |
|---|---|---|
| R1 2.2 kΩ | the turbo gauge's red ignition feed (spliced where it joins pin 13) | pin 9 (AIN1, green wire) |
| R2 1.0 kΩ | pin 9 | the turbo sensor ground bus |

¼ W resistors are enough (about 4 mA; 41 mW in R1). The ignition feed means it draws nothing when parked.

**Check it** with the gauge unplugged and the ignition on. Pin 9 to ground should read about 0.31 × battery
(1.0 / (2.2 + 1.0)), e.g. 3.9 V at 12.5 V.
- About full battery voltage: R2 has no ground.
- About 0.69 × battery: R1 and R2 are swapped.

### Why it needs two points

The gauge's analog inputs pull up to 5 V through about 3.2 kΩ, even on Linear. With the gauge plugged in, that
lifts the pin voltage above what the divider alone gives (measured: 3.8 V unplugged, 4.0 V plugged in). So the
plain divider ratio (Range 0 to 16 V, from 5 V × 3.2) is wrong. Instead, measure two real points and let the
app draw a straight line through them.

### Measure

You need a multimeter, ideally reading to 0.01 V. Take each pair of readings at the same moment, with the
**gauge plugged in and powered**:
- **Battery voltage:** across the battery terminals.
- **Pin voltage:** back-probe the turbo gauge's connector, pin 9 (AIN1, green) to pin 14 (GND, black).

| Point | Condition | Recorded (Dec 2026) |
|---|---|---|
| 1 | ignition on, engine off | battery 12.5 V, pin 9 4.0 V |
| 2 | engine running (charging) | battery 13.91 V, pin 9 4.4 V |

The further apart the two battery voltages, the better: engine off vs running gives about 1.4 V.

### Calculate the Range

**Claude-assisted:** give Claude both pairs of readings, e.g. *"Engine off: battery 12.62 V, pin 9 4.03 V. Running:
battery 14.18 V, pin 9 4.47 V. What Range do I enter for the volts sensor?"* It runs `gen/volts_cal.py` and checks
the result against the divider before you enter it.

**Manual:**

```
make volts-cal B1=12.5 P1=4.0 B2=13.91 P2=4.4
Range min (0 V) = -1.60 V
Range max (5 V) = 16.02 V
```

By hand: slope = (B2 − B1) / (P2 − P1); Range min = B1 − slope × P1; Range max = B1 + slope × (5 − P1).

### Configure

| Setting | Value |
|---|---|
| Sensor Type | ADC hardware channel AIN1 on the turbo gauge, Linear |
| Units | V |
| Range | min −1.6, max 16.0 (from the calculation) |
| Display range | 11–17 (Three-up) or 10–16 (Sub-dials) |
| Warnings | Low 12 V, High 15 V |

### Verify

Compare the gauge with the multimeter at the battery, engine off and running. As installed: 13.9 V running and
about 12.7 V just after shutdown, matching the meter.

- **Precision:** the pin readings matter most. 0.01 V on pin 9 shifts Range min by about 0.35 V, so re-measuring
  both points to two decimals tightens the calibration.
- **Top of the scale:** the input reaches 5 V at about 16 V battery, so the needle can't go past 16 even though the
  Three-up dial runs to 17. For more headroom, change R2 to 820 Ω, then re-measure both points and recalculate.
