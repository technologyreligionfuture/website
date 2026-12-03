#!/usr/bin/env python3
"""One-off generator for assets/img/world-dots-sparse.svg (not a build step).

Takes the land bitmask in assets/js/world-dots.js (1.5 degree grid, made by
make-world-dots.py from public-domain Natural Earth data), halves its
resolution to a 3 degree grid, and writes one small dot per land cell on a
12px pitch. The home page hero lays this over a uniform 12px dot grid drawn
in CSS, so the continents show up as brighter dots.

Run from the repo root:  python3 tools/make-world-dots-sparse.py
"""
import base64, json, re

PITCH = 12        # px between dots; must match --dot-pitch in style.css
RADIUS = 1.5      # px
COLOR = "#c9cdfa" # continent dots
OPACITY = 0.42    # how much brighter than the faint grid they read

src = open("assets/js/world-dots.js").read()
data = json.loads(re.search(r"\{.*\}", src, re.S).group(0).replace("cols:", '"cols":').replace("rows:", '"rows":').replace("bits:", '"bits":'))
cols, rows, raw = data["cols"], data["rows"], base64.b64decode(data["bits"])

def land(c, r):
    if c >= cols or r >= rows:
        return 0
    i = r * cols + c
    return 1 if raw[i >> 3] & (128 >> (i & 7)) else 0

C, R = cols // 2, (rows + 1) // 2
d = []
for r in range(R):
    for c in range(C):
        if land(2*c, 2*r) + land(2*c+1, 2*r) + land(2*c, 2*r+1) + land(2*c+1, 2*r+1) >= 2:
            d.append("M%d %dh0" % (c * PITCH + PITCH // 2, r * PITCH + PITCH // 2))

w, h = C * PITCH, R * PITCH
svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
       '<!-- Sparse dotted world map (3 degree grid) from Natural Earth land data; see tools/make-world-dots-sparse.py -->'
       '<path d="%s" fill="none" stroke="%s" stroke-opacity="%g" stroke-width="%g" stroke-linecap="round"/></svg>\n'
       % (w, h, w, h, "".join(d), COLOR, OPACITY, RADIUS * 2))
open("assets/img/world-dots-sparse.svg", "w").write(svg)
print(len(d), "dots,", w, "x", h, "px,", len(svg), "bytes")
