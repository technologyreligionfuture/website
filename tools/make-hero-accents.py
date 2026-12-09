#!/usr/bin/env python3
"""One-off generator for assets/img/hero-accents.svg and hero-flow.svg
(not a build step).

Draws the brighter, colored dots in the home page hero, on the same grid as
the faint dots drawn in CSS (see "Hero" in assets/css/style.css).

The arrangement: vertical lines of dots hang down from the top of the page on
every other grid column. In the middle they are short, so they stop above the
"Dear 2050" title; toward the sides they get longer and run down past it, so
together they frame the title like an arch. Color sweeps from peach on the
left through pink to lavender on the right, with some white lines mixed in.
Each line has at most a couple of short breaks and dims toward its end.

hero-flow.svg is a veil in the page's background color: a strip over every
line that dims its dots, with gaps (streaks) where the dots show at full
strength. The page lays it over the lines and steps it down one dot at a time
(see "Hero motion" in style.css), so light appears to travel down the lines
while the dots themselves never move. Its top and bottom edges match up, so
it can repeat forever.

To get a different arrangement, change SEED (or the numbers below) and run
from the repo root:   python3 tools/make-hero-accents.py
"""
import random

SEED = 2050
PITCH = 14          # px between dots; must match --dot-pitch in style.css
RADIUS = 1.5        # px; same as the faint dots
COLS, ROWS = 200, 70          # 2800 x 980 px: wide enough for big screens
STEP = 2            # a line on every 2nd column...
KEEP = 0.8          # ...but only this share of them, so the rhythm has gaps
SHORT = 13          # length (in dots) of the lines in the middle, above the title
LONG = 70           # length of the lines out at the sides (70 = the full height)
INNER, OUTER = 22, 40   # columns from the center where lines start / finish growing
JITTER = 0.3        # how uneven the lengths are (0 = a perfectly smooth arch)
MIN_RUN = 5         # shortest unbroken stretch of dots; a line is never shorter
WHITE = 0.25        # share of lines that are white instead of colored
PEACH, PINK, LAVENDER = (255, 185, 143), (244, 139, 184), (165, 140, 255)

rnd = random.Random(SEED)
dots = {}   # (color, opacity) -> set of (col, row)

def mix(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))

def color_at(col):
    t = max(-1.0, min(1.0, (col - COLS / 2) / OUTER))   # -1 far left ... 1 far right
    t = round(t * 4) / 4                                # a few clear steps of color
    rgb = mix(PINK, PEACH, -t) if t < 0 else mix(PINK, LAVENDER, t)
    return "#%02x%02x%02x" % rgb

for col in range(0, COLS + 1, STEP):
    if rnd.random() > KEEP:
        continue
    d = abs(col - COLS / 2)
    t = max(0.0, min(1.0, (d - INNER) / (OUTER - INNER)))
    t = t * t * (3 - 2 * t)                             # ease in and out
    length = (SHORT + (LONG - SHORT) * t) * (1 + rnd.uniform(-JITTER, JITTER))
    length = max(MIN_RUN, min(ROWS, round(length)))
    color = "#ffffff" if rnd.random() < WHITE else color_at(col)

    # up to two short breaks, each leaving at least MIN_RUN dots on both sides
    breaks = set()
    for _ in range(rnd.choice([0, 1, 1, 2]) if length >= 3 * MIN_RUN else 0):
        b = rnd.randint(MIN_RUN, length - MIN_RUN - 2)
        if all(abs(b - x) >= MIN_RUN + 2 for x in breaks):
            breaks.add(b)
    skip = {b + i for b in breaks for i in (0, 1)}

    for r in range(length):
        if r not in skip:
            opacity = 0.95 - 0.65 * (r / length) ** 1.5   # bright at the top, dim at the end
            dots.setdefault((color, round(opacity * 5) / 5), set()).add((col, r))

w, h = COLS * PITCH, ROWS * PITCH
paths = "".join(
    '<path d="%s" stroke="%s" stroke-opacity="%g"/>'
    % ("".join("M%d %dh0" % (c * PITCH, r * PITCH + PITCH // 2) for c, r in sorted(v)), color, op)
    for (color, op), v in sorted(dots.items()))
svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
       '<!-- Brighter hero dots; made by tools/make-hero-accents.py -->'
       '<g fill="none" stroke-width="%g" stroke-linecap="round">%s</g></svg>\n'
       % (w, h, w, h, RADIUS * 2, paths))
open("assets/img/hero-accents.svg", "w").write(svg)
print(sum(len(v) for v in dots.values()), "dots,", w, "x", h, "px,", len(svg), "bytes")

# ---- hero-flow.svg: the veil that dims the dots, with gaps that light them ----
FLOW_ROWS = 70              # height in dots; must match the steps() count in style.css
VEIL = 0.45                 # how much the veil dims a dot (0 = not at all, 1 = hides it)
NIGHT = "#06070f"           # the page background; must match --night in style.css
STREAKS = (0, 2)            # lit streaks per column (random between these)
STREAK_LEN = (5, 20)        # length of a lit streak in dots
frnd = random.Random(SEED + 1)
runs = {}   # veil opacity -> list of (col, first row, number of rows)
for col in range(0, COLS + 1, STEP):
    light = [0.0] * FLOW_ROWS                     # 1 = fully lit, 0 = fully veiled
    for _ in range(frnd.randint(*STREAKS)):
        n = frnd.randint(*STREAK_LEN)
        head = frnd.randrange(FLOW_ROWS)          # the lowest, brightest dot
        for i in range(n):                        # full at the head, fading up the tail
            r = (head - i) % FLOW_ROWS
            light[r] = max(light[r], round((1 - (i / n) ** 1.3) * 5) / 5)
    r = 0
    while r < FLOW_ROWS:
        e = r
        while e < FLOW_ROWS and light[e] == light[r]:
            e += 1
        if light[r] < 1:
            runs.setdefault(round(VEIL * (1 - light[r]), 3), []).append((col, r, e - r))
        r = e
fh = FLOW_ROWS * PITCH
veil = "".join(
    '<path d="%s" stroke-opacity="%g"/>'
    % ("".join("M%d %dv%d" % (c * PITCH, r * PITCH, n * PITCH) for c, r, n in v), op)
    for op, v in sorted(runs.items()))
flow = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
        '<!-- Veil for the hero motion; made by tools/make-hero-accents.py -->'
        '<g fill="none" stroke="%s" stroke-width="%d">%s</g></svg>\n' % (w, fh, w, fh, NIGHT, PITCH, veil))
open("assets/img/hero-flow.svg", "w").write(flow)
print("hero-flow.svg:", sum(len(v) for v in runs.values()), "pieces,", w, "x", fh, "px,", len(flow), "bytes")
