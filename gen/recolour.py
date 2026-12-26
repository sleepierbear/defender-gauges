import numpy as np
from PIL import Image
RED = np.array([0xf2, 0x50, 0x3f], float)
def recolour(src, dst, new_hex):
    new = np.array([int(new_hex[i:i+2], 16) for i in (1, 3, 5)], float)
    a = np.array(Image.open(src).convert('RGBA')).astype(float)
    rgb, al = a[..., :3], a[..., 3:]
    t = np.clip((rgb[..., 0] - rgb[..., 1]) / (RED[0] - RED[1]), 0, 1)[..., None]   # share of needle colour; hub is neutral grey
    grey = np.where(t < 0.999, (rgb[..., 1:2] - t * RED[1]) / np.maximum(1 - t, 1e-3), 0)
    out = t * new + (1 - t) * grey
    Image.fromarray(np.concatenate([np.clip(out, 0, 255), al], -1).round().astype(np.uint8)).save(dst)
