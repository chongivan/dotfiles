"""Convert a painting on a black ground into a layered SVG by tracing it.

python3 trace.py source.png out.svg [--colours 32] [--size 640] [--soft 0.6] [--speck 3]
                                    [--halo 10] [--glow 0.3] [--tint 1] [--smoke 0] [--floor 16]
                                    [--pad 0.07] [--flip 0] [--seed 4]

Needs Pillow and the potrace command.

How it works:
1. Read the real pixels. The painting is resized to --size, cut from its black ground (anything
   darker than --floor) and reduced to --colours colours, ordered from darkest to lightest.
2. Trace shapes. For each colour, everything at least that bright becomes one mask, and potrace
   turns the mask into smooth outlines. Stacking the layers dark to light rebuilds the painting
   from nested shapes, with no gaps between neighbours.
3. Put hue back. Brightness layers merge violet and blue of the same brightness, so areas where
   red clearly exceeds green are traced separately and laid over the stack (--tint 1).
4. Finish with SVG filters: a slight blur (--soft) melts the steps between layers into paint and
   a halo (--halo, --glow) adds glow. --smoke 1 also puts an enlarged, cloud-broken copy of the
   outline behind the painting; it can leave a dark rim, so check it before keeping it.
The viewBox is fitted to what was painted, with --pad margin. No image is embedded.
"""
import sys, os, subprocess, tempfile, re, argparse
from PIL import Image, ImageFilter

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--colours', type=int, default=18)
ap.add_argument('--size', type=int, default=640)
ap.add_argument('--soft', type=float, default=0.7)
ap.add_argument('--speck', type=int, default=5)
ap.add_argument('--halo', type=float, default=10)
ap.add_argument('--smoke', type=int, default=0)
ap.add_argument('--floor', type=int, default=16, help='pixels darker than this count as background')
ap.add_argument('--seed', type=int, default=4)
ap.add_argument('--flip', type=int, default=0)
ap.add_argument('--glow', type=float, default=0.3)
ap.add_argument('--tint', type=int, default=1, help='add violet overlays where the painting turns violet')
ap.add_argument('--pad', type=float, default=0.07)
a = ap.parse_args()

