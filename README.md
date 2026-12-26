# Defender 110 Revv gauge faces

Custom faces, needles and layers for two Revv 52 mm gauges in a 1997 Defender 110 300Tdi.
Full project context, decisions, wiring and references are in **CLAUDE.md** (Claude Code reads it automatically).

## What to install (macOS)

| What | How | Why |
|---|---|---|
| Homebrew | https://brew.sh | package manager |
| Python 3 | `brew install python` | runs the generator |
| librsvg | `brew install librsvg` | `rsvg-convert` renders the SVGs to PNG |
| fontconfig | `brew install fontconfig` | optional: `fc-list` / `fc-match` to inspect fonts |
| numpy, Pillow, opencv-python-headless | `make venv` (creates `.venv/` from `requirements.txt`) | image maths and the clearance test |
| Liberation Sans Narrow 1.07.4 | copy `fonts/*.ttf` to `~/Library/Fonts/` | the font the installed PNGs were drawn with |

Font notes:
- `fonts/` holds the four Liberation Sans Narrow TTFs from Debian's `fonts-liberation_1.07.4-11_all.deb`
  (https://deb.debian.org/debian/pool/main/f/fonts-liberation/, SHA-256
  `efd381517f958b01969343634ffcbdd60056be7779af84c6f53a005090430204`). The Homebrew cask `font-liberation`
  is version 2.x, which has **no** Narrow face.
- macOS ships real Arial Narrow, and Homebrew's rsvg-convert picks fonts through CoreText, not fontconfig.
  The SVGs ask for 'Barlow Condensed', 'Roboto Condensed', 'Arial Narrow', so on a Mac the numerals render in
  **Arial Narrow** even with Liberation installed. It is metric-compatible: labels land in the same places, with
  slightly different glyph shapes. Faces without text (discs, glow, needles) export byte-for-byte identical to
  `export/defender-gauge-faces.zip`.

## Commands

```
make venv       # once: .venv with the Python packages
make test       # fast unit tests (tests/)
make check      # label clearance: exits 1 if any label is < 4 design units from another marking (~1 min)
make export     # out/: green/ + white/ + CSV + README + zip
make preview    # export, then out/preview.png with needles placed from the CSV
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
- `resources/`: drawings, photos, reference needles, needle settings, history
- `docs/`: install checklist and wiring diagram (copies of the claude.ai pages)
- `canvas/`: source of the claude.ai design canvas boards
- `export/`: the latest delivered export (the files on the gauges)
- `out/`: build output (not kept)

## Licence

Code (`gen/`, `tests/`, `Makefile`, `requirements.txt`) is MIT (`LICENSE`). Faces, drawings, photos and documentation are
CC BY-NC 4.0 (`LICENSE-ART.md`): reuse with credit, non-commercial. Fonts keep their own licence (`fonts/`).
Personal project; not affiliated with Revv, Land Rover or Rovers North.
