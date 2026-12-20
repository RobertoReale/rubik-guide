"""Example states shown in the guide, and the checks that prove every claim.

Nothing in the guide is drawn by hand: each picture is one of the states built
here, and each sentence of the guide that states a fact about the cube has a
check below.  build() raises AssertionError if any check fails, so a wrong
guide cannot be generated.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field

from . import cube as C
from .cube import (SOLVED, SEXY, EDGE_RIGHT, EDGE_LEFT, YELLOW_CROSS, YELLOW_EDGES, YELLOW_CORNERS,
                   apply, inverse, repeat)

U_TURNS = ['', 'U', "U'", 'U2']
Y_TURNS = ['', 'y', "y'", 'y2']
ADJACENT = [{'back', 'right'}, {'right', 'front'}, {'front', 'left'}, {'left', 'back'}]


@dataclass
class Examples:
    states: dict = field(default_factory=dict)   # name -> state
    moves: dict = field(default_factory=dict)    # name -> move sequence shown in the guide
    data: dict = field(default_factory=dict)     # anything else (lists, numbers)
    checks: list = field(default_factory=list)   # (key, params)

    def check(self, condition: bool, key: str, **params) -> None:
        if not condition:
            raise AssertionError(f'check failed: {key} {params}')
        self.checks.append((key, params))


def _front_cross_done(st) -> bool:
    return C.sticker(st, (0, -1, 1), (0, -1, 0)) == C.center(st, 'D') and C.sticker(st, (0, -1, 1), (0, 0, 1)) == C.center(st, 'F')


def _cross_done(st) -> bool:
    return all(_front_cross_done(apply(st, r)) for r in Y_TURNS)


def _first(options, predicate):
    for o in options:
        if predicate(o):
            return o
    raise AssertionError('no option satisfies the predicate')


# ----------------------------------------------------------------- the guide's procedures, as code
def solve_yellow_cross(st, rng):
    """Step 4 as written in the guide."""
    for _ in range(4):
        o = C.oriented_edges(st)
        if len(o) == 4:
            return st
        if o and o not in ({'back', 'left'}, {'left', 'right'}):
            st = apply(st, _first(U_TURNS, lambda u: C.oriented_edges(apply(st, u)) in ({'back', 'left'}, {'left', 'right'})))
        st = apply(st, YELLOW_CROSS)
    raise AssertionError('yellow cross not reached')


def solve_yellow_edges(st):
    """Step 5 as written in the guide (U turns, whole-cube turn, algorithm)."""
    for _ in range(4):
        u = next((u for u in U_TURNS if len(C.aligned_edges(apply(st, u))) == 4), None)
        if u is not None:
            return apply(st, u)
        u = next((u for u in U_TURNS if C.aligned_edges(apply(st, u)) in ADJACENT), None)
        if u is not None:
            st = apply(st, u)
            st = apply(st, _first(Y_TURNS, lambda r: C.aligned_edges(apply(st, r)) == {'back', 'right'}))
        st = apply(st, YELLOW_EDGES)     # adjacent pair at back+right, or "opposite" case from any side
    raise AssertionError('yellow edges not solved')


def solve_yellow_corner_positions(st):
    """Step 6 as written in the guide.  Returns (state, applications, counts seen)."""
    seen = [len(C.placed_corners(st))]
    n = 0
    if not C.placed_corners(st):
        st = apply(st, YELLOW_CORNERS)
        n += 1
        seen.append(len(C.placed_corners(st)))
    while len(C.placed_corners(st)) < 4:
        st = apply(st, _first(Y_TURNS, lambda r: 'front-left' in C.placed_corners(apply(st, r))))
        st = apply(st, YELLOW_CORNERS)
        n += 1
        seen.append(len(C.placed_corners(st)))
        if n > 4:
            raise AssertionError('corners not placed')
    return st, n, seen


def orient_yellow_corners(st):
    """Step 7 as written in the guide (cube held yellow down).  Returns (state, sexy-move counts)."""
    counts = []
    for _ in range(4):
        turns = 0
        while C.sticker(st, (1, -1, 1), (0, -1, 0)) == C.center(st, 'D') and turns < 4:
            st = apply(st, "D'")
            turns += 1
        if turns == 4:
            break
        n = 0
        while C.sticker(st, (1, -1, 1), (0, -1, 0)) != C.center(st, 'D'):
            st = apply(st, SEXY)
            n += 1
            if n > 6:
                raise AssertionError('corner never oriented')
        counts.append(n)
    return st, counts


def build(seed: int = 2026, samples: int = 300) -> Examples:
    rng = random.Random(seed)
    ex = Examples()
    S = SOLVED

    # ------------------------------------------------------------- notation
    dirs = {m: C.arrow_direction(m) for m in ["R", "R'", "L", "L'", "U", "U'", "D", "D'", "F", "F'"]}
    ex.check(dirs == {'R': 'up', "R'": 'down', 'L': 'down', "L'": 'up', 'U': 'left', "U'": 'right',
                      'D': 'right', "D'": 'left', 'F': 'clockwise', "F'": 'counterclockwise'}, 'arrows')
    ex.check(C.is_solved(apply(S, repeat(SEXY, 6))) and not any(C.is_solved(apply(S, repeat(SEXY, k))) for k in range(1, 6)), 'sexy6')
    ex.states['after_R'] = apply(S, 'R')

    # ------------------------------------------------------------- 1 white cross (daisy)
    daisy = apply(S, 'F2 R2 B2 L2 U')
    ex.check(all(C.sticker(daisy, p, (0, 1, 0)) == 'D' for p in [(0, 1, 1), (1, 1, 0), (0, 1, -1), (-1, 1, 0)]), 'daisy_petals')
    turn = _first(['U', "U'", 'U2'], lambda u: C.sticker(apply(daisy, u), (0, 1, 1), (0, 0, 1)) == 'F')
    ex.states.update(daisy0=daisy, daisy1=apply(daisy, turn), daisy2=apply(daisy, turn + ' F2'))
    ex.moves['daisy_turn'] = turn
    good = 0
    for _ in range(samples):
        st = apply(S, 'F2 R2 B2 L2 ' + ' '.join(rng.choice(['U', "U'", 'U2', 'y', "y'"]) for _ in range(6)))
        for _p in range(4):
            # hold in front a face whose white edge is not down yet
            st = apply(st, _first(Y_TURNS, lambda r: not _front_cross_done(apply(st, r))))
            # turn U until the petal in front has its side colour equal to the front centre
            st = apply(st, _first(U_TURNS, lambda u: C.sticker(apply(st, u), (0, 1, 1), (0, 1, 0)) == 'D'
                                  and C.sticker(apply(st, u), (0, 1, 1), (0, 0, 1)) == C.center(st, 'F')))
            st = apply(st, 'F2')
        good += _cross_done(st)
    ex.check(good == samples, 'daisy_random', n=samples)

    # ------------------------------------------------------------- 2 white corners
    cases = []
    for k in range(1, 6):
        st = apply(S, inverse(repeat(SEXY, k)))
        if C.find_piece(st, 'DFR') == (1, 1, 1):
            white = C.FACE_OF_NORMAL[C.facing(st, (1, 1, 1), 'D')]
            cases.append((white, k, st))
    ex.check(sorted((w, k) for w, k, _ in cases) == [('F', 5), ('R', 1), ('U', 3)], 'corner_counts')
    ex.data['corner_cases'] = sorted(cases, key=lambda c: c[1])
    counts = {}
    stuck = stuck_ok = 0
    for _ in range(samples):
        st = apply(S, ' '.join(rng.choice(['U', "U'", SEXY, inverse(SEXY)]) for _ in range(12)))
        where = C.find_piece(st, 'DFR')
        if where == (1, -1, 1):
            if C.facing(st, where, 'D') == (0, -1, 0):
                continue
            stuck += 1
            st = apply(st, SEXY)
            stuck_ok += C.find_piece(st, 'DFR') == (1, 1, 1)
        st = apply(st, _first(U_TURNS, lambda u: C.find_piece(apply(st, u), 'DFR') == (1, 1, 1)))
        white = C.FACE_OF_NORMAL[C.facing(st, (1, 1, 1), 'D')]
        n = 0
        while not (C.sticker(st, (1, -1, 1), (0, -1, 0)) == 'D' and C.find_piece(st, 'DFR') == (1, -1, 1)):
            st = apply(st, SEXY)
            n += 1
        counts.setdefault(white, set()).add(n)
    ex.check(counts == {'R': {1}, 'U': {3}, 'F': {5}}, 'corner_counts_random', n=samples)
    ex.check(stuck > 0 and stuck == stuck_ok, 'corner_stuck', n=stuck)
    st = apply(S, inverse(repeat(SEXY, 2)))
    ex.check(C.find_piece(st, 'DFR') == (1, -1, 1) and C.facing(st, (1, -1, 1), 'D') != (0, -1, 0), 'corner_stuck_example')
    ex.states.update(stuck0=st, stuck1=apply(st, SEXY))

    # ------------------------------------------------------------- 3 second layer
    for name, alg, slot, top_colour in [('right', EDGE_RIGHT, 'FR', 'R'), ('left', EDGE_LEFT, 'FL', 'L')]:
        st = apply(S, inverse(alg))
        ex.check(C.find_piece(st, slot) == (0, 1, 1) and C.sticker(st, (0, 1, 1), (0, 0, 1)) == 'F'
                 and C.sticker(st, (0, 1, 1), (0, 1, 0)) == top_colour, f'edge_{name}_start')
        ex.states[f'edge_{name}'] = st
    ok = total = 0
    for _ in range(samples):
        st = apply(S, ' '.join(rng.choice(['U', "U'", EDGE_RIGHT, inverse(EDGE_RIGHT)]) for _ in range(10)))
        if C.find_piece(st, 'FR') == (1, 0, 1):
            if C.is_solved(st) or C.first_two_layers_solved(st):
                continue
            st = apply(st, EDGE_RIGHT)          # stuck edge: kick it out with any top edge
        # turn U until the side colour matches the centre below, then look at the top colour
        for u in U_TURNS:
            t = apply(st, u)
            if C.find_piece(t, 'FR') == (0, 1, 1) and C.sticker(t, (0, 1, 1), (0, 0, 1)) == 'F':
                ok += C.first_two_layers_solved(apply(t, EDGE_RIGHT)); total += 1
                break
            if C.find_piece(t, 'FR') == (1, 1, 0) and C.sticker(t, (1, 1, 0), (1, 0, 0)) == 'R':
                t = apply(t, 'y')               # hold the orange face in front: top colour = centre on the left
                ok += C.first_two_layers_solved(apply(t, EDGE_LEFT)); total += 1
                break
    ex.check(total > samples // 2 and ok == total, 'edges_random', n=total)

    # ------------------------------------------------------------- 4 yellow cross
    dot = next(s for s in (C.random_last_layer(rng) for _ in range(500)) if not C.oriented_edges(s))
    L_out = apply(dot, YELLOW_CROSS)
    ex.check(C.oriented_edges(L_out) == {'front', 'right'}, 'cross_dot')
    turn = _first(['U', "U'", 'U2'], lambda u: C.oriented_edges(apply(L_out, u)) == {'back', 'left'})
    L9 = apply(L_out, turn)
    line = apply(L9, YELLOW_CROSS)
    cross = apply(line, YELLOW_CROSS)
    vline = apply(line, 'U')
    ex.check(C.oriented_edges(line) == {'left', 'right'}, 'cross_L')
    ex.check(len(C.oriented_edges(cross)) == 4, 'cross_line')
    ex.check(not C.oriented_edges(apply(vline, YELLOW_CROSS)), 'cross_vline')
    ex.states.update(dot=dot, L_out=L_out, L9=L9, line=line, cross=cross, vline=vline)
    ex.moves['L_turn'] = turn
    trans, kept = {}, True
    for _ in range(samples):
        st = C.random_last_layer(rng)
        t = apply(st, YELLOW_CROSS)
        kept &= C.first_two_layers_solved(t)
        trans.setdefault(frozenset(C.oriented_edges(st)), set()).add(frozenset(C.oriented_edges(t)))
    f = frozenset
    ex.check(trans[f()] == {f({'front', 'right'})} and trans[f({'back', 'left'})] == {f({'left', 'right'})}
             and trans[f({'left', 'right'})] == {f({'back', 'right', 'front', 'left'})} and kept, 'cross_random', n=samples)

    # ------------------------------------------------------------- 5 yellow edges
    eb = apply(S, inverse(YELLOW_EDGES))
    ex.check(C.aligned_edges(eb) == {'back', 'right'} and len(C.oriented_edges(eb)) == 4, 'yedges_example')
    ex.check(len(C.aligned_edges(apply(eb, YELLOW_EDGES))) == 4, 'yedges_solves')
    ex.states['edges_before'] = eb
    # an "opposite" example: found by breadth-first search
    opp, seen, frontier = None, {S}, [S]
    while opp is None:
        nxt = []
        for st in frontier:
            for a in [YELLOW_EDGES, 'U', "U'"]:
                t = apply(st, a)
                if t in seen:
                    continue
                seen.add(t)
                nxt.append(t)
                if C.aligned_edges(t) == {'back', 'front'} and not any(C.aligned_edges(apply(t, u)) in ADJACENT for u in U_TURNS):
                    opp = opp or t
        frontier = nxt
    o1 = apply(opp, YELLOW_EDGES)
    u = _first(U_TURNS, lambda u: C.aligned_edges(apply(o1, u)) in ADJACENT)
    o1 = apply(o1, u)
    r = _first(Y_TURNS, lambda r: C.aligned_edges(apply(o1, r)) == {'back', 'right'})
    o2 = apply(o1, r)
    o3 = apply(o2, YELLOW_EDGES)
    ex.check(len(C.aligned_edges(o3)) == 4, 'yedges_opposite_example')
    ex.states.update(opp0=opp, opp1=o1, opp2=o2, opp3=o3)
    ex.moves.update(opp_u=u, opp_y=r)
    always2 = fixed = True
    solved_edges = 0
    for _ in range(samples):
        st = solve_yellow_cross(C.random_last_layer(rng), rng)
        always2 &= max(len(C.aligned_edges(apply(st, u))) for u in U_TURNS) >= 2
        # the algorithm keeps back and right, swaps front and left
        st2 = apply(st, YELLOW_EDGES)
        side = lambda s, k: C.sticker(s, *C.EDGE_SLOTS[k])
        fixed &= side(st2, 'back') == side(st, 'back') and side(st2, 'right') == side(st, 'right') \
            and side(st2, 'front') == side(st, 'left') and side(st2, 'left') == side(st, 'front')
        st = solve_yellow_edges(st)
        solved_edges += len(C.aligned_edges(st)) == 4 and len(C.oriented_edges(st)) == 4 and C.first_two_layers_solved(st)
    ex.check(always2, 'yedges_always2', n=samples)
    ex.check(fixed, 'yedges_fixed', n=samples)
    ex.check(solved_edges == samples, 'yedges_random', n=samples)

    # ------------------------------------------------------------- 6 yellow corner positions
    cb = apply(S, inverse(YELLOW_CORNERS))
    ex.check(C.placed_corners(cb) == {'front-left'} and len(C.aligned_edges(cb)) == 4, 'ycorners_example')
    ex.check(len(C.placed_corners(apply(cb, YELLOW_CORNERS))) == 4, 'ycorners_solves')
    ex.states['corners_before'] = cb
    labels = tuple(str(i) for i in range(54))
    after = apply(labels, YELLOW_CORNERS)
    cycle = []
    for name, p in C.CORNER_SLOTS.items():
        k = (p, (0, 1, 0))
        new = C.STICKERS[after.index(str(C.INDEX[k]))][0]
        if new != p:
            cycle.append(((p[0], p[2]), (new[0], new[2])))
    ex.check(len(cycle) == 3 and all((-1, 1) not in a for a in cycle), 'ycorners_cycle')
    ex.data['corner_cycle'] = cycle
    seen_counts, max_n = set(), 0
    for _ in range(samples):
        st = solve_yellow_edges(solve_yellow_cross(C.random_last_layer(rng), rng))
        st, n, seen = solve_yellow_corner_positions(st)
        seen_counts |= set(seen)
        max_n = max(max_n, n)
        if not (C.first_two_layers_solved(st) and len(C.aligned_edges(st)) == 4):
            raise AssertionError('corners broke something')
    ex.check(seen_counts <= {0, 1, 4}, 'ycorners_never2', n=samples)
    ex.check(max_n <= 3, 'ycorners_random', n=samples)   # 1 (from zero) + at most 2

    # ------------------------------------------------------------- 7 orientation (cube upside down)
    flipped = apply(S, 'z2')
    ex.check(C.center(flipped, 'D') == 'U' and C.center(flipped, 'F') == 'F', 'flip_z2')
    T0 = apply(flipped, repeat(SEXY, 2) + " D' " + repeat(SEXY, 4) + ' D')
    frames, st, pending = [(T0, '')], T0, 0
    for _ in range(4):
        while C.sticker(st, (1, -1, 1), (0, -1, 0)) == 'U' and pending < 4:
            st = apply(st, "D'")
            pending += 1
        n = 0
        while C.sticker(st, (1, -1, 1), (0, -1, 0)) != 'U':
            st = apply(st, SEXY)
            n += 1
        if n:
            if pending:
                frames.append((apply(frames[-1][0], repeat("D'", pending)), repeat("D'", pending)))
            frames.append((st, repeat(SEXY, n)))
            pending = 0
        if all(C.sticker(st, p, (0, -1, 0)) == 'U' for p in [(1, -1, 1), (-1, -1, 1), (1, -1, -1), (-1, -1, -1)]):
            break
    adj = _first(['', 'D', "D'", 'D2'], lambda d: apply(st, d) == flipped)
    frames.append((apply(st, adj), adj))
    ex.check(frames[-1][0] == flipped, 'orient_example')
    ex.data['orient_frames'] = frames
    all_counts, solved = set(), 0
    for _ in range(samples):
        st = S
        for _i in range(6):
            st = apply(st, rng.choice(['U', "U'", C._TWIST_PAIR]))
        st, counts = orient_yellow_corners(apply(st, 'z2'))
        all_counts |= set(counts)
        solved += any(C.is_solved(apply(st, d)) for d in ['', 'D', "D'", 'D2'])
    ex.check(solved == samples and all_counts <= {2, 4}, 'orient_random', n=samples)

    # ------------------------------------------------------------- impossible cubes (troubleshooting page)
    flips = set()
    for _ in range(samples // 3):
        st = C.flip_edge(C.random_last_layer(rng), (0, 1, 1))
        for _i in range(12):
            flips.add(len(C.oriented_edges(st)))
            st = apply(st, rng.choice([YELLOW_CROSS, 'U']))
    ex.check(flips <= {1, 3}, 'imp_flip')
    flip_example = C.flip_edge(cross, (1, 1, 0))
    ex.check(len(C.oriented_edges(flip_example)) == 3, 'imp_flip_example')
    ex.states['imp_flip'] = flip_example
    # two swapped corners (the cube was reassembled wrongly): step 6 shows exactly two placed corners
    swapped = C.swap_pieces(S, (1, 1, 1), (-1, 1, 1))
    ex.check(C.placed_corners(swapped) == {'back-left', 'back-right'}, 'imp_swap_example')
    ex.states['imp_swap'] = swapped
    two = 0
    swapped_edges = C.swap_pieces(S, (0, 1, 1), (-1, 1, 0))
    for i in range(samples // 3):
        st = swapped if i % 2 else swapped_edges      # two corners or two edges swapped
        for _i in range(10):
            st = apply(st, rng.choice(['U', "U'", YELLOW_EDGES, YELLOW_CORNERS, YELLOW_CROSS]))
        st = solve_yellow_edges(solve_yellow_cross(st, rng))
        counts = {len(C.placed_corners(st))}
        for _i in range(8):                       # the algorithm, from any side, never gives 1 or 4
            st = apply(st, rng.choice(Y_TURNS) + ' ' + YELLOW_CORNERS)
            counts.add(len(C.placed_corners(st)))
        two += counts <= {0, 2}
    ex.check(two == samples // 3, 'imp_swap', n=samples // 3)
    # twisted corner: step 7 ends with yellow down but upper layers scrambled
    tw = C.twist_corner(S, (1, 1, 1))
    end, _ = orient_yellow_corners(apply(tw, 'z2'))
    ex.check(all(C.sticker(end, p, (0, -1, 0)) == 'U' for p in [(1, -1, 1), (-1, -1, 1), (1, -1, -1), (-1, -1, -1)])
             and not any(C.is_solved(apply(end, d)) for d in ['', 'D', "D'", 'D2']), 'imp_twist')
    ex.states['imp_twist'] = end
    return ex
