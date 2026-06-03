#!/usr/bin/env python3
"""
Generate a CAD floor plan (DXF + SVG preview) for:
  Unit 0(A) & Unit 0(B) Nursery-Creche / Flexible Commercial
  "Units 0(A) and 0(B) to operate as one unit."

All coordinates in millimetres. Origin at the internal bottom-left corner.
This is a schematic reconstruction of the supplied marketing plan, matching
its proportions, dimensions, areas, demise split, glazed shopfront, entrance
doors, service high-level (H/L) points and the green visibility splays.
"""

import math

# ---------------------------------------------------------------------------
# Geometry model (mm)
# ---------------------------------------------------------------------------
WALL = 300                      # nominal wall / drawn thickness

A_x0, A_x1 = 0, 18000           # Unit A extents
B_x0, B_x1 = 18000, 38000       # Unit B extents
A_y1 = 10615                    # Unit A internal height (dim on plan)
B_y1 = 8762                     # Unit B internal height (dim on plan)
y0 = 0

# Top-right service/plant box (the hatched grey box on the original)
N_x0, N_x1 = 11500, 18000
N_y0, N_y1 = A_y1, A_y1 + 2600

# Demise line between A and B
DEMISE_X = 18000

# Door / glazing positions along the bottom
ENTRANCE_A = (5800, 8200)       # double entrance doors to Unit A
SHOPFRONT_B = (20000, 37000)    # glazed shopfront to Unit B

# ---------------------------------------------------------------------------
# DXF writer (minimal, R12-compatible)
# ---------------------------------------------------------------------------
class Dxf:
    def __init__(self):
        self.body = []

    def _tags(self, *pairs):
        for code, val in pairs:
            self.body.append(f"{code}\n{val}")

    def line(self, x1, y1, x2, y2, layer):
        self._tags((0, "LINE"), (8, layer),
                   (10, x1), (20, y1), (11, x2), (21, y2))

    def poly(self, pts, layer, closed=True):
        # emit as a sequence of LINEs (max compatibility)
        n = len(pts)
        rng = range(n) if closed else range(n - 1)
        for i in rng:
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % n]
            self.line(x1, y1, x2, y2, layer)

    def circle(self, x, y, r, layer):
        self._tags((0, "CIRCLE"), (8, layer),
                   (10, x), (20, y), (40, r))

    def arc(self, x, y, r, a0, a1, layer):
        self._tags((0, "ARC"), (8, layer),
                   (10, x), (20, y), (40, r), (50, a0), (51, a1))

    def text(self, x, y, h, s, layer, rot=0):
        self._tags((0, "TEXT"), (8, layer),
                   (10, x), (20, y), (40, h), (1, s), (50, rot))

    def save(self, path):
        out = []
        out.append("0\nSECTION\n2\nENTITIES")
        out.extend(self.body)
        out.append("0\nENDSEC\n0\nEOF")
        with open(path, "w") as f:
            f.write("\n".join(out) + "\n")


d = Dxf()

# --- Outer building outline (stepped) -------------------------------------
outline = [
    (A_x0, y0), (B_x1, y0), (B_x1, B_y1),
    (DEMISE_X, B_y1), (DEMISE_X, A_y1), (A_x0, A_y1),
]
d.poly(outline, "WALLS")

# --- Top service/plant box -------------------------------------------------
d.poly([(N_x0, N_y0), (N_x1, N_y0), (N_x1, N_y1), (N_x0, N_y1)], "WALLS")
d.text((N_x0 + N_x1) / 2 - 2200, (N_y0 + N_y1) / 2 - 150, 250,
       "PLANT / SERVICES", "TEXT")

# --- Demise line (units operate as one) -----------------------------------
d.line(DEMISE_X, y0, DEMISE_X, A_y1, "DEMISE")

# --- Entrance doors to Unit A (with swings) -------------------------------
ea0, ea1 = ENTRANCE_A
leaf = (ea1 - ea0) / 2
d.arc(ea0, y0, leaf, 0, 90, "DOORS")
d.arc(ea1, y0, leaf, 90, 180, "DOORS")
d.line(ea0, y0, ea0, y0 + leaf, "DOORS")
d.line(ea1, y0, ea1, y0 - 0 + leaf, "DOORS")

# --- Glazed shopfront to Unit B (mullions) --------------------------------
sb0, sb1 = SHOPFRONT_B
d.line(sb0, y0 + 60, sb1, y0 + 60, "GLAZING")
d.line(sb0, y0 - 60, sb1, y0 - 60, "GLAZING")
bays = 10
for i in range(bays + 1):
    mx = sb0 + (sb1 - sb0) * i / bays
    d.line(mx, y0 - 160, mx, y0 + 160, "GLAZING")

