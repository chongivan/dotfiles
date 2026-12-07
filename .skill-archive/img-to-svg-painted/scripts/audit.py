"""Render an SVG and lay it beside its source image, with small sizes underneath.

python3 audit.py out.svg strip.png [--source source.png] [--trace-size 640] [--bg 000000] [--width 560]

Needs Pillow and Inkscape. With --source, the source is shown on the left, cropped to the same
region as the SVG's viewBox (pass the --size the tracer used as --trace-size; use 0 to show the
source uncropped). The right side is the rendered SVG; under it are 96, 48 and 32px renders.
Look at the strip yourself after every draft: this is the audit.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('svg'); ap.add_argument('out')
ap.add_argument('--source'); ap.add_argument('--trace-size', type=float, default=640)
ap.add_argument('--bg', default='000000'); ap.add_argument('--width', type=int, default=560)
a = ap.parse_args()

ink = shutil.which('inkscape') or '/Applications/Inkscape.app/Contents/MacOS/inkscape'
if not os.path.exists(ink):
    sys.exit('Inkscape not found: install it or put inkscape on PATH')

s = open(a.svg).read()
vb = [float(v) for v in re.search(r'viewBox="([-\d.\s]+)"', s).group(1).split()]
tmp = tempfile.mkdtemp()
bg = os.path.join(tmp, 'bg.svg'); png = os.path.join(tmp, 'r.png')
rect = f'<rect x="{vb[0]}" y="{vb[1]}" width="{vb[2]}" height="{vb[3]}" fill="#{a.bg}"/>'
open(bg, 'w').write(re.sub(r'(<svg[^>]*>)', lambda m: m.group(1) + rect, s, count=1))
subprocess.run([ink, bg, '--export-type=png', '-w', str(a.width * 2), '-o', png], check=True, stderr=subprocess.DEVNULL)
r = Image.open(png).convert('RGB')
W = a.width; H = round(W * vb[3] / vb[2])
bgc = tuple(int(a.bg[i:i + 2], 16) for i in (0, 2, 4))
cols = 2 if a.source else 1
sheet = Image.new('RGB', (W * cols, H + 110), bgc)
if a.source:
    src = Image.open(a.source).convert('RGB')
    if a.trace_size:
        k = src.size[0] / a.trace_size
        box = (int(vb[0] * k), int(vb[1] * k), int((vb[0] + vb[2]) * k), int((vb[1] + vb[3]) * k))
        src = src.crop(box)
    sheet.paste(src.resize((W, H), Image.LANCZOS), (0, 0))
x0 = W * (cols - 1)
sheet.paste(r.resize((W, H), Image.LANCZOS), (x0, 0))
x = x0 + 20
for sz in (96, 48, 32):
    sheet.paste(r.resize((sz, round(sz * H / W)), Image.LANCZOS), (x, H + (110 - sz) // 2)); x += sz + 24
sheet.save(a.out)
print(a.out, sheet.size)
