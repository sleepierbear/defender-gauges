# Defender 110 Revv gauge faces

Two layouts, two gauges each. The original fuel gauge stays as it is.

## Files

| File | What it is |
|---|---|
| `threeup_engine_face.png` | Three-up, engine gauge face (water temp, oil temp, oil pressure), 360 × 360 px |
| `threeup_turbo_face.png` | Three-up, turbo gauge face (boost, EGT, battery volts), 360 × 360 px |
| `threeup_needle.png` | The one needle used for all six Three-up readings, 22 × 108 px |
| `subdials_water_face.png` | Sub-dials, water temp gauge face (oil temp and oil pressure sub-dials), 360 × 360 px |
| `subdials_egt_face.png` | Sub-dials, EGT gauge face (boost and battery volts sub-dials), 360 × 360 px |
| `subdials_main_needle.png` | Sub-dials main needle, 53 × 168 px |
| `subdials_sub_needle.png` | Sub-dials sub-dial needle, 17 × 58 px |
| `needle_settings.csv` | Pivot, angles and value range for every needle |

## Setting up a needle in the Revv app

1. Load the face as the background at 360 × 360 px. Don't rescale it in the app.
2. Add the needle image for each reading. Every needle image points straight up, with its hub drawn in.
3. Set the needle's pivot inside the image to `needle_pivot_in_image`.
4. Place that pivot on the face at `pivot_on_face_px` (x, y from the top-left corner).
5. Angles in the CSV are measured clockwise from 12 o'clock, with the needle pointing up at 0°.
   Set the start angle, end angle and direction from the CSV.
6. Map the channel so `value_at_start` sits at the start angle and `value_at_end` at the end angle.

If the app measures angles differently (for example from 3 o'clock, or anticlockwise), convert from the CSV
before entering them: from 3 o'clock, subtract 90°.

## Channel scaling (from Revv)

- Boost sensor: 0.5–4.5 V = −1 to 3 bar (relative). The faces show relative pressure.
- Oil pressure sensor: 0.5–4.5 V = 0–150 psi (about 0–10.3 bar). The face shows 0–6 bar.
- EGT amplifier: 0–5 V = 0–1000 °C.
- Battery volts (via the 2.0 kΩ / 1.0 kΩ divider): 0–5 V = 0–18.1 V, then trim against a multimeter.