# --- Service high-level (H/L) points --------------------------------------
def service(x, y, rot=0):
    d.line(x, y, x + 900, y, "SERVICES")
    d.line(x, y - 120, x, y + 120, "SERVICES")
    d.text(x, y + 250, 180, "Services H/L", "SERVICES", rot)

for sx, sy in [(2500, 9600), (5000, 9600), (6700, 6900),
               (11000, 6500), (24000, 6500), (30000, 9000)]:
    service(sx, sy)

# --- Columns / service positions (blue dots on original) ------------------
for cx, cy in [(900, 6300), (6500, 9900), (8000, 8600), (16000, 1200),
               (22000, 8600), (37000, 8600)]:
    d.circle(cx, cy, 180, "COLUMNS")

# --- Visibility splays (green) --------------------------------------------
d.line(A_x0, A_y1, ea0, y0, "SPLAYS")
d.line(A_x0, A_y1, sb1, y0, "SPLAYS")
d.arc(12500, 6000, 1800, 200, 235, "SPLAYS")
d.text(11900, 5400, 220, "35", "SPLAYS")

# --- Area / unit labels ----------------------------------------------------
d.text(3500, 6200, 380, "Unit 0 (A)", "TEXT")
d.text(2600, 5600, 380, "Nursery-Creche / Flexible Commercial", "TEXT")
d.text(4800, 5000, 320, "192.0 m2  /  2067.2 ft2", "TEXT")

d.text(24000, 5200, 380, "Unit 0 (B)", "TEXT")
d.text(23100, 4600, 380, "Nursery-Creche / Flexible Commercial", "TEXT")
d.text(24800, 4000, 320, "168.3 m2  /  1811.5 ft2", "TEXT")

d.text(20000, A_y1 + 1800, 300,
       "NOTE: Units 0(A) and 0(B) to operate as one unit.", "TEXT")
d.text(20000, 1700, 220, "INT. FFL 1.700 m", "TEXT")

# --- Dimensions (simple lines + text) -------------------------------------
def vdim(x, ya, yb, label):
    d.line(x, ya, x, yb, "DIMS")
    d.line(x - 150, ya, x + 150, ya, "DIMS")
    d.line(x - 150, yb, x + 150, yb, "DIMS")
    d.text(x - 250, (ya + yb) / 2, 250, label, "DIMS", 90)

vdim(-1200, y0, A_y1, "10615")
vdim(17200, y0, B_y1, "8762")

d.save("nursery-units-plan.dxf")
print("Wrote nursery-units-plan.dxf")

# ---------------------------------------------------------------------------
# SVG preview (same coordinate model, y-flipped for screen)
# ---------------------------------------------------------------------------
MINX, MAXX = -2500, 39000
MINY, MAXY = -2500, N_y1 + 1000
Wmm, Hmm = MAXX - MINX, MAXY - MINY
SC = 0.05  # mm -> px

def X(x): return (x - MINX) * SC
def Y(y): return (MAXY - y) * SC  # flip

COL = {
    "WALLS": "#111", "DEMISE": "#888", "DOORS": "#444", "GLAZING": "#0a66c2",
    "SERVICES": "#0aa", "COLUMNS": "#1f6fff", "SPLAYS": "#0a0",
    "DIMS": "#c00", "TEXT": "#000",
}
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wmm*SC:.0f}" '
       f'height="{Hmm*SC:.0f}" viewBox="0 0 {Wmm*SC:.0f} {Hmm*SC:.0f}" '
       f'font-family="Arial, sans-serif">']
svg.append(f'<rect width="100%" height="100%" fill="white"/>')

# tint fills
svg.append(f'<polygon points="{X(A_x0)},{Y(y0)} {X(DEMISE_X)},{Y(y0)} '
           f'{X(DEMISE_X)},{Y(A_y1)} {X(A_x0)},{Y(A_y1)}" '
           f'fill="#f3d9ec" stroke="none"/>')
svg.append(f'<polygon points="{X(DEMISE_X)},{Y(y0)} {X(B_x1)},{Y(y0)} '
           f'{X(B_x1)},{Y(B_y1)} {X(DEMISE_X)},{Y(B_y1)}" '
           f'fill="#b9c9e0" stroke="none"/>')
svg.append(f'<polygon points="{X(N_x0)},{Y(N_y0)} {X(N_x1)},{Y(N_y0)} '
           f'{X(N_x1)},{Y(N_y1)} {X(N_x0)},{Y(N_y1)}" '
           f'fill="#d9d9d9" stroke="none"/>')

LW = {"WALLS": 3, "GLAZING": 1.5, "DOORS": 1, "SERVICES": 1, "DIMS": 0.8,
      "DEMISE": 1, "SPLAYS": 1, "COLUMNS": 1}

