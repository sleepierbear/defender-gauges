# Defender 110 Revv gauge faces

Two layouts, two gauges each. The original fuel gauge stays as it is.

## Folders

- `green/` — lit (night) mode: luminous green markings, matching the Rovers North speedo.
- `white/` — daylight or unlit mode: the same files with off-white markings (#e9eee6).
  The glow layer is included but you'll likely leave it off in daylight.

Both folders use the same file names, sizes and positions, so `needle_settings.csv` applies to either.
Needles are red in `green/` and off-white (#f4f1e8) in `white/`, to match the original fuel gauge.
Red zones are red in both.

## Changes in this version (26 Dec 2026)

- Oil temp scale (Three-up engine and Sub-dials water): 10 °C ticks, labelled 50/70/90/110/130/150, in place of
  12.5 °C ticks labelled 50/75/100/125/150, so each minor tick is a round number. Range and red zone (130–150)
  are the same.
- Numerals are now drawn in Arial Narrow (Liberation Sans Narrow on machines without it). The two fonts have
  identical widths, so every label sits where it did; only some digit shapes differ, by a hair.
- Needle images, discs, glow and `needle_settings.csv` are unchanged, so no app settings change.
  For the installed Three-up, re-load only `threeup_engine_base.png` (green and white). Re-loading
  `threeup_turbo_base.png` is optional: its scales are unchanged.

## Earlier changes

- `white/` needles are now off-white. Same size and pivot as before, so no app settings change.
- Numerals are set in from the ticks so none touch, on every scale.
- Three-up: stronger dividers between the three readings.
- Three-up: top-left icon now sits above its unit, mirroring the top-right.
- Needle images, discs, glow and `needle_settings.csv` are unchanged (in `green/` the needle files are identical).
  Re-load only the base and face PNGs, plus the white needles.

## Files

| File | What it is |
|---|---|
| `threeup_engine_base.png` | Three-up engine gauge, bottom layer: dial for water temp, oil temp, oil pressure, no glow, 360 × 360 px |
| `threeup_turbo_base.png` | Three-up turbo gauge, bottom layer: dial for boost, EGT, battery volts, no glow, 360 × 360 px |
| `threeup_needle.png` | Three-up middle layer: the one needle for all six readings (no hub; its root hides under the disc) |
| `threeup_glow.png` | Three-up, second layer: green light spilling out from under the disc, 216 × 216 px, centred on the dial: offset 0, 0. Same file for both gauges |
| `threeup_engine_disc_sheen.png` / `threeup_engine_disc_flat.png` | Three-up engine gauge, top layer: centre disc with side-view emblem, with or without the domed sheen. 126 × 126 px, centred on the dial: offset 0, 0 |
| `threeup_turbo_disc_sheen.png` / `threeup_turbo_disc_flat.png` | Three-up turbo gauge, top layer: centre disc with front-view emblem, with or without the domed sheen. 126 × 126 px, centred on the dial: offset 0, 0 |
| `subdials_water_face.png` | Sub-dials, water temp gauge face (oil temp and oil pressure sub-dials), 360 × 360 px |
| `subdials_egt_face.png` | Sub-dials, EGT gauge face (boost and battery volts sub-dials), 360 × 360 px |
| `subdials_main_needle.png` | Sub-dials main needle, 53 × 168 px |
| `subdials_sub_needle.png` | Sub-dials sub-dial needle, 17 × 58 px |
| `needle_settings.csv` | Pivot, angles and value range for every needle |

## Layer order

- Three-up: base dial (bottom), then the glow, then the three needles, then one centre disc (top): sheen or flat.
- Sub-dials: face (bottom), then the needles. Their hubs are drawn into the needle images.

## Setting up a needle in the Revv app

1. Load the face or base dial as the background at 360 × 360 px. Don't rescale it in the app.
2. Add the needle image for each reading. Every needle image points straight up, with its hub drawn in.
3. Set the needle's pivot inside the image to `needle_pivot_from_image_centre`.
4. Place that pivot on the dial at `pivot_from_dial_centre`.

   All positions are measured from a centre origin, in px, with x to the right and y downwards.
   If the app counts y upwards, flip the sign of every y value.
5. Angles in the CSV are measured clockwise from 12 o'clock, with the needle pointing up at 0°.
   Set the start angle, end angle and direction from the CSV.
6. Map the channel so `value_at_start` sits at the start angle and `value_at_end` at the end angle.

If the app measures angles differently (for example from 3 o'clock, or anticlockwise), convert from the CSV
before entering them: from 3 o'clock, subtract 90°.

## Channel scaling (from Revv)

- Boost sensor: 0.5–4.5 V = −1 to 3 bar (relative). The faces show relative pressure.
- Oil pressure sensor: 0.5–4.5 V = 0–150 psi (about 0–10.3 bar). The face shows 0–6 bar.
- EGT amplifier: 0–5 V = 0–1000 °C.
- Battery volts (2.2 kΩ / 1.0 kΩ divider on the turbo gauge's AIN1): linear, two-point setting
  0 V = −1.6 V, 5 V = 16.0 V. The inputs pull up to 5 V internally, so a single full-scale value won't work.
