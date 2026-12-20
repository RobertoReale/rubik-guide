"""Sticker-level model of the 3x3x3 Rubik's Cube.

Every sticker is identified by the position of its cubie (x, y, z in {-1, 0, 1})
and by its outward normal.  Axes: x points right, y up, z towards the viewer
(the front face).  A face turn is a 90 degree rotation of all stickers whose
cubie lies in that layer; a whole-cube rotation rotates every sticker.

A cube state is a tuple of 54 face letters (U, D, F, B, R, L): the letter is the
colour of the sticker, named after the face it belongs to when the cube is solved.
Colour scheme used in the guide: U yellow, D white, F green, B blue, R orange, L red.
"""
from __future__ import annotations

import itertools
import random
from typing import Iterable, Sequence

import numpy as np

Vec = tuple[int, int, int]
Sticker = tuple[Vec, Vec]
State = tuple[str, ...]

FACE_OF_NORMAL: dict[Vec, str] = {
    (1, 0, 0): 'R', (-1, 0, 0): 'L', (0, 1, 0): 'U',
    (0, -1, 0): 'D', (0, 0, 1): 'F', (0, 0, -1): 'B',
}
NORMAL_OF_FACE = {f: n for n, f in FACE_OF_NORMAL.items()}

# face -> (axis index, side)
_FACE_AXIS = {'R': (0, 1), 'L': (0, -1), 'U': (1, 1), 'D': (1, -1), 'F': (2, 1), 'B': (2, -1)}
# whole-cube rotations follow the face they are named after: x like R, y like U, z like F
_ROT_AXIS = {'x': 0, 'y': 1, 'z': 2}


def _rotation(axis: int, quarter_turns: int) -> np.ndarray:
    """Integer rotation matrix: quarter_turns * 90 degrees, counter-clockwise
    (right-hand rule) around the given axis."""
    c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][quarter_turns % 4]
    if axis == 0:
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == 1:
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def _all_stickers() -> list[Sticker]:
    out = []
    for p in itertools.product((-1, 0, 1), repeat=3):
        for n in FACE_OF_NORMAL:
            if all(p[i] == n[i] for i in range(3) if n[i] != 0):
                out.append((p, n))
    return sorted(out)


STICKERS: list[Sticker] = _all_stickers()
INDEX: dict[Sticker, int] = {s: i for i, s in enumerate(STICKERS)}
SOLVED: State = tuple(FACE_OF_NORMAL[n] for _, n in STICKERS)
assert len(STICKERS) == 54


def _permutation(matrix: np.ndarray, layer: tuple[int, int] | None) -> list[int]:
    """new_state[i] = old_state[perm[i]] for the rotation `matrix` applied to the
    stickers of `layer` = (axis, side), or to the whole cube if layer is None."""
    perm = list(range(54))
    for j, (p, n) in enumerate(STICKERS):
        if layer is None or p[layer[0]] == layer[1]:
            p2 = tuple(int(v) for v in matrix @ np.array(p))
            n2 = tuple(int(v) for v in matrix @ np.array(n))
            perm[INDEX[(p2, n2)]] = j
    return perm


_BASE: dict[str, list[int]] = {}
for _f, (_axis, _side) in _FACE_AXIS.items():
    # clockwise when looking at the face from outside = clockwise around the
    # outward normal = negative rotation around +axis for side +1
    _BASE[_f] = _permutation(_rotation(_axis, -_side), (_axis, _side))
for _r, _axis in _ROT_AXIS.items():
    _BASE[_r] = _permutation(_rotation(_axis, -1), None)


def _parse(token: str) -> tuple[str, int]:
    token = token.replace('′', "'").replace('’', "'")
    base = token[0]
    if base not in _BASE:
        raise ValueError(f'unknown move: {token}')
    suffix = token[1:]
    turns = {'': 1, "'": 3, '2': 2, "2'": 2}.get(suffix)
    if turns is None:
        raise ValueError(f'unknown move suffix: {token}')
    return base, turns


