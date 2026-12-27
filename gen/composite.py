"""Rebuild each gauge from the exported layers and needle_settings.csv, exactly as the app would place them."""
import csv, math, os, sys
from PIL import Image
def place_needle(canvas, needle_path, pivot_img, pivot_dial, angle):
    n = Image.open(needle_path).convert('RGBA')
    w, h = n.size
    # pad so the pivot is the exact centre, then rotate about it
    px, py = w / 2 + pivot_img[0], h / 2 + pivot_img[1]
    R = int(math.ceil(max(math.hypot(px, py), math.hypot(w - px, py), math.hypot(px, h - py), math.hypot(w - px, h - py)))) + 2
    pad = Image.new('RGBA', (2 * R, 2 * R))
    pad.paste(n, (round(R - px), round(R - py)))
    rot = pad.rotate(-angle, resample=Image.BICUBIC, center=(R, R))
    cx, cy = 180 + pivot_dial[0], 180 + pivot_dial[1]
    layer = Image.new('RGBA', canvas.size); layer.paste(rot, (round(cx - R), round(cy - R)))
    return Image.alpha_composite(canvas, layer)
def val_angle(row, v):
    """Needle angle (degrees clockwise from 12 o'clock) for value v, from the app fields in needle_settings.csv."""
    s, e = float(row['start_angle']), float(row['end_angle'])
    cw = row['clockwise'] == 'yes'
    sweep = (e - s) % 360 if cw else (s - e) % 360
    fr = (v - float(row['display_min'])) / (float(row['display_max']) - float(row['display_min']))
    return s + (sweep if cw else -sweep) * fr
def pivot_in_image(path, row):
    """Needle Pivot X/Y (fractions of the image, from the top left) -> px from the image centre."""
    with Image.open(path) as im:
        w, h = im.size
    return ((float(row['needle_pivot_x']) - 0.5) * w, (float(row['needle_pivot_y']) - 0.5) * h)
def build(folder, rows, layout, gauge, values, disc=None, glow=True):
    base = {'Three-up': f'threeup_{gauge}_base.png', 'Sub-dials': f'subdials_{gauge}_face.png'}[layout]
    c = Image.new('RGBA', (360, 360), (0, 0, 0, 255))
    c = Image.alpha_composite(c, Image.open(f'{folder}/{base}').convert('RGBA'))
    if layout == 'Three-up' and glow and os.path.exists(f'{folder}/threeup_glow.png'):
        gl = Image.open(f'{folder}/threeup_glow.png').convert('RGBA'); L = Image.new('RGBA', c.size); L.paste(gl, (180 - 108, 180 - 108)); c = Image.alpha_composite(c, L)
    for r in rows:
        if r['layout'] == layout and r['gauge'] == gauge:
            n = f"{folder}/{r['needle_image']}"
            c = place_needle(c, n, pivot_in_image(n, r), (float(r['center_x']), float(r['center_y'])), val_angle(r, values[r['meter']]))
    if disc:
        d = Image.open(f'{folder}/{disc}').convert('RGBA'); L = Image.new('RGBA', c.size); L.paste(d, (180 - 63, 180 - 63)); c = Image.alpha_composite(c, L)
    return c
