"""Measure the real rendered gap (design units, 400-unit dial) between every text element
and every other marking on a face. Needles, hubs, glow, glass and the face background are ignored."""
import re, subprocess, sys, io
import numpy as np, cv2
from PIL import Image
SC = 4  # render at 1600 px for 0.25-unit precision

def classify(p):
    if p.startswith('<text'): return 'text'
    if 'stop-color:#1e2120' in p or 'gl)"' in p or 'stroke-width:4;stroke-opacity' in p: return 'bg'
    if 'fill="{{needle}}"' in p or 'fill="#0a0a0a"' in p or 'stroke="#262626"' in p: return 'needle'
    return 'mark'

def render(parts):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 400 400">' % (400*SC, 400*SC)
           + '<rect x="0" y="0" width="400" height="400" fill="#000000"></rect>'
           + ''.join(parts).replace('{{lum}}', '#ffffff').replace('{{needle}}', '#ffffff') + '</svg>')
    png = subprocess.run(['rsvg-convert'], input=svg.encode(), capture_output=True, check=True).stdout
    a = np.array(Image.open(io.BytesIO(png)).convert('L'))
    return a > 36   # visible marking; dark fills (#050505-#1b1e1d) do not count

def check(g, name, verbose=False):
    parts = g.parts
    cls = [classify(p) for p in parts]
    # disc / sub-dial fills are dark: count their outline only by rendering them; dark fills still have alpha so they count as solid
    texts = [i for i, c in enumerate(cls) if c == 'text']
    worst = []
    for i in texts:
        others = [p for j, p in enumerate(parts) if j != i and cls[j] in ('mark', 'text')]
        m_o = render(others)
        m_t = render([parts[i]])
        dist = cv2.distanceTransform((~m_o).astype(np.uint8), cv2.DIST_L2, 5)
        gap = float(dist[m_t].min()) / SC if m_t.any() else 99
        txt = re.search(r'>([^<]*)</text>', parts[i]).group(1)
        worst.append((gap, txt))
    worst.sort()
    if not worst:
        print(f'{name:28s} no text elements')
        return worst
    print(f'{name:28s} min gap {worst[0][0]:5.2f}  worst: ' + ', '.join(f'{t}={v:.1f}' for v, t in worst[:5]))
    return worst
