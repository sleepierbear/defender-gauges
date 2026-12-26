# Defender 110 Revv gauge faces

Custom faces, needles and layers for two [Revv](https://revvgauge.com) 52 mm digital gauges in a 1997 Land Rover
Defender 110 300Tdi, drawn in the style of the original VDO instruments. A Python generator draws the faces as
SVG and exports the PNG layers that are loaded into the Revv app.

![Three-up faces: engine and turbo gauges, night (green) and day (white)](docs/images/threeup-sample.png)

*The installed "Three-up" layout. Left pair, night: the engine gauge (water temp, oil temp, oil pressure) and the
turbo gauge (boost, exhaust gas temp, battery volts). Right pair: the same in day mode. Needles at typical running
values, placed from `needle_settings.csv` exactly as the app places them.*

![The two Revv gauges installed in the dash next to the original VDO fuel gauge](resources/photos/installed-three-up-2026-12.jpg)

*Installed, December 2026: the two Revv gauges replace the original volts and water gauges; the VDO fuel gauge
on the right stays. (This photo shows the earlier oil temp labels, 50/75/100/125/150.)*

### Alternate layout: Sub-dials

![Sub-dials faces: water and EGT gauges, night (green) and day (white)](docs/images/subdials-sample.png)

*Not installed, but exported alongside the Three-up and set up the same way (see the how-to). A large 160° main
scale with two 240° sub-dials. Water gauge: water temp, with oil temp and oil pressure sub-dials. EGT gauge:
exhaust gas temp, with boost and battery volts sub-dials. Night left, day right; same running values.*

- **Set up the app:** [docs/revv-app-setup.md](docs/revv-app-setup.md), also in the export zip as `HOW-TO.md`.
- **Latest faces:** [export/defender-gauge-faces.zip](export/defender-gauge-faces.zip).
- **Project context, decisions, wiring and references:** [CLAUDE.md](CLAUDE.md).

## What to install (macOS)

| What | How | Why |
|---|---|---|
| Homebrew | https://brew.sh | package manager |
| Python 3 | `brew install python` | runs the generator |
| librsvg | `brew install librsvg` | `rsvg-convert` renders the SVGs to PNG |
| fontconfig | `brew install fontconfig` | optional: `fc-list` / `fc-match` to inspect fonts |
| numpy, Pillow, opencv-python-headless | `make venv` (creates `.venv/` from `requirements.txt`) | image maths and the clearance test |
| Liberation Sans Narrow 1.07.4 | Windows/Linux only: install `fonts/*.ttf` (Windows: right-click, Install; Linux: copy to `~/.local/share/fonts/`, then `fc-cache -f`) | open-source stand-in for Arial Narrow |

### Fonts

The numerals use **Arial Narrow** (`gauges.FONT` asks for 'Arial Narrow', then 'Liberation Sans Narrow').

- **macOS:** Arial Narrow ships with the OS (`/System/Library/Fonts/Supplemental`). Nothing to install.
- **Windows 10/11:** Arial Narrow is not included (it comes with Microsoft Office). It is not in Microsoft's font
  lists: https://learn.microsoft.com/en-us/typography/fonts/windows_11_font_list,
  https://learn.microsoft.com/en-us/typography/fonts/windows_10_font_list. Install Office or the fonts in `fonts/`.
- **Linux:** not included, and not in the Microsoft core fonts package
  (https://en.wikipedia.org/wiki/Core_fonts_for_the_Web). Install the fonts in `fonts/`. fontconfig's
  `30-metric-aliases.conf` also maps 'Arial Narrow' to 'Liberation Sans Narrow'.

Liberation Sans Narrow is the open-source (GPL v2 with font exception, `fonts/LICENSE-liberation-fonts.txt`),
metric-compatible equivalent: identical widths, so every label lands in the same place and only some digit shapes
differ slightly. The installed PNGs before 26 Dec 2026 were drawn in it. The TTFs come from Debian's
`fonts-liberation_1.07.4-11_all.deb` (https://deb.debian.org/debian/pool/main/f/fonts-liberation/, SHA-256
`efd381517f958b01969343634ffcbdd60056be7779af84c6f53a005090430204`). Homebrew's `font-liberation` cask is 2.x,
which has no Narrow face.

## Commands

```
make venv       # once: .venv with the Python packages
make test       # fast unit tests: runcheck pass/fail logic, needle_settings.csv vs generator and needles
make check      # label clearance: exits 1 if any label is < 4 design units from another marking (~1 min)
make export     # out/: green/ + white/ + CSV + README + zip
make preview    # export, then out/preview.png with needles placed from the CSV
make sample     # export, then the README images: docs/images/threeup-sample.png, subdials-sample.png
make volts-cal B1=12.5 P1=4.0 B2=13.91 P2=4.4   # battery volts Range from two readings (see the how-to)
```

`make check` prints the five smallest gaps per face, then PASS or FAIL. Use
`cd gen && ../.venv/bin/python runcheck.py --min-gap N` for another threshold.

## Scale steps

Every tick is a round step, so the minor ticks are easy to read:

| Reading | Three-up | Sub-dials |
|---|---|---|
| Water temp | 5 °C ticks, labels 60/80/100/115 | 5 °C ticks, labels every 10 |
| Oil temp | 10 °C ticks, labels every 20 (50–150) | same |
| Oil pressure | 1 bar | 1 bar |
| Boost | 0.25 bar, labels every 0.5 | same |
| EGT | 100 °C, labels every 200 | same |
| Volts | 1 V, labels every 2 | same |

## Layout

- `gen/`: generator, export and check scripts
- `tests/`: unit tests
- `fonts/`: Liberation Sans Narrow 1.07.4 TTFs
- `resources/needle_settings.csv`: per-meter Revv app settings (columns named after the app's fields)
- `resources/`: drawings, photos, reference needles, the README shipped in the zip
- `docs/`: Revv app setup how-to (`revv-app-setup.md`, shipped in the zip as HOW-TO.md), install checklist and wiring diagram (copies of the claude.ai pages)
- `canvas/`: source of the claude.ai design canvas boards
- `export/`: `defender-gauge-faces.zip` is the latest export; `defender-gauge-faces-2026-12-26-installed.zip` is the
  version loaded before the oil temp change
- `out/`: build output (not kept)

## Licence

Code (`gen/`, `tests/`, `Makefile`, `requirements.txt`) is MIT (`LICENSE`). Faces, drawings, photos and documentation are
CC BY-NC 4.0 (`LICENSE-ART.md`): reuse with credit, non-commercial. Fonts keep their own licence (`fonts/`).
Personal project; not affiliated with Revv, Land Rover or Rovers North.
