"""Every drawing of the generated guide is decoded sticker by sticker and compared
with the state computed by pycuber (an implementation independent of ours).

For each "before -> moves -> after" sequence in the guide, the moves written on
the arrow are applied with pycuber and the next drawing must match the result."""
import itertools
import math
import re
from html.parser import HTMLParser

import numpy as np
import pytest
import pycuber as pc

from rubikguide import examples, layout
from rubikguide.cube import SEXY, EDGE_RIGHT, EDGE_LEFT, YELLOW_EDGES, YELLOW_CORNERS, inverse, repeat
from rubikguide.i18n import LANGUAGES, texts
from pycuber_bridge import cube, colour, is_solved

HEX = {'#FFD500': 'U', '#FFFFFF': 'D', '#009B48': 'F', '#0046AD': 'B', '#FF5800': 'R', '#C41E3A': 'L', '#C9CDD2': 'X'}
EX = examples.build(seed=2026, samples=60)


@pytest.fixture(scope='module', params=LANGUAGES)
def html(request):
    return layout.render(EX, texts(request.param), 'Test', 'test')


def svgs(html):
    return {m.group(1): m.group(0) for m in re.finditer(r'<svg[^>]*data-fig="([^"]+)".*?</svg>', html, re.S)}


# ------------------------------------------------------------------ decoding
def decode_iso(svg):
    view = tuple(int(v) for v in re.search(r'data-view="([^"]+)"', svg).group(1).split(','))
    v = np.array(view, float) / np.linalg.norm(view)
    right = np.cross([0, 1, 0], v); right /= np.linalg.norm(right)
    up = np.cross(v, right)
    expected = {}
    for p in itertools.product((-1, 0, 1), repeat=3):
        for n in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]:
            if np.dot(n, v) > 0 and all(p[i] == n[i] for i in range(3) if n[i]):
                q = np.array(p, float) + 0.5 * np.array(n, float)
                expected[(p, n)] = (q @ right, -(q @ up))

    def identify(points):
        xy = np.array([[float(a) for a in t.split(',')] for t in points.split()]).mean(0)
        best = min(expected, key=lambda k: math.dist(expected[k], xy))
        assert math.dist(expected[best], xy) < 0.02
        return best
    stickers = {identify(pts): HEX[f] for pts, f in re.findall(r'class="st" points="([^"]+)" fill="(#[0-9A-F]+)"', svg)}
    assert len(stickers) == 27
    highlight = {identify(pts) for pts in re.findall(r'class="hl" points="([^"]+)"', svg)}
    return stickers, highlight


def top_expected(c, key):
    f, *idx = key.split(':')
    idx = [int(i) for i in idx]
    if f == 'U':
        x, z = idx
        return colour(c, (x, 1, z), (0, 1, 0))
    i = idx[0]
    return {'B': lambda: colour(c, (i, 1, -1), (0, 0, -1)), 'F': lambda: colour(c, (i, 1, 1), (0, 0, 1)),
            'L': lambda: colour(c, (-1, 1, i), (-1, 0, 0)), 'R': lambda: colour(c, (1, 1, i), (1, 0, 0))}[f]()


def decode_top(svg):
    cells = {k: HEX[f] for k, f in re.findall(r'data-s="([^"]+)"[^>]*fill="(#[0-9A-F]+)"', svg)}
    assert len(cells) == 21
    hl = {tuple(int(v) for v in c.split(':')) for c in re.findall(r'class="hl" data-cell="([^"]+)"', svg)}
    return cells, hl


def matches(svg, c):
    """True if every coloured (non grey) sticker of the drawing equals pycuber's state."""
    if 'data-view' in svg:
        stickers, _ = decode_iso(svg)
        return all(col == 'X' or col == colour(c, p, n) for (p, n), col in stickers.items())
    cells, _ = decode_top(svg)
    return all(col == 'X' or col == top_expected(c, k) for k, col in cells.items())


# ------------------------------------------------------------------ flows
class FlowParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.flows, self.depth, self.in_flow = [], 0, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'div':
            self.depth += 1
            if 'data-flow' in a:
                self.in_flow = self.depth
                self.flows.append([])
            elif self.in_flow and 'arr' in a.get('class', ''):
                self.flows[-1].append(('moves', a['data-moves']))
        if tag == 'svg' and self.in_flow and 'data-fig' in a:
            self.flows[-1].append(('fig', a['data-fig']))

    def handle_endtag(self, tag):
        if tag == 'div':
            if self.in_flow == self.depth:
                self.in_flow = None
            self.depth -= 1