def apply(state: Sequence[str], moves: str) -> State:
    """Apply a space-separated sequence of moves, e.g. "R U R' U' y2 D2"."""
    st = list(state)
    for token in moves.split():
        base, turns = _parse(token)
        perm = _BASE[base]
        for _ in range(turns):
            st = [st[i] for i in perm]
    return tuple(st)


def inverse(moves: str) -> str:
    out = []
    for token in reversed(moves.split()):
        base, turns = _parse(token)
        out.append(base + {1: "'", 2: '2', 3: ''}[turns])
    return ' '.join(out)


def repeat(moves: str, n: int) -> str:
    return ' '.join([moves] * n)


# ----------------------------------------------------------------- queries
def sticker(state: Sequence[str], pos: Vec, normal: Vec) -> str:
    return state[INDEX[(pos, normal)]]


def center(state: Sequence[str], face: str) -> str:
    n = NORMAL_OF_FACE[face]
    return state[INDEX[(n, n)]]


def piece(state: Sequence[str], pos: Vec) -> set[str]:
    return {state[i] for i, (p, _) in enumerate(STICKERS) if p == pos}


def find_piece(state: Sequence[str], colours: Iterable[str]) -> Vec | None:
    want = set(colours)
    for pos in {p for p, _ in STICKERS}:
        if sum(1 for v in pos if v) == len(want) and piece(state, pos) == want:
            return pos
    return None


def facing(state: Sequence[str], pos: Vec, colour: str) -> Vec | None:
    """Normal of the sticker of colour `colour` on the cubie at `pos`."""
    for i, (p, n) in enumerate(STICKERS):
        if p == pos and state[i] == colour:
            return n
    return None


def is_solved(state: Sequence[str]) -> bool:
    return all(state[i] == center(state, FACE_OF_NORMAL[n]) for i, (_, n) in enumerate(STICKERS))


def first_two_layers_solved(state: Sequence[str]) -> bool:
    """Bottom and middle layer solved (relative to the centres)."""
    return all(state[i] == center(state, FACE_OF_NORMAL[n])
               for i, (p, n) in enumerate(STICKERS) if p[1] <= 0)


# last-layer slots (yellow on U); names are language independent keys
EDGE_SLOTS: dict[str, Sticker] = {
    'back': ((0, 1, -1), (0, 0, -1)), 'right': ((1, 1, 0), (1, 0, 0)),
    'front': ((0, 1, 1), (0, 0, 1)), 'left': ((-1, 1, 0), (-1, 0, 0)),
}
CORNER_SLOTS: dict[str, Vec] = {
    'front-right': (1, 1, 1), 'front-left': (-1, 1, 1),
    'back-right': (1, 1, -1), 'back-left': (-1, 1, -1),
}
OPPOSITE_PAIRS = ({'back', 'front'}, {'left', 'right'})


def oriented_edges(state: Sequence[str]) -> set[str]:
    """U-layer edges whose U sticker has the colour of the U centre."""
    u = center(state, 'U')
    return {name for name, (p, _) in EDGE_SLOTS.items() if sticker(state, p, (0, 1, 0)) == u}


def aligned_edges(state: Sequence[str]) -> set[str]:
    """U-layer edges whose side sticker matches the centre of that side."""
    return {name for name, (p, n) in EDGE_SLOTS.items()
            if sticker(state, p, n) == center(state, FACE_OF_NORMAL[n])}


def placed_corners(state: Sequence[str]) -> set[str]:
    """U-layer corners whose three colours are those of the three surrounding centres."""
    out = set()
    for name, p in CORNER_SLOTS.items():
        faces = {center(state, 'U'), center(state, 'R' if p[0] > 0 else 'L'), center(state, 'F' if p[2] > 0 else 'B')}
        if piece(state, p) == faces:
            out.add(name)
    return out