im = Image.open(a.src).convert('RGB')
if a.flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
S = a.size
im = im.resize((S, S), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
q = im.quantize(colors=a.colours, method=Image.MEDIANCUT, dither=Image.NONE)
pal = q.getpalette()[:a.colours * 3]
cols = [tuple(pal[i * 3:i * 3 + 3]) for i in range(a.colours)]
lum = lambda c: 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
order = sorted(range(len(cols)), key=lambda i: lum(cols[i]))
rank = {idx: r for r, idx in enumerate(order)}
qp = q.load()
ranks = Image.new('L', (S, S))
rp = ranks.load()
for y in range(S):
    for x in range(S):
        rp[x, y] = rank[qp[x, y]]
used = sorted({v for _, v in ranks.getcolors()})
# frame the drawing on what was painted, with a margin
floor_rank = min([r for r in used if max(cols[order[r]]) >= a.floor] or [0])
bb = ranks.point(lambda v: 255 if v >= floor_rank else 0).getbbox() or (0, 0, S, S)
side = max(bb[2] - bb[0], bb[3] - bb[1]) * (1 + 2 * a.pad)
cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
VBX = (round(cx - side / 2, 1), round(cy - side / 2, 1), round(side, 1))

layers = []
tmp = tempfile.mkdtemp()
for r in used:
    c = cols[order[r]]
    if max(c) < a.floor:            # the black ground: leave it out
        continue
    mask = ranks.point(lambda v, r=r: 0 if v >= r else 255).convert('1')     # potrace traces black
    pbm = os.path.join(tmp, f'{r}.pbm'); svgp = os.path.join(tmp, f'{r}.svg')
    mask.save(pbm)
    subprocess.run(['potrace', pbm, '-s', '-o', svgp, '--turdsize', str(a.speck), '--alphamax', '1.3', '--opttolerance', '0.5'], check=True)
    body = open(svgp).read()
    g = re.search(r'<g transform="([^"]+)"[^>]*>(.*?)</g>', body, flags=re.S)
    if not g: continue
    paths = re.sub(r'\s+', ' ', g.group(2)).strip()
    layers.append((r, '#%02X%02X%02X' % c, g.group(1), paths))

if not layers:
    sys.exit('nothing traced')

# Brightness layers lose hue: violet and blue of the same brightness land in one layer.
# So trace where the painting is violet (red clearly above green) and lay that colour back over it.
tints = []
if a.tint:
    ip = im.load()
    for level, need in ((0, 10), (1, 34)):
        m = Image.new('1', (S, S), 1)
        mp = m.load(); acc = [0, 0, 0, 0]
        for y in range(S):
            for x in range(S):
                r_, g_, b_ = ip[x, y]
                if max(r_, g_, b_) >= a.floor * 2 and r_ - g_ >= need:
                    mp[x, y] = 0
                    acc[0] += r_; acc[1] += g_; acc[2] += b_; acc[3] += 1
        if acc[3] < 200: continue
        pbm = os.path.join(tmp, f't{level}.pbm'); svgp = os.path.join(tmp, f't{level}.svg')
        m.save(pbm)
        subprocess.run(['potrace', pbm, '-s', '-o', svgp, '--turdsize', str(a.speck * 3), '--alphamax', '1.3', '--opttolerance', '0.6'], check=True)
        g = re.search(r'<g transform="([^"]+)"[^>]*>(.*?)</g>', open(svgp).read(), flags=re.S)
        if g:
            col = '#%02X%02X%02X' % tuple(v // acc[3] for v in acc[:3])
            tints.append((level, col, g.group(1), re.sub(r'\s+', ' ', g.group(2)).strip()))

# potrace works in tenths of a point; its transform maps back to the S x S box.
def group(layer):
    r, col, tr, paths = layer
    return f'<g transform="{tr}" fill="{col}">{paths}</g>'

n_outer = max(1, len(layers) // 4)
outer, inner = layers[:n_outer], layers[n_outer:]
tint_svg = ''.join(f'<g transform="{tr}" fill="{col}" opacity="{0.6 if lv == 0 else 0.75}" filter="url(#tintsoft)">{paths}</g>' for lv, col, tr, paths in tints)
defs = f'''<filter id="tintsoft" filterUnits="userSpaceOnUse" x="-40" y="-40" width="{S + 80}" height="{S + 80}"><feGaussianBlur stdDeviation="2.2"/></filter>
<filter id="melt" filterUnits="userSpaceOnUse" x="-40" y="-40" width="{S + 80}" height="{S + 80}" color-interpolation-filters="sRGB">
  <feGaussianBlur stdDeviation="{a.soft}"/></filter>
<filter id="halo" filterUnits="userSpaceOnUse" x="-60" y="-60" width="{S + 120}" height="{S + 120}" color-interpolation-filters="sRGB">
  <feGaussianBlur in="SourceGraphic" stdDeviation="{a.halo}" result="h"/>
  <feComponentTransfer in="h" result="h2"><feFuncA type="linear" slope="{a.glow}"/></feComponentTransfer>
  <feMerge><feMergeNode in="h2"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="smoke" filterUnits="userSpaceOnUse" x="-60" y="-60" width="{S + 120}" height="{S + 120}" color-interpolation-filters="sRGB">
  <feGaussianBlur in="SourceGraphic" stdDeviation="5" result="b"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.009" numOctaves="4" seed="{a.seed}" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  5.5 0 0 0 -2.2" result="na"/>
  <feComposite in="b" in2="na" operator="in" result="c"/>
  <feDisplacementMap in="c" in2="n" scale="34" xChannelSelector="G" yChannelSelector="B"/></filter>'''
if a.smoke:
    # behind the painting, its outline is enlarged and broken into cloud in two tones; the painting itself stays whole
    def grown(k, layer, col):
        r, _, tr, paths = layer
        return f'<g transform="translate({S / 2} {S / 2}) scale({k}) translate({-S / 2} {-S / 2})"><g transform="{tr}" fill="{col}">{paths}</g></g>'
    mid = layers[min(len(layers) - 1, len(layers) // 3)]
    art = (f'<g filter="url(#smoke)">{grown(1.16, layers[0], layers[1][1])}</g>'
           f'<g filter="url(#smoke)">{grown(1.08, layers[0], mid[1])}</g>'
           f'<g filter="url(#halo)"><g filter="url(#melt)">{"".join(group(l) for l in layers)}</g>{tint_svg}</g>')
else:
    art = f'<g filter="url(#halo)"><g filter="url(#melt)">{"".join(group(l) for l in layers)}</g>{tint_svg}</g>'
open(a.out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VBX[0]} {VBX[1]} {VBX[2]} {VBX[2]}"><defs>{defs}</defs>{art}</svg>\n')
print(os.path.basename(a.out), 'layers', len(layers), 'bytes', os.path.getsize(a.out))
