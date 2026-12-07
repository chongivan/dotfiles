#!/usr/bin/env python3
"""On-model audit: compare every part of every frame with the original still.

Stdlib only; pixels are read through ImageMagick (`magick`).

Usage:
  python3 on_model_audit.py <spec.json> <out.html>

Spec (all coordinates on the 512 x 512 working canvas):
{
  "original": "path/to/original.png",
  "frames": {"01": "path/01.webp", "02": "path/02.webp"},
  "patch": 5,                     # default patch half-size in px (5 -> 11x11)
  "colors": [                     # one entry per part x tone (base, shadow, highlight, ink)
    {"part": "forehead", "tone": "base", "original": [250, 180],
     "frames": {"01": [251, 182], "02": [249, 181]}, "patch": 4,
     "note": "optional: why a difference is intended"}
  ],
  "measures": [                   # rigid dimensions: two points each
    {"name": "head width", "original": [[160, 150], [345, 150]],
     "frames": {"01": [[158, 151], [344, 151]]}, "tolerance": 0.04}
  ]
}
Relative paths resolve against the spec file's folder.
A part hidden in a frame: give null for that frame.

Colour difference is CIEDE2000 (dE00): <= 2 pass, 2-4 flag, > 4 fail.
Static parts are also compared frame-to-next-frame to catch pulsing (> 1.5 flag).
Measures: |change| <= tolerance (default 4%) pass, <= 2x tolerance flag, else fail.
The report labels every result with a symbol and word, never colour alone.
"""
import json, math, os, subprocess, sys
from statistics import median

_cache = {}

def load(path):
    if path not in _cache:
        raw = subprocess.run(["magick", path, "-alpha", "on", "-depth", "8", "rgba:-"],
                             check=True, capture_output=True).stdout
        size = subprocess.run(["magick", "identify", "-format", "%w %h", path + "[0]"],
                              check=True, capture_output=True, text=True).stdout.split()
        _cache[path] = (int(size[0]), int(size[1]), raw)
    return _cache[path]

def sample(path, xy, half):
    w, h, raw = load(path)
    x0, y0 = int(round(xy[0])), int(round(xy[1]))
    rs, gs, bs = [], [], []
    for y in range(max(0, y0 - half), min(h, y0 + half + 1)):
        for x in range(max(0, x0 - half), min(w, x0 + half + 1)):
            i = (y * w + x) * 4
            if raw[i + 3] >= 250:  # interior, fully opaque pixels only
                rs.append(raw[i]); gs.append(raw[i + 1]); bs.append(raw[i + 2])
    if len(rs) < 3:
        return None
    return (median(rs), median(gs), median(bs))

def to_lab(rgb):
    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = (0.2126 * r + 0.7152 * g + 0.0722 * b)
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 216 / 24389 else (24389 / 27 * t + 16) / 116
    fx, fy, fz = f(x), f(y), f(z)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))

def de2000(c1, c2):
    L1, a1, b1 = to_lab(c1); L2, a2, b2 = to_lab(c2)
    C1, C2 = math.hypot(a1, b1), math.hypot(a2, b2)
    Cb = (C1 + C2) / 2
    G = 0.5 * (1 - math.sqrt(Cb ** 7 / (Cb ** 7 + 25 ** 7)))
    a1p, a2p = (1 + G) * a1, (1 + G) * a2
    C1p, C2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = math.degrees(math.atan2(b1, a1p)) % 360
    h2p = math.degrees(math.atan2(b2, a2p)) % 360
    dLp, dCp = L2 - L1, C2p - C1p
    dh = h2p - h1p
    if C1p * C2p == 0: dh = 0
    elif dh > 180: dh -= 360
    elif dh < -180: dh += 360
    dHp = 2 * math.sqrt(C1p * C2p) * math.sin(math.radians(dh / 2))
    Lbp, Cbp = (L1 + L2) / 2, (C1p + C2p) / 2
    if C1p * C2p == 0: hbp = h1p + h2p
    elif abs(h1p - h2p) <= 180: hbp = (h1p + h2p) / 2
    elif h1p + h2p < 360: hbp = (h1p + h2p + 360) / 2
    else: hbp = (h1p + h2p - 360) / 2
    T = (1 - 0.17 * math.cos(math.radians(hbp - 30)) + 0.24 * math.cos(math.radians(2 * hbp))
         + 0.32 * math.cos(math.radians(3 * hbp + 6)) - 0.20 * math.cos(math.radians(4 * hbp - 63)))
    dth = 30 * math.exp(-(((hbp - 275) / 25) ** 2))
    Rc = 2 * math.sqrt(Cbp ** 7 / (Cbp ** 7 + 25 ** 7))
    Sl = 1 + 0.015 * (Lbp - 50) ** 2 / math.sqrt(20 + (Lbp - 50) ** 2)
    Sc, Sh = 1 + 0.045 * Cbp, 1 + 0.015 * Cbp * T
    Rt = -math.sin(math.radians(2 * dth)) * Rc
    return math.sqrt((dLp / Sl) ** 2 + (dCp / Sc) ** 2 + (dHp / Sh) ** 2
                     + Rt * (dCp / Sc) * (dHp / Sh))

