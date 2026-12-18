"""Build the Plateful app files into the repo root (the folder above src/).
Usage: python3 build.py   (needs Pillow for the icons)"""
import sys
from PIL import Image, ImageDraw

import os, json, shutil, datetime
root = os.path.dirname(os.path.abspath(__file__))
VERSION = open(root + '/version.txt').read().strip()
assert VERSION.count('.') == 2 and all(p.isdigit() for p in VERSION.split('.')), VERSION
tpl = open(root + '/template.html', encoding='utf8').read().replace('__APP_VERSION__', VERSION)
out = os.path.dirname(root)
os.makedirs(out, exist_ok=True)
open(out + '/index.html', 'w', encoding='utf8').write(tpl)
sw = open(root + '/sw.js', encoding='utf8').read().replace('__APP_VERSION__', VERSION)
open(out + '/sw.js', 'w', encoding='utf8').write(sw)
json.dump({'version': VERSION, 'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}, open(out + '/version.json', 'w'))
for f in ('manifest.webmanifest',):
    shutil.copy(root + '/' + f, out + '/' + f)

INK, PAPER, WARN = (20, 24, 26), (244, 245, 243), (251, 179, 21)

def icon(size):
    # full-bleed square: iOS and Android apply their own mask, so keep the art inside the middle 60%
    s = size * 4
    im = Image.new('RGB', (s, s), INK)
    d = ImageDraw.Draw(im)
    box = s * 0.60
    x0 = (s - box) / 2
    widths = [2, 1, 3, 1, 2, 1, 4, 1, 2, 3, 1, 2]
    unit = box / (sum(widths) + 0)
    x = x0
    top, bottom = s * 0.30, s * 0.70
    for i, w in enumerate(widths):
        if i % 2 == 0:
            color = WARN if i == 6 else PAPER
            d.rectangle([x, top, x + w * unit, bottom], fill=color)
        x += w * unit
    return im.resize((size, size), Image.LANCZOS)

for name, size in [('icon-192.png', 192), ('icon-512.png', 512), ('apple-touch-icon.png', 180)]:
    icon(size).save(out + '/' + name, optimize=True)
print('built into', out)
