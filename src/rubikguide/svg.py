"""SVG drawings computed from a cube state.

Three kinds of drawing:
  * iso()      orthographic 3D view of the cube from any direction
  * top()      the U face seen from above, with the side stickers as strips
               (bottom edge of the drawing = FRONT)
  * move_box() a face seen from the front with the arrow of a move; the arrow
               direction is computed by cube.arrow_direction()
Every drawing carries a data-fig attribute so that the tests can find it.
"""
from __future__ import annotations

import math
from typing import Callable, Iterable, Mapping

import numpy as np

from . import cube as C

COLOURS = {'U': '#FFD500', 'D': '#FFFFFF', 'F': '#009B48', 'B': '#0046AD',
           'R': '#FF5800', 'L': '#C41E3A', 'X': '#C9CDD2'}   # X = grey, "does not matter"
INK = '#1d1f24'
HIGHLIGHT = '#7B2FF7'
ARROW = '#1546d6'

Display = Mapping[C.Sticker, str]


def show(state, keep: Callable[[C.Sticker, str], bool] | None = None) -> dict:
    """Map every sticker to its colour, or to grey 'X' where keep() is False."""
    out = {}
    for i, s in enumerate(C.STICKERS):
        col = state[i]
        out[s] = col if (keep is None or keep(s, col)) else 'X'
    return out


def _unit(v) -> np.ndarray:
    v = np.array(v, float)
    return v / np.linalg.norm(v)


def iso(d: Display, view=(1, 1, 1), width=150, highlight: Iterable[C.Sticker] = (), fid='') -> str:
    v = _unit(view)
    right = _unit(np.cross([0, 1, 0], v))
    up = np.cross(v, right)

    def project(q):
        q = np.array(q, float)
        return float(q @ right), float(-(q @ up))

    hl = set(highlight)
    shapes = []          # (kind, points, colour, highlighted)
    for n in C.FACE_OF_NORMAL:                       # black body of the cube
        if np.dot(n, v) <= 0:
            continue
        axes = [i for i in range(3) if n[i] == 0]
        pts = []
        for s1, s2 in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
            q = [1.5 * n[0], 1.5 * n[1], 1.5 * n[2]]
            q[axes[0]], q[axes[1]] = 1.5 * s1, 1.5 * s2
            pts.append(project(q))
        shapes.append(('body', pts, INK, False))
    for (p, n), col in d.items():                    # stickers
        if np.dot(n, v) <= 0:
            continue
        centre = np.array(p, float) + 0.5 * np.array(n, float)
        axes = [i for i in range(3) if n[i] == 0]
        pts = []
        for s1, s2 in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
            q = centre.copy()
            q[axes[0]] += 0.44 * s1
            q[axes[1]] += 0.44 * s2
            pts.append(project(q))
        shapes.append(('sticker', pts, COLOURS[col], (p, n) in hl))
    xs = [x for _, pts, _, _ in shapes for x, _ in pts]
    ys = [y for _, pts, _, _ in shapes for _, y in pts]
    pad = 0.25
    box = (min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" data-fig="{fid}" data-view="{view[0]},{view[1]},{view[2]}" '
           f'viewBox="{box[0]:.3f} {box[1]:.3f} {box[2]:.3f} {box[3]:.3f}" width="{width}">']
    outlines = []
    for kind, pts, col, h in shapes:
        s = ' '.join(f'{x:.3f},{y:.3f}' for x, y in pts)
        if kind == 'body':
            out.append(f'<polygon points="{s}" fill="{col}" stroke="{col}" stroke-width="0.12" stroke-linejoin="round"/>')
        else:
            out.append(f'<polygon class="st" points="{s}" fill="{col}" stroke="{INK}" stroke-width="0.02" stroke-linejoin="round"/>')
            if h:
                outlines.append(s)
    for s in outlines:
        out.append(f'<polygon class="hl" points="{s}" fill="none" stroke="{HIGHLIGHT}" stroke-width="0.11" stroke-linejoin="round"/>')
    out.append('</svg>')
    return ''.join(out)


# geometry of the top view
CELL, STRIP, GAP = 1.0, 0.34, 0.07
OFF = STRIP + GAP


def _cell(x: int, z: int) -> tuple[float, float]:
    return OFF + (x + 1) * CELL, OFF + (z + 1) * CELL