def describe(rgb1, rgb2):
    """Plain-words direction of a colour change, for colour-blind readers."""
    L1, a1, b1 = to_lab(rgb1); L2, a2, b2 = to_lab(rgb2)
    words = []
    if abs(L2 - L1) >= 2: words.append("lighter" if L2 > L1 else "darker")
    c1, c2 = math.hypot(a1, b1), math.hypot(a2, b2)
    if abs(c2 - c1) >= 3: words.append("more saturated" if c2 > c1 else "duller")
    if abs(a2 - a1) >= 3: words.append("redder" if a2 > a1 else "greener")
    if abs(b2 - b1) >= 3: words.append("yellower" if b2 > b1 else "bluer")
    return ", ".join(words) or "same"

def grade(v, ok, warn):
    return ("✓ pass", "pass") if v <= ok else ("! flag", "flag") if v <= warn else ("✗ FAIL", "fail")

hexc = lambda c: "#%02x%02x%02x" % tuple(int(v) for v in c)

def main():
    spec_path, out = sys.argv[1], sys.argv[2]
    base = os.path.dirname(os.path.abspath(spec_path))
    spec = json.load(open(spec_path))
    rp = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
    orig = rp(spec["original"])
    frames = {k: rp(v) for k, v in spec["frames"].items()}
    order = list(frames)
    default_half = spec.get("patch", 5)
    rows, counts = [], {"pass": 0, "flag": 0, "fail": 0, "missing": 0}

    for c in spec.get("colors", []):
        half = c.get("patch", default_half)
        o = sample(orig, c["original"], half)
        if o is None:
            rows.append(("color", f"{c['part']} · {c['tone']}", "original", "no opaque pixels at sample point", "missing", None, None))
            counts["missing"] += 1; continue
        prev = None
        for k in order:
            xy = c["frames"].get(k)
            if xy is None:
                prev = None; continue
            f = sample(frames[k], xy, half)
            if f is None:
                rows.append(("color", f"{c['part']} · {c['tone']}", k, "no opaque pixels at sample point", "missing", o, None))
                counts["missing"] += 1; prev = None; continue
            d = de2000(o, f)
            label, cls = grade(d, 2, 4)
            detail = f"ΔE00 {d:.1f} vs original ({describe(o, f)})"
            if prev is not None:
                dn = de2000(prev, f)
                if dn > 1.5:
                    detail += f"; ΔE00 {dn:.1f} vs previous frame ({describe(prev, f)}) — pulsing"
                    if cls == "pass": label, cls = "! flag", "flag"
            if c.get("note") and cls != "pass":
                detail += f"; note: {c['note']}"
            rows.append(("color", f"{c['part']} · {c['tone']}", k, detail, cls, o, f))
            counts[cls] += 1; prev = f

    for m in spec.get("measures", []):
        tol = m.get("tolerance", 0.04)
        (ax, ay), (bx, by) = m["original"]
        o = math.hypot(bx - ax, by - ay)
        for k in order:
            pts = m["frames"].get(k)
            if pts is None: continue
            (ax, ay), (bx, by) = pts
            f = math.hypot(bx - ax, by - ay)
            ch = (f - o) / o
            label, cls = grade(abs(ch), tol, 2 * tol)
            rows.append(("shape", m["name"], k, f"{f:.1f} px vs {o:.1f} px ({ch:+.1%})", cls, None, None))
            counts[cls] += 1

    sw = lambda c: f'<span class="sw" style="background:{hexc(c)}"></span><code>{hexc(c)}</code>' if c else "—"
    mark = {"pass": "✓ pass", "flag": "! flag", "fail": "✗ FAIL", "missing": "? missing"}
    body = "\n".join(
        f'<tr class="{cls}"><td>{kind}</td><td>{part}</td><td>{fr}</td><td>{sw(o)}</td><td>{sw(f)}</td>'
        f'<td>{detail}</td><td><b>{mark[cls]}</b></td></tr>'
        for kind, part, fr, detail, cls, o, f in sorted(rows, key=lambda r: ["fail", "missing", "flag", "pass"].index(r[4])))
    html = f"""<!doctype html><meta charset="utf-8"><title>On-model audit</title>
<style>body{{font:14px system-ui;margin:16px;background:#fff;color:#111}}table{{border-collapse:collapse}}td,th{{border:1px solid #ccc;padding:4px 8px;text-align:left}}
.sw{{display:inline-block;width:28px;height:18px;border:1px solid #000;vertical-align:middle;margin-right:4px}}.fail td{{font-weight:600}}.fail{{outline:3px solid #000}}</style>
<h1>On-model audit</h1><p>✗ FAIL {counts['fail']} · ? missing {counts['missing']} · ! flag {counts['flag']} · ✓ pass {counts['pass']}</p>
<p>Colour: CIEDE2000 ΔE00 ≤ 2 pass, 2–4 flag, &gt; 4 fail; frame-to-frame &gt; 1.5 flags pulsing. Shape: within tolerance pass, within 2× flag, else fail. Words describe every colour shift so results never depend on seeing colour.</p>
<table><tr><th>Check</th><th>Part</th><th>Frame</th><th>Original</th><th>Frame</th><th>Result</th><th>Verdict</th></tr>
{body}</table>"""
    open(out, "w").write(html)
    print(f"fail {counts['fail']} · missing {counts['missing']} · flag {counts['flag']} · pass {counts['pass']} → {out}")
    for kind, part, fr, detail, cls, *_ in rows:
        if cls in ("fail", "missing"):
            print(f"  ✗ {fr} {part}: {detail}")
    sys.exit(1 if counts["fail"] or counts["missing"] else 0)

if __name__ == "__main__":
    main()