def arrow_direction(move: str) -> str:
    """How the front stickers of the turning layer move, seen from the front.
    Derived from the model itself (used to draw the arrows)."""
    base, _ = _parse(move)
    labels = tuple(str(i) for i in range(54))
    if base in 'RL':
        src = ((1 if base == 'R' else -1, 0, 1), (0, 0, 1))
    elif base in 'UD':
        src = ((0, 1 if base == 'U' else -1, 1), (0, 0, 1))
    elif base == 'F':
        src = ((0, 1, 1), (0, 0, 1))
    else:
        raise ValueError(move)
    after = apply(labels, move)
    new_pos = STICKERS[after.index(str(INDEX[src]))][0]
    if base in 'RL':
        return 'up' if new_pos[1] > 0 else 'down'
    if base in 'UD':
        return 'left' if new_pos[0] < 0 else 'right'
    return 'clockwise' if new_pos[0] > 0 else 'counterclockwise'


# ----------------------------------------------------------------- algorithms of the guide
SEXY = "R U R' U'"
EDGE_RIGHT = "U R U' R' U' F' U F"
EDGE_LEFT = "U' L' U L U F U' F'"
YELLOW_CROSS = "F R U R' U' F'"
YELLOW_EDGES = "R U R' U R U2 R' U"
YELLOW_CORNERS = "R U' L' U R' U' L U"
# keeps everything solved except the twist of two U corners (used to make test states)
_TWIST_PAIR = repeat("R' D' R D", 2) + " U " + repeat("R' D' R D", 4) + " U'"
_LAST_LAYER_GENERATORS = ['U', "U'", YELLOW_CROSS, YELLOW_EDGES, YELLOW_CORNERS, _TWIST_PAIR,
                          "R U R' U R U2 R'", "R U R' U' R' F R2 U' R' U' R U R' F'"]


def random_last_layer(rng: random.Random, n: int = 25) -> State:
    """Random state with the first two layers solved (yellow layer scrambled)."""
    st = SOLVED
    for _ in range(n):
        st = apply(st, rng.choice(_LAST_LAYER_GENERATORS))
    return st


# ----------------------------------------------------------------- sticker surgery (impossible states)
def flip_edge(state: Sequence[str], pos: Vec) -> State:
    idx = [i for i, (p, _) in enumerate(STICKERS) if p == pos]
    assert len(idx) == 2
    st = list(state)
    st[idx[0]], st[idx[1]] = st[idx[1]], st[idx[0]]
    return tuple(st)


def twist_corner(state: Sequence[str], pos: Vec) -> State:
    idx = [i for i, (p, _) in enumerate(STICKERS) if p == pos]
    assert len(idx) == 3
    st = list(state)
    vals = [st[i] for i in idx]
    for i, v in zip(idx, vals[1:] + vals[:1]):
        st[i] = v
    return tuple(st)


def swap_side_stickers(state: Sequence[str], a: Sticker, b: Sticker) -> State:
    st = list(state)
    st[INDEX[a]], st[INDEX[b]] = st[INDEX[b]], st[INDEX[a]]
    return tuple(st)


def swap_pieces(state: Sequence[str], a: Vec, b: Vec) -> State:
    """Physically exchange two U-layer pieces, keeping their U sticker on top
    (what happens if the cube is taken apart and reassembled carelessly)."""
    st = list(state)

    def turn_to(src: Vec, dst: Vec) -> np.ndarray:
        for q in range(4):
            m = _rotation(1, q)
            if tuple(int(v) for v in m @ np.array(src)) == dst:
                return m
        raise ValueError('pieces are not in the same U layer')
    for src, dst in ((a, b), (b, a)):
        m = turn_to(src, dst)
        for i, (p, n) in enumerate(STICKERS):
            if p == src:
                p2 = tuple(int(v) for v in m @ np.array(p))
                n2 = tuple(int(v) for v in m @ np.array(n))
                st[INDEX[(p2, n2)]] = state[i]
    return tuple(st)
