# Defender 110 auxiliary gauges (Revv)

Custom faces and needles for two 52 mm Revv digital gauges in Alex's 1997 Land Rover Defender 110 300Tdi,
drawn in the style of the original VDO instruments. The work produces PNG layers that are loaded into the Revv app.

Working standard: accuracy over approximation; test before claiming, no guessing. Personal notes and private
claude.ai links are in `CLAUDE.local.md` (git-ignored, not in the repo).

## Vehicle and hardware

- 1997 Defender 110, 300Tdi engine. Dash has the **Rovers North** VDO kit (roversnorth.com): digital speedo plus
  volts, water and fuel gauges. The volts and water gauges were replaced by the two Revv gauges; the **original VDO fuel gauge stays**.
- **Vendor: Revv (https://revvgauge.com)**: 52 mm round digital gauges, configured in the Revv app.
  Sensors from Revv: boost, oil temperature, water temperature, oil pressure, and Revv's **complete EGT kit**
  (Thermocouple Amplifier Kit with probe). All are fitted and working.
- EGT probe position: exhaust manifold, in the old EGR port (EGR blanking plate), so it is **pre-turbo**.
- Oil temperature and oil pressure senders sit on an oil filter sandwich plate.
- The gauges were installed and powered in Dec 2026, running the Three-up layout; all sensors fitted and working by 26 Dec 2026 (see `resources/photos/installed-three-up-2026-12.jpg`).

### Facts from Revv (their answers by email, Dec 2026)

- Native screen 360 × 360 px. Any image format works (converted to PNG). Resize images externally, because
  in-app scaling loses about 5% quality.
- **Crop needle images tightly.** A full 360 × 360 needle image drops 60 fps to about 15 fps.
- Six analog inputs per gauge: 0–5 V linear or NTC (100 Ω–50 kΩ). Analog input impedance is 3.2 kΩ.
- No CAN data sharing between gauges yet, and no timeframe. Each gauge reads its own sensors.
- Boost sensor: 0.5–4.5 V = −1 to 3 bar relative (0–4 bar absolute). The faces show relative pressure.
- Pressure sensor loom: the +5 V wire is **orange**.
- EGT Thermocouple Amplifier Kit: 0–5 V = 0–1000 °C. Revv first quoted mid-December 2026; the product page
  later said **early to mid January 2027**.
- Battery voltage needs an **external divider**.
- In practice the analog inputs **pull up to 5 V through about 3.2 kΩ**, even on linear mode (measured: pin 9
  3.8 V with the gauge unplugged, 4.0 V plugged in). A divider therefore reads with an offset and needs a
  two-point calibration; a single full-scale value is wrong.

## Wiring (as installed)

Full diagram: "Defender Revv gauge wiring", a private claude.ai artifact (link in `CLAUDE.local.md`;
a copy is in `docs/wiring-diagram.html`). It was worked out in the Claude chat "RevvGauge wiring scheme"
(24 Dec 2026, link in `CLAUDE.local.md`), from Revv's V1 install manual and
16-pin pinout. The install checklist is in `docs/install-checklist.md` (export of the claude.ai doc, 26 Dec 2026).

Each gauge has a Revv 16-pin Molex connector. Seen from the back of the gauge: AIN1 (9) top left, AIN2 (1) top
right, LHT (16) bottom left, CANH (8) bottom right. Check the numbers on the housing.

| Pin | Loom wire | Left gauge · engine | Right gauge · turbo |
|---|---|---|---|
| 13 VIN | red | fused ignition 12 V (Painless, ignition-switched) | same feed |
| 14 GND | black, split in two | leg 1 to chassis behind the dash; leg 2 = engine sensor ground bus | leg 1 chassis; leg 2 = turbo sensor ground bus |
| 15 +5V | orange | oil pressure sensor +5 V | boost sensor +5 V and EGT amp +5 V |
| 16 LIGHT | white/grey | dash-light feed (same as the Carling backlights), for light/dark mode | same |
| 9 AIN1 | green | water temp sensor (NTC+) | battery divider tap |
| 1 AIN2 | brown | oil temp sensor (NTC+) | EGT amp OUT |
| 2 AIN3 | grey | oil pressure sensor OUT | boost sensor OUT |

Leave empty on both: 3, 4, 10 (AIN5, AIN6, AIN4), 5–8 (CAN), 11–12 (outputs).

- Every sensor ground, the EGT amp GND and the divider's R2 go to that gauge's **sensor ground bus**, never to
  the engine or chassis.
- Through the firewall: only the AIN wires, +5 V and the sensor ground legs.
- **Battery divider:** R1 **2.2 kΩ** from the turbo gauge's red ignition feed (spliced where it joins pin 13) to
  pin 9. R2 **1.0 kΩ** from pin 9 to the turbo sensor ground. ¼ W parts are enough (about 4 mA, 41 mW in R1).
  Divider check with the gauge unplugged: pin 9 reads about 0.31 × battery. About full battery voltage means R2
  has no ground; about 0.69 × battery means R1 and R2 are swapped.
- The ignition feed (not a permanent one) means the divider draws nothing when parked.
- Never connect the thermocouple directly to a gauge pin, and never put external voltage on pin 15.
- After install, the coolant and oil pressure readings were swapped in the app; fixed by correcting the engine
  gauge's input assignments.

### App channel settings (as calibrated)

| Reading | Gauge · input | Type | Scaling |
|---|---|---|---|
| Water temp | Engine · AIN1 | NTC | Revv sensor curve |
| Oil temp | Engine · AIN2 | NTC | Revv sensor curve |
| Oil pressure | Engine · AIN3 | Linear | 0.5 V = 0 bar, 4.5 V = 10.34 bar (150 psi); face shows 0–6 bar |
| Boost | Turbo · AIN3 | Linear | 0.5 V = −1 bar, 4.5 V = 3 bar (relative); zero it with the engine off |
| EGT | Turbo · AIN2 | Linear | 0 V = 0 °C, 5 V = 1000 °C; face shows 0–800 °C |
| Volts | Turbo · AIN1 | Linear | **0 V = −1.6 V, 5 V = 16.0 V** (two-point) |

Volts calibration points: 12.5 V battery → 4.0 V on pin 9 (engine off), 13.91 V → 4.4 V (running). Checked
against a multimeter: 13.9 V running, about 12.7 V just after shutdown. The input reaches 5 V at about 16 V
battery, the top of the dial. For more range, change R2 to 820 Ω and redo both points. Readings to two decimal
places would tighten the calibration: 0.01 V on pin 9 shifts the 0 V setting by about 0.35 V.

## 300Tdi ranges and red zones on the faces

| Reading | Scale | Red zone | Basis |
|---|---|---|---|
| Water temp | 60–115 °C | above 105 | Thermostat 88 °C, 15 psi cap; Rovers North normal 198–208 °F (92–98 °C). Alex rarely sees it much above 100 and treats >105 as a major issue, so the scale is extended for resolution |
| Oil temp | 50–150 °C | above 130 | Margin chosen by us |
| Oil pressure | 0–6 bar | below 0.5 | 1.7–3.8 bar when warm |
| Boost | 0–1.5 bar | above 1.1 | Factory max 0.93–1.07 bar at the wastegate T-piece |
| EGT | 0–800 °C, full numbers | above 720 | 720 °C pre-turbo limit |
| Volts (Three-up) | 11–17 V | below 12, above 15 | A127 regulator, 14.4 V |
| Volts (Sub-dials, singles) | 10–16 V | below 12, above 15 | same |

## Design

- Classic Defender/VDO look: matte black face, condensed numerals, ISO-style pictograms, red zones.
- Colours: night set uses luminous green #4fe36a (matches the Rovers North speedo) with red needles #f2503f.
  Daylight/unlit set uses off-white #e9eee6 with **off-white needles #f4f1e8** (matches the fuel gauge).
  Red zones are #c8261b in both sets. The daylight face gradient runs #1e2120 → #0b0c0c; the
  **night (green) background is pure #000000** with no glow, tint or bezel ring (`G.black`). The Three-up **centre disc keeps its
  domed dark-grey look in both sets** (Alex: don't touch it).
- Units: °C and bar.
- **Layouts kept** (in this order):
  1. **Three-up**: three 94° scales around a centre disc, with needles pivoting at the true dial centre under
     the disc. Engine gauge: water temp, oil temp, oil pressure. Turbo gauge: boost, EGT, volts.
     Sections are faintly tinted panels with dark gaps between them (`section_panel`, Alex chose this over divider
     lines, 27 Dec 2026). Layers, bottom to top: base → needles → disc (sheen only; Alex dropped the
     flat version, 28 Dec 2026). No glow layer in either set. **This is the installed layout.**
  2. **Sub-dials**: 160° main scale plus two large 240° sub-dials. Water gauge: oil temp and oil pressure
     sub-dials. EGT gauge: boost and volts sub-dials. Hubs are drawn into the needle images.
  3. **One at a time**: single 240° faces (canvas only, not exported).
- Centre emblems are drawn from **Alex's own drawings** (`resources/drawings/`):
  - side view: a potrace trace of `110-side-view.png`, stored in `gen/trace_raw.json`
  - front view: hand-built vector from `110-front-view-complex.png`, with the snorkel added, solid axle and round diff
- **Land Rover marks:** the emblems are Alex's own Defender drawings. Alex considers adding the real logo to his own 
  gauges acceptable personal, non-commercial use, and may add it himself (e.g. as an extra layer above the disc, centred
  at 0, 0, or in a blank-centre disc). Alex deleted the logo image he had supplied (26 Dec 2026), and it was purged from the git history. The Defender body shape is
  fine: the UK High Court refused
  JLR's shape trademark.
- Rejected along the way (don't bring back): generic car icons ("lost all essence of Defender"), "ENGINE"/"TURBO"
  text labels, strong disc sheen (keep it subtle), concepts B and F, the original layout C, EGT icon options
  (thermometer plus flame was chosen).
- Labels must never touch ticks: `G.scale` fits every numeral from its measured ink box with a gap of
  `LABEL_GAP` = 5 design units, and `gen/runcheck.py` must report every gap ≥ about 4.

## Coordinates and angles (for the Revv app)

- Design space is 400 × 400 units, exported at 360 px (0.9 px per unit). Angles are degrees clockwise from 12 o'clock.
- `needle_settings.csv` uses the Revv app's field names (Alex, 26 Dec 2026): layout, gauge, meter, needle_image,
  center_x, center_y (px from the dial centre, y down), start_angle, end_angle, clockwise (yes/no), display_min,
  display_max, unit, needle_pivot_x, needle_pivot_y (fractions of the image from its top left). Sweep, image
  size and px pivot columns were dropped: the app doesn't take them. `docs/how-to.md` is the human
  how-to with the same values; it ships in the zip as HOW-TO.md. `tests/test_needle_settings.py` checks the CSV
  against the generator geometry, `gauges.SPEC` and the reference needles. The old px pivot columns
  (`needle_pivot_from_image_centre`) were wrong for the app (Alex): it takes Needle Pivot X/Y fractions. Alex confirmed the app conventions:
  angles clockwise from 12 o'clock, Display range = value at start/end angle, Needle X/Y Offset 0, Range = sensor
  calibration.
- The needle images in `resources/needles-original/` are what the app is configured with
  (three-up 11 × 148, sub-dials main 53 × 168, sub 17 × 58). **Keep them pixel-identical**: change only colour
  (`gen/recolour.py`), never re-render the geometry, or every app setting changes.

## Files

```
CLAUDE.md                     this file
CLAUDE.local.md               personal notes and private claude.ai links (git-ignored, local only)
LICENSE, LICENSE-ART.md       MIT for code; CC BY-NC 4.0 for faces, drawings, photos, docs
README.md, Makefile           install list; make venv / test / check / export / preview
requirements.txt, .gitignore  (.venv/ and out/ are ignored)
gen/gauges.py                 SVG generator: G class, scales, icons, SPEC ranges, all layouts, emblems
gen/trace_raw.json            traced side-view emblem path
gen/export_lib.py             rsvg rendering helper, face_only() layer stripping
gen/export.py                 builds green/ and white/ sets (+ --zip)
gen/recolour.py               recolours a needle PNG, keeping alpha and the dark hub
gen/clearance.py, runcheck.py label-clearance test (runcheck exits 1 if any gap < MIN_GAP = 4.0)
gen/composite.py              rebuilds a gauge from exported layers + CSV (verification)
gen/volts_cal.py              battery volts two-point calibration: Range min/max from two readings (make volts-cal)
gen/preview.py                preview sheet of an export folder, needles placed from the CSV
gen/readme_sample.py          README sample images (make sample -> docs/images/threeup-sample.png, subdials-sample.png)
resources/drawings/           Alex's Defender drawings (his own work)
resources/photos/             original dash; installed Three-up gauges (Dec 2026)
resources/needles-original/   reference needle PNGs (red) the app is set up with
resources/needle_settings.csv needle settings for the app
docs/how-to.md                complete how-to, Claude-assisted and manual: get, customise, set up in the Revv app, calibrate volts
docs/install-checklist.md     install checklist (to buy, to check, sources)
docs/wiring-diagram.html      wiring diagram page (pinout, app settings, build notes)
resources/export_README.md    README shipped inside the export zip
tests/test_runcheck.py        unit tests for runcheck's pass/fail logic (measurement stubbed)
tests/test_needle_settings.py needle_settings.csv vs generator geometry, SPEC and reference needles
tests/test_night_faces.py     green set: black background, no greys on Three-up, no glow file; only sheen discs exported
tests/test_volts_cal.py       volts calibration maths, incl. the installed points (-1.6 / 16.0)
fonts/                        Liberation Sans Narrow 1.07.4 TTFs (from Debian fonts-liberation_1.07.4-11) + licence
canvas/project/               source of the design canvas boards (Claude design .dc.html + canvas.json)
export/defender-gauge-faces.zip  latest export (oil temp 10 °C ticks, Arial Narrow, top-right scales reversed,
                              section panels, pure black night set, no glow)
export/defender-gauge-faces-2026-12-26-installed.zip  set loaded on the gauges before that
```

### Build and check

Install list: see README.md. In short: `brew install librsvg` (rsvg-convert), Python 3, `make venv`
(numpy, Pillow, opencv into `.venv/`; the Makefile uses it automatically). Fonts: nothing on macOS; on
Windows/Linux install `fonts/` (Liberation Sans Narrow). Set up on Alex's Mac on 26 Dec 2026 (also fontconfig).

```
make test       # unit tests in tests/ (fast)
make check      # cd gen && runcheck.py: every text element must clear every other marking; exit 1 below 4.0 (~1 min)
make export     # green/ + white/ + CSV + README + zip in out/
make preview    # out/preview.png, needles placed from needle_settings.csv
```

Measured on the Mac (26 Dec 2026, after the oil temp change): `make check` PASS, smallest gap 4.64 (Sub-dials EGT
"bar"); Three-up engine 5.09.

Git: https://github.com/sleepierbear/defender-gauges, created 26 Dec 2026. Commits use the GitHub no-reply email
(repo-local git config). Before going public the history was rewritten: no logo, no Revv screenshots (now in
`../revv-vendor-examples/`), no personal details or private links. Work on branches and open PRs.
Removed 26 Dec 2026 (still in the initial commit if ever needed): `resources/history/` (early generator and
export README) and `resources/previews-history/` (design-iteration previews; `make preview` makes a current one).

The original design/build ran in a Linux sandbox; the canvas boards were published with the claude.ai artifact
tools and are kept here in `canvas/project/` (replace only the `<svg>` gauges when updating a board).
The wiring diagram's own generator script was not kept; edit `docs/wiring-diagram.html` directly.

Fonts (26 Dec 2026): `gauges.FONT` asks for 'Arial Narrow', 'Liberation Sans Narrow', then 'Barlow Condensed',
'Roboto Condensed', sans-serif. Alex chose Arial Narrow as the default (he could not tell the two apart in a
side-by-side sample) with Liberation Sans Narrow 1.07.4 (`fonts/`) as the open-source alternative for non-Mac
machines. Arial Narrow ships with macOS but not with Windows 10/11 or Linux (checked against Microsoft's font
lists and the core fonts package; links in README). The two are metric-compatible, so label positions match.
Before this, the font list started with Barlow/Roboto Condensed, neither of which resolved, and the PNGs
installed until 26 Dec 2026 (`export/defender-gauge-faces-2026-12-26-installed.zip`) were drawn in Liberation
Sans Narrow on Linux. Moving Arial Narrow to the front left the Mac export pixel-identical (it was already
picking Arial Narrow). Homebrew's rsvg-convert resolves fonts through CoreText, so fontconfig settings have no
effect on macOS. Label fitting measures real rendered text, so it adapts to whatever font is used; re-run
`make check` after any font change.

## Online references

- Revv gauges (vendor, specs, app, sensors): https://revvgauge.com
  - V1 install manual and 16-pin pinout: https://revvgauge.com/pages/v1-install#analog (specs are in collapsed
    sections; web fetch misses them, so open the page in a browser or read `/products/<handle>.json`)
  - Thermocouple Amplifier Kit: https://revvgauge.com/products/revvgauge
  - Coolant/oil temperature sensor: https://revvgauge.com/products/revvgauge-coolant-temperature-sensor
  - Oil pressure sensor: https://revvgauge.com/products/revvgauge-oil-pressure-sensor
  - Boost pressure sensor: https://revvgauge.com/products/revvgauge-boost-pressure-sensor
- Rovers North (dash VDO gauge kit, normal temperature range): https://www.roversnorth.com
  - +3 gauge kit instructions: https://www.roversnorth.com/files/Graphics/instructions/RNDSKIT3i.pdf
- 300Tdi oil pressure switch thread (LandyZone): https://www.landyzone.co.uk/land-rover/oil-pressure-switch.110770
- EGT probe in the EGR blanking plate (AULRO): https://www.aulro.com/afvb/technical-chatter/88649-does-look-like-right-stuff-egt-2-print.html
- Design canvas, public: "Defender gauge concepts", https://claude.ai/artifact/FZ9Nkhfnkm5KaYzYbmGRpM
  (boards: Three-up, Sub-dials, One at a time, Kit, Ranges). Edits replace only the SVGs inside each board.
- Install checklist (to buy, to check and set up, sources): `docs/install-checklist.md` (claude.ai link in `CLAUDE.local.md`)
- Wiring diagram: `docs/wiring-diagram.html` (claude.ai link in `CLAUDE.local.md`)
- Claude chats: "RevvGauge wiring scheme" (wiring, install, volts calibration) and this gauge-face design chat

## Status (28 Dec 2026)

- Night set made pure black (Alex: no green halo or light, to look like the real gauges; his night photo showed the
  screen lighting up even dark greys: the bezel ring looked silver). `threeup_glow.png` and `disc_glow` removed.
  Changed: the four green faces only; discs, needles, `white/` and CSV are pixel-identical. A black disc was tried and
  rejected: Alex likes the centre as it is. Thin green section
  outlines kept. Alex needs to re-load the green Three-up bases and delete the glow image in the app.

## Status (27 Dec 2026)

- Three-up section panels replace the divider lines; `white/threeup_glow.png` is no longer exported (Alex: remove
  the light ring from the white gauges). Only the four Three-up base PNGs changed; needles, discs, green glow, CSV
  and Sub-dials are identical. `make check` PASS (Three-up engine 5.05, turbo 5.90).
- Three-up top-right scales (oil temp, EGT) reversed (Alex, 27 Dec 2026): they now rise anticlockwise, 107° → 13°,
  so both top scales peak at 12 o'clock. Set in `three_up_center` (only the -60° sector runs clockwise). App: Start
  107, End 13, Clockwise off. Only the four Three-up base PNGs changed; needles, glow, discs, Sub-dials identical.
  Alex needs to re-load both Three-up bases and change those two meters' angles in the app.

## Status (26 Dec 2026, updated)

- Everything is installed and fully working: both gauges, all sensors including the Revv EGT kit.
- Oil temp scale (Three-up and Sub-dials) changed from 12.5 °C ticks (labels 50/75/100/125/150) to 10 °C ticks
  labelled 50/70/90/110/130/150, so every scale steps evenly. Range, red zone, needles and CSV unchanged.
  In `export/defender-gauge-faces.zip` (26 Dec 2026, Arial Narrow). Only the face/base PNGs changed; needles,
  discs, glow and CSV are pixel-identical to the installed set. To load: `threeup_engine_base.png` (green, white).
- Three-up installed. The latest export adds white needles to the daylight set, keeps labels clear of ticks on
  every scale, strengthens the Three-up dividers, and mirrors the top-left icon/unit to match the top-right.
  Ticks, red zones, needles and CSV are unchanged from the installed version.
- Wired and running; the volts channel is calibrated (two-point, see above).
- Open: optionally re-measure the volts points to two decimals. CAN sharing between gauges is not available from Revv yet. The install checklist may
  still list items that are done (for example the EGT kit and boost tee, both done).