def top(d: Display, width=120, highlight: Iterable[tuple[int, int]] = (), arrows=(), swaps=(),
        front_label='DAVANTI', bow=0.35, fid='') -> str:
    """U face from above. Cells are addressed as (x, z): x = -1 left .. 1 right,
    z = -1 back (top of the drawing) .. 1 front (bottom of the drawing)."""
    W = 3 * CELL + 2 * OFF
    H = W + (0.55 if front_label else 0)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" data-fig="{fid}" viewBox="-0.05 -0.05 {W + 0.1:.2f} {H + 0.1:.2f}" width="{width}">',
           '<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">'
           '<path d="M0,0 L10,5 L0,10 z" fill="#111"/></marker></defs>',
           f'<rect x="{OFF - 0.04}" y="{OFF - 0.04}" width="{3 * CELL + 0.08}" height="{3 * CELL + 0.08}" rx="0.08" fill="{INK}"/>']

    def rect(x, y, w, h, col, key):
        out.append(f'<rect data-s="{key}" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="0.07" '
                   f'fill="{COLOURS[col]}" stroke="{INK}" stroke-width="0.03"/>')

    for x in (-1, 0, 1):
        for z in (-1, 0, 1):
            X, Y = _cell(x, z)
            rect(X + 0.05, Y + 0.05, CELL - 0.1, CELL - 0.1, d[((x, 1, z), (0, 1, 0))], f'U:{x}:{z}')
    for i in (-1, 0, 1):
        X, _ = _cell(i, -1)
        rect(X + 0.05, 0, CELL - 0.1, STRIP, d[((i, 1, -1), (0, 0, -1))], f'B:{i}')
        rect(X + 0.05, OFF + 3 * CELL + GAP, CELL - 0.1, STRIP, d[((i, 1, 1), (0, 0, 1))], f'F:{i}')
        _, Y = _cell(-1, i)
        rect(0, Y + 0.05, STRIP, CELL - 0.1, d[((-1, 1, i), (-1, 0, 0))], f'L:{i}')
        rect(OFF + 3 * CELL + GAP, Y + 0.05, STRIP, CELL - 0.1, d[((1, 1, i), (1, 0, 0))], f'R:{i}')
    for x, z in highlight:
        X, Y = _cell(x, z)
        out.append(f'<rect class="hl" data-cell="{x}:{z}" x="{X + 0.02:.2f}" y="{Y + 0.02:.2f}" width="{CELL - 0.04:.2f}" '
                   f'height="{CELL - 0.04:.2f}" rx="0.1" fill="none" stroke="{HIGHLIGHT}" stroke-width="0.12"/>')

    def centre(x, z):
        X, Y = _cell(x, z)
        return X + CELL / 2, Y + CELL / 2

    for (a, b), both in [(s, False) for s in arrows] + [(s, True) for s in swaps]:
        (x1, y1), (x2, y2) = centre(*a), centre(*b)
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        sx, sy, ex, ey = x1 + ux * 0.28, y1 + uy * 0.28, x2 - ux * 0.28, y2 - uy * 0.28
        mx, my = (sx + ex) / 2, (sy + ey) / 2
        cx, cy = centre(0, 0)
        start = 'marker-start="url(#ah)" ' if both else ''
        out.append(f'<path class="{"swap" if both else "arrow"}" data-from="{a[0]}:{a[1]}" data-to="{b[0]}:{b[1]}" '
                   f'd="M{sx:.2f},{sy:.2f} Q{mx + (cx - mx) * bow:.2f},{my + (cy - my) * bow:.2f} {ex:.2f},{ey:.2f}" '
                   f'fill="none" stroke="#111" stroke-width="0.055" {start}marker-end="url(#ah)"/>')
    if front_label:
        out.append(f'<text x="{W / 2:.2f}" y="{H - 0.06:.2f}" font-size="0.34" text-anchor="middle" font-family="Inter" '
                   f'font-weight="700" fill="#555" letter-spacing="0.04">{front_label}</text>')
    out.append('</svg>')
    return ''.join(out)


