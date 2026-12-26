"""Rebuild each gauge from the exported layers and needle_settings.csv, exactly as the app would place them."""
import csv, math, sys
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
    s, e, d = float(row['start_angle_deg']), float(row['end_angle_deg']), row['direction']
    fr = (v - float(row['value_at_start'])) / (float(row['value_at_end']) - float(row['value_at_start']))
    sw = float(row['sweep_deg'])
    return s + (sw if d == 'clockwise' else -sw) * fr
def pair(s): return tuple(float(x) for x in s.split(','))
def build(folder, rows, layout, gauge, values, disc=None):
    base = {'Three-up': f'threeup_{gauge}_base.png', 'Sub-dials': f'subdials_{gauge}_face.png'}[layout]
    c = Image.new('RGBA', (360, 360), (0, 0, 0, 255))
    c = Image.alpha_composite(c, Image.open(f'{folder}/{base}').convert('RGBA'))
    if layout == 'Three-up':
        gl = Image.open(f'{folder}/threeup_glow.png').convert('RGBA'); L = Image.new('RGBA', c.size); L.paste(gl, (180 - 108, 180 - 108)); c = Image.alpha_composite(c, L)
    for r in rows:
        if r['layout'] == layout and r['gauge'] == gauge:
            c = place_needle(c, f"{folder}/{r['needle_image']}", pair(r['needle_pivot_from_image_centre']), pair(r['pivot_from_dial_centre']), val_angle(r, values[r['reading']]))
    if disc:
        d = Image.open(f'{folder}/{disc}').convert('RGBA'); L = Image.new('RGBA', c.size); L.paste(d, (180 - 63, 180 - 63)); c = Image.alpha_composite(c, L)
    return c