def find_matching_start(svg):
    """Breadth-first search over last-layer moves for a real state matching the drawing."""
    frontier, seen = [''], {''}
    for _ in range(8):
        nxt = []
        for s in frontier:
            for a in (YELLOW_EDGES, 'U', "U'"):
                t = (s + ' ' + a).strip()
                c = cube(t)
                key = str(c)
                if key in seen:
                    continue
                seen.add(key)
                if matches(svg, c):
                    return t
                nxt.append(t)
        frontier = nxt
    raise AssertionError('no real state matches the drawing')


START = {
    'daisy0': 'F2 R2 B2 L2 U',
    'stuck0': inverse(repeat(SEXY, 2)),
    'edge_right0': inverse(EDGE_RIGHT),
    'edge_left0': inverse(EDGE_LEFT),
    'yedges0': inverse(YELLOW_EDGES),
    'ycorners0': inverse(YELLOW_CORNERS),
    'orient0': 'z2 ' + repeat(SEXY, 2) + " D' " + repeat(SEXY, 4) + ' D',
}


def test_every_sequence_of_drawings(html):
    figs = svgs(html)
    p = FlowParser()
    p.feed(html)
    checked = 0
    for flow in p.flows:
        first = flow[0][1]
        if first == 'ycross_dot':
            continue                     # pattern drawings, checked below
        start = START.get(first) or find_matching_start(figs[first])
        moves = start
        for kind, value in flow:
            if kind == 'moves':
                moves += ' ' + value
            else:
                assert matches(figs[value], cube(moves)), f'{value} does not match after "{moves}"'
                checked += 1
        if first == 'orient0':
            assert is_solved(cube(moves)), 'the last drawing of step 7 must be the solved cube'
    assert checked >= 20


def test_single_drawings(html):
    figs = svgs(html)
    for fid in ('cover', 'notation'):
        st, _ = decode_iso(figs[fid])
        assert 'X' not in st.values() and matches(figs[fid], cube())
    assert matches(figs['after_R'], cube('R'))
    for face, k in (('R', 1), ('U', 3), ('F', 5)):
        svg = figs[f'corner_{face}']
        c = cube(inverse(repeat(SEXY, k)))
        st, hl = decode_iso(svg)
        assert matches(svg, c) and {p for p, _ in hl} == {(1, 1, 1)}
        white = [n for (p, n), col in st.items() if p == (1, 1, 1) and col == 'D']
        assert white == [{'R': (1, 0, 0), 'U': (0, 1, 0), 'F': (0, 0, 1)}[face]]
        assert is_solved(cube(inverse(repeat(SEXY, k)) + ' ' + repeat(SEXY, k)))
    assert matches(figs['corner_done'], cube())
    assert matches(figs['cross_bottom'], cube())
    assert matches(figs['daisy_top'], cube('F2 R2 B2 L2 U'))
    assert matches(figs['ycorners1'], cube()) and matches(figs['yedges1'], cube())


def yellow_pattern(svg):
    cells, _ = decode_top(svg)
    names = {'U:0:-1': 'back', 'U:1:0': 'right', 'U:0:1': 'front', 'U:-1:0': 'left'}
    assert cells['U:0:0'] == 'U'
    return {n for k, n in names.items() if cells[k] == 'U'}


def test_yellow_cross_drawings(html):
    figs = svgs(html)
    assert yellow_pattern(figs['ycross_dot']) == set()
    assert yellow_pattern(figs['ycross_L9']) == {'back', 'left'}
    assert yellow_pattern(figs['ycross_line']) == {'left', 'right'}
    assert yellow_pattern(figs['ycross_cross']) == {'back', 'right', 'front', 'left'}
    assert yellow_pattern(figs['ycross_L_out']) == {'front', 'right'}
    assert yellow_pattern(figs['ycross_vline']) == {'back', 'front'}
    assert len(yellow_pattern(figs['imp_flip'])) == 3          # impossible on a real cube


def test_corner_arrows_follow_the_algorithm(html):
    svg = svgs(html)['ycorners0']
    arrows = {(tuple(map(int, a.split(':'))), tuple(map(int, b.split(':'))))
              for a, b in re.findall(r'class="arrow" data-from="([^"]+)" data-to="([^"]+)"', svg)}
    before, after = cube(inverse(YELLOW_CORNERS)), cube()

    def corner(c, x, z):
        return sorted(colour(c, (x, 1, z), n) for n in [(0, 1, 0), (x, 0, 0), (0, 0, z)])
    assert len(arrows) == 3
    for (x1, z1), (x2, z2) in arrows:              # the piece drawn at the tail ends up at the head
        assert corner(before, x1, z1) == corner(after, x2, z2)
    assert corner(before, -1, 1) == corner(after, -1, 1)
    _, hl = decode_top(svg)
    assert hl == {(-1, 1)}