def move_box(move: str, width=64) -> str:
    """A face seen from the front, with the arrow of `move` (e.g. R, U', F2)."""
    base = move[0]
    double = move.endswith('2')
    direction = C.arrow_direction(base if double else move)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" data-move="{move}" data-dir="{direction}" viewBox="0 0 3.4 4.25" width="{width}">',
           f'<defs><marker id="mh" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto-start-reverse">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{ARROW}"/></marker></defs>',
           '<rect x="0.2" y="0.2" width="3" height="3" rx="0.15" fill="#fff" stroke="#222" stroke-width="0.06"/>']
    for i in (1, 2):
        out.append(f'<line x1="{0.2 + i}" y1="0.2" x2="{0.2 + i}" y2="3.2" stroke="#d6d9de" stroke-width="0.025"/>')
        out.append(f'<line x1="0.2" y1="{0.2 + i}" x2="3.2" y2="{0.2 + i}" stroke="#d6d9de" stroke-width="0.025"/>')
    layer = {'R': (2.23, 0.23, 0.94, 2.94), 'L': (0.23, 0.23, 0.94, 2.94), 'U': (0.23, 0.23, 2.94, 0.94),
             'D': (0.23, 2.23, 2.94, 0.94), 'F': (0.23, 0.23, 2.94, 2.94)}[base]
    out.append('<rect x="%s" y="%s" width="%s" height="%s" fill="#e8eefc"/>' % layer)
    a = f'stroke="{ARROW}" stroke-width="0.13" fill="none" stroke-linecap="round" marker-end="url(#mh)"'
    if base in 'RL':
        x = 2.7 if base == 'R' else 0.7
        y1, y2 = (2.85, 0.55) if direction == 'up' else (0.55, 2.85)
        bend = 0.18 if base == 'R' else -0.18
        out.append(f'<path class="arrow" d="M{x},{y1} Q{x + bend},{(y1 + y2) / 2} {x},{y2}" {a}/>')
    elif base in 'UD':
        y = 0.7 if base == 'U' else 2.7
        x1, x2 = (2.85, 0.55) if direction == 'left' else (0.55, 2.85)
        bend = 0.2 if base == 'U' else -0.2
        out.append(f'<path class="arrow" d="M{x1},{y} Q{(x1 + x2) / 2},{y + bend} {x2},{y}" {a}/>')
    else:
        r, cx, cy = 0.95, 1.7, 1.7
        dx, dy = r * math.sin(math.radians(40)), r * math.cos(math.radians(40))
        if direction == 'clockwise':     # lower-left -> over the top -> lower-right
            out.append(f'<path class="arrow" d="M{cx - dx:.3f},{cy + dy:.3f} A{r},{r} 0 1 1 {cx + dx:.3f},{cy + dy:.3f}" {a}/>')
        else:                            # lower-right -> over the top -> lower-left
            out.append(f'<path class="arrow" d="M{cx + dx:.3f},{cy + dy:.3f} A{r},{r} 0 1 0 {cx - dx:.3f},{cy + dy:.3f}" {a}/>')
    if double:
        out.append(f'<rect x="1.12" y="1.32" width="1.16" height="0.76" rx="0.2" fill="{ARROW}"/>'
                   '<text x="1.7" y="1.88" font-size="0.6" font-weight="800" text-anchor="middle" fill="#fff" font-family="Inter">2×</text>')
    label = move.replace("'", '′')
    out.append(f'<text x="1.7" y="4.05" font-size="0.75" font-weight="700" text-anchor="middle" fill="{ARROW}" font-family="Inter">{label}</text>')
    out.append('</svg>')
    return ''.join(out)


def anatomy(labels: Mapping[str, str], width=150) -> str:
    """One face with corner / edge / centre labels (labels are translated)."""
    fills = {'corner': '#ff9ec2', 'edge': '#ffd08a', 'center': '#9ec5ff'}
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" data-fig="anatomy" viewBox="0 0 3.2 3.2" width="{width}">',
           f'<rect x="0" y="0" width="3.2" height="3.2" rx="0.12" fill="{INK}"/>']
    for r in range(3):
        for c in range(3):
            kind = 'center' if (r, c) == (1, 1) else ('corner' if r != 1 and c != 1 else 'edge')
            out.append(f'<rect x="{0.12 + c}" y="{0.12 + r}" width="0.92" height="0.92" rx="0.08" fill="{fills[kind]}"/>')
            out.append(f'<text data-kind="{kind}" x="{0.58 + c}" y="{0.64 + r}" font-size="0.2" text-anchor="middle" '
                       f'font-family="Inter" font-weight="600" fill="#333">{labels[kind]}</text>')
    out.append('</svg>')
    return ''.join(out)
