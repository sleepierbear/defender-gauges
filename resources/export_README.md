# Defender 110 Revv gauge faces

Two layouts, two gauges each. The original fuel gauge stays as it is.

## Folders

- `green/` — lit (night) mode: luminous green markings, matching the Rovers North speedo.
- `white/` — daylight or unlit mode: the same files with off-white markings (#e9eee6).

Both folders use the same file names, sizes and positions, so `needle_settings.csv` applies to either.
Needles are red in `green/` and off-white (#f4f1e8) in `white/`, to match the original fuel gauge.
Red zones are red in both. `green/` has a pure black (#000000) background with no glow.

## Changes on 28 Dec 2026

- Night (`green/`) faces now have a pure black background: no green halo, panel tint, face gradient, glass highlight or
  bezel ring, to match the original fuel gauge at night. The Three-up centre discs are plain black too (sheen and
  flat are the same image in `green/`). The thin green section outlines stay.
- **App change needed:** `threeup_glow.png` is gone. Delete it in the app, or set "Show Image" off in dark mode; the
  halo stays if it is left loaded.
- Re-load from `green/`: both `threeup_*_base.png` and your chosen `threeup_*_disc_*.png` (Sub-dials: both faces).
  Needles, `white/` and `needle_settings.csv` are unchanged.

## Changes on 27 Dec 2026 (second update)

- Three-up: each section is now a faintly tinted panel with a dark gap between panels, in place of the thin divider
  lines, so the three readings stand apart more clearly. Re-load `threeup_engine_base.png` and
  `threeup_turbo_base.png` (green and white). No app settings change.
- `white/threeup_glow.png` removed: the light ring has no place on the daylight set. Keep the glow image hidden in
  light mode (or delete the white one if you loaded it). Needles, discs and `green/threeup_glow.png` are unchanged.

## Changes on 27 Dec 2026

- Three-up: the top-right scale (oil temp on the engine gauge, EGT on the turbo gauge) now runs the other way,
  rising anticlockwise from the 3 o'clock side to 12 o'clock. Both top scales now have their high end and red zone
  at the top. Ticks, labels, ranges and red zones are otherwise the same.
- **App change needed** for oil temp and EGT on the Three-up: Start Angle 107, End Angle 13, Clockwise off
  (was 13 / 107 / on). `needle_settings.csv` and `HOW-TO.md` have the new values. Re-load
  `threeup_engine_base.png` and `threeup_turbo_base.png` (green and white). Needle images, discs and glow are
  unchanged; Sub-dials files are unchanged.

## Changes on 26 Dec 2026

- Oil temp scale (Three-up engine and Sub-dials water): 10 °C ticks, labelled 50/70/90/110/130/150, in place of
  12.5 °C ticks labelled 50/75/100/125/150, so each minor tick is a round number. Range and red zone (130–150)
  are the same.
- Numerals are now drawn in Arial Narrow (Liberation Sans Narrow on machines without it). The two fonts have
  identical widths, so every label sits where it did; only some digit shapes differ, by a hair.
- `HOW-TO.md` added. `needle_settings.csv` now uses the app's field names: Needle Pivot X/Y as fractions
  (Three-up 0.5 / 0.991) in place of px offsets; sweep and size columns dropped. Same values, same needle positions.
- Needle images, discs and glow were unchanged, so no app settings changed.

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
| `threeup_engine_base.png` | Three-up engine gauge, bottom layer: dial for water temp, oil temp, oil pressure, 360 × 360 px |
| `threeup_turbo_base.png` | Three-up turbo gauge, bottom layer: dial for boost, EGT, battery volts, 360 × 360 px |
| `threeup_needle.png` | Three-up middle layer: the one needle for all six readings (no hub; its root hides under the disc) |
| `threeup_engine_disc_sheen.png` / `threeup_engine_disc_flat.png` | Three-up engine gauge, top layer: centre disc with side-view emblem, with or without the domed sheen. 126 × 126 px, centred on the dial: offset 0, 0 |
| `threeup_turbo_disc_sheen.png` / `threeup_turbo_disc_flat.png` | Three-up turbo gauge, top layer: centre disc with front-view emblem, with or without the domed sheen. 126 × 126 px, centred on the dial: offset 0, 0 |
| `subdials_water_face.png` | Sub-dials, water temp gauge face (oil temp and oil pressure sub-dials), 360 × 360 px |
| `subdials_egt_face.png` | Sub-dials, EGT gauge face (boost and battery volts sub-dials), 360 × 360 px |
| `subdials_main_needle.png` | Sub-dials main needle, 53 × 168 px |
| `subdials_sub_needle.png` | Sub-dials sub-dial needle, 17 × 58 px |
| `HOW-TO.md` | Complete how-to: get, customise, set up in the Revv app, calibrate volts |
| `needle_settings.csv` | Per-meter app settings: Center X/Y, Start/End Angle, Clockwise, Display range, Needle Pivot X/Y |

## Layer order

- Three-up: base dial (bottom), then the three needles, then one centre disc (top): sheen or flat.
- Sub-dials: face (bottom), then the needles. Their hubs are drawn into the needle images.

## Setting up the Revv app

See `HOW-TO.md`, the complete guide (Claude-assisted and manual): every app setting per meter (centre, angles,
direction, display range, needle pivot), the image layers, sensor channels, ranges, warnings and the battery volts
calibration. `needle_settings.csv` has the same per-meter values,
with columns named after the app's fields.