def test_swap_arrow(html):
    svg = svgs(html)['yedges0']
    a, b = re.search(r'class="swap" data-from="([^"]+)" data-to="([^"]+)"', svg).groups()
    assert {a, b} == {'0:1', '-1:0'}                   # front <-> left
    _, hl = decode_top(svg)
    assert hl == {(0, -1), (1, 0)}                     # back and right highlighted


def test_move_boxes(html):
    rows = re.findall(r'<div class="moves" data-moves="([^"]+)">(.*?)</div></div>(?!<div class="mv">)', html, re.S)
    assert rows
    for moves, body in re.findall(r'<div class="moves" data-moves="([^"]+)">((?:<div class="mv">.*?</svg></div>)+)', html, re.S):
        drawn = re.findall(r'data-move="([^"]+)" data-dir="([^"]+)"', body)
        assert ' '.join(m for m, _ in drawn) == moves
        for m, d in drawn:
            base = m.rstrip('2')
            assert d == {'R': 'up', "R'": 'down', 'L': 'down', "L'": 'up', 'U': 'left', "U'": 'right',
                         'D': 'right', "D'": 'left', 'F': 'clockwise', "F'": 'counterclockwise'}[base]
    # the drawn path really points that way
    for svg in re.findall(r'<svg[^>]*data-move=.*?</svg>', html, re.S):
        d = re.search(r'data-dir="([^"]+)"', svg).group(1)
        path = re.search(r'class="arrow" d="([^"]+)"', svg).group(1)
        nums = [float(v) for v in re.findall(r'-?\d+\.?\d*', path)]
        if d in ('up', 'down'):
            assert (nums[5] < nums[1]) == (d == 'up')
        elif d in ('left', 'right'):
            assert (nums[4] < nums[0]) == (d == 'left')
        else:
            sweep = re.search(r'A[\d.]+,[\d.]+ 0 1 (\d)', path).group(1)
            assert (sweep == '1') == (d == 'clockwise')


def internal_matches(svg, state):
    """For the impossible cubes (which pycuber cannot represent) compare with our own model."""
    from rubikguide import cube as C
    if 'data-view' in svg:
        stickers, _ = decode_iso(svg)
        return all(col == 'X' or col == C.sticker(state, p, n) for (p, n), col in stickers.items())
    cells, _ = decode_top(svg)
    ok = True
    for key, col in cells.items():
        f, *idx = key.split(':')
        idx = [int(i) for i in idx]
        if f == 'U':
            exp = C.sticker(state, (idx[0], 1, idx[1]), (0, 1, 0))
        else:
            i = idx[0]
            exp = {'B': lambda: C.sticker(state, (i, 1, -1), (0, 0, -1)), 'F': lambda: C.sticker(state, (i, 1, 1), (0, 0, 1)),
                   'L': lambda: C.sticker(state, (-1, 1, i), (-1, 0, 0)), 'R': lambda: C.sticker(state, (1, 1, i), (1, 0, 0))}[f]()
        ok &= col == 'X' or col == exp
    return ok


def test_impossible_cube_drawings(html):
    from rubikguide import cube as C
    figs = svgs(html)
    swapped = C.swap_pieces(C.SOLVED, (1, 1, 1), (-1, 1, 1))
    assert internal_matches(figs['imp_swap'], swapped)
    cells, hl = decode_top(figs['imp_swap'])
    assert 'X' not in cells.values() and hl == {(1, -1), (-1, -1)}       # the two corners still in place
    assert internal_matches(figs['imp_twist'], EX.states['imp_twist'])
    assert internal_matches(figs['imp_flip'], EX.states['imp_flip'])


def test_every_drawing_is_checked(html):
    """No drawing may escape the tests above."""
    figs = set(svgs(html))
    p = FlowParser()
    p.feed(html)
    in_flows = {v for flow in p.flows for kind, v in flow if kind == 'fig'}
    singles = {'cover', 'notation', 'after_R', 'corner_R', 'corner_U', 'corner_F', 'corner_done', 'cross_bottom', 'daisy_top',
               'ycorners1', 'yedges1', 'ycross_dot', 'ycross_L9', 'ycross_line', 'ycross_cross', 'ycross_L_out', 'ycross_vline',
               'imp_flip', 'imp_swap', 'imp_twist', 'ycorners0', 'yedges0', 'anatomy'}
    assert figs - in_flows - singles == set(), figs - in_flows - singles
    n_moves = len(re.findall(r'<svg[^>]*data-move=', html))
    assert n_moves == 59


def test_anatomy(html):
    svg = svgs(html)['anatomy']
    kinds = re.findall(r'data-kind="([^"]+)" x="([\d.]+)" y="([\d.]+)"', svg)
    for kind, x, y in kinds:
        c, r = round(float(x) - 0.58), round(float(y) - 0.64)
        assert kind == ('center' if (r, c) == (1, 1) else 'corner' if r != 1 and c != 1 else 'edge')
    assert len(kinds) == 9