def s_line(x1, y1, x2, y2, layer):
    svg.append(f'<line x1="{X(x1):.1f}" y1="{Y(y1):.1f}" x2="{X(x2):.1f}" '
               f'y2="{Y(y2):.1f}" stroke="{COL[layer]}" '
               f'stroke-width="{LW.get(layer,1)}" '
               f'{"stroke-dasharray=6,4" if layer=="DEMISE" else ""}/>')

def s_poly(pts, layer, closed=True):
    n = len(pts); rng = range(n) if closed else range(n - 1)
    for i in rng:
        s_line(*pts[i], *pts[(i + 1) % n], layer)

def s_circle(x, y, r, layer):
    svg.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="{r*SC:.1f}" '
               f'fill="{COL[layer]}"/>')

def s_arc(x, y, r, a0, a1, layer):
    x1, y1 = x + r*math.cos(math.radians(a0)), y + r*math.sin(math.radians(a0))
    x2, y2 = x + r*math.cos(math.radians(a1)), y + r*math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    svg.append(f'<path d="M {X(x1):.1f} {Y(y1):.1f} A {r*SC:.1f} {r*SC:.1f} '
               f'0 {large} 0 {X(x2):.1f} {Y(y2):.1f}" fill="none" '
               f'stroke="{COL[layer]}" stroke-width="{LW.get(layer,1)}"/>')

def s_text(x, y, h, t, layer, rot=0):
    tr = f'transform="rotate({-rot} {X(x):.1f} {Y(y):.1f})"' if rot else ""
    svg.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" font-size="{h*SC*1.6:.1f}" '
               f'fill="{COL[layer]}" {tr}>{t}</text>')

# replay
s_poly(outline, "WALLS")
s_poly([(N_x0, N_y0), (N_x1, N_y0), (N_x1, N_y1), (N_x0, N_y1)], "WALLS")
s_text((N_x0 + N_x1)/2 - 2200, (N_y0+N_y1)/2 - 150, 250, "PLANT / SERVICES", "TEXT")
s_line(DEMISE_X, y0, DEMISE_X, A_y1, "DEMISE")
s_arc(ea0, y0, leaf, 0, 90, "DOORS"); s_arc(ea1, y0, leaf, 90, 180, "DOORS")
s_line(ea0, y0, ea0, y0 + leaf, "DOORS"); s_line(ea1, y0, ea1, y0 + leaf, "DOORS")
s_line(sb0, y0+60, sb1, y0+60, "GLAZING"); s_line(sb0, y0-60, sb1, y0-60, "GLAZING")
for i in range(bays + 1):
    mx = sb0 + (sb1 - sb0) * i / bays
    s_line(mx, y0-160, mx, y0+160, "GLAZING")
for sx, sy in [(2500,9600),(5000,9600),(6700,6900),(11000,6500),(24000,6500),(30000,9000)]:
    s_line(sx, sy, sx+900, sy, "SERVICES"); s_line(sx, sy-120, sx, sy+120, "SERVICES")
    s_text(sx, sy+250, 180, "Services H/L", "SERVICES")
for cx, cy in [(900,6300),(6500,9900),(8000,8600),(16000,1200),(22000,8600),(37000,8600)]:
    s_circle(cx, cy, 180, "COLUMNS")
s_line(A_x0, A_y1, ea0, y0, "SPLAYS"); s_line(A_x0, A_y1, sb1, y0, "SPLAYS")
s_arc(12500, 6000, 1800, 200, 235, "SPLAYS"); s_text(11900, 5400, 220, "35°", "SPLAYS")
s_text(3500, 6200, 380, "Unit 0 (A)", "TEXT")
s_text(2600, 5600, 320, "Nursery-Creche / Flexible Commercial", "TEXT")
s_text(4800, 5000, 300, "192.0 m²  /  2067.2 ft²", "TEXT")
s_text(24000, 5200, 380, "Unit 0 (B)", "TEXT")
s_text(23100, 4600, 320, "Nursery-Creche / Flexible Commercial", "TEXT")
s_text(24800, 4000, 300, "168.3 m²  /  1811.5 ft²", "TEXT")
s_text(19500, A_y1 + 1800, 300, "NOTE: Units 0(A) and 0(B) to operate as one unit.", "TEXT")
s_text(20000, 1700, 220, "INT. FFL 1.700 m", "TEXT")
def s_vdim(x, ya, yb, label):
    s_line(x, ya, x, yb, "DIMS"); s_line(x-150, ya, x+150, ya, "DIMS")
    s_line(x-150, yb, x+150, yb, "DIMS"); s_text(x-250, (ya+yb)/2, 250, label, "DIMS", 90)
s_vdim(-1200, y0, A_y1, "10615"); s_vdim(17200, y0, B_y1, "8762")

svg.append("</svg>")
with open("nursery-units-plan.svg", "w") as f:
    f.write("\n".join(svg))
print("Wrote nursery-units-plan.svg")
