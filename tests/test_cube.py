"""The sticker model must agree with pycuber on every sticker."""
import random

from rubikguide import cube as C
from pycuber_bridge import cube, colour

MOVES = [f + s for f in 'RLUDFBxyz' for s in ('', "'", '2')]


def test_random_sequences_match_pycuber():
    rng = random.Random(7)
    for _ in range(500):
        seq = ' '.join(rng.choice(MOVES) for _ in range(rng.randint(1, 30)))
        mine, ref = C.apply(C.SOLVED, seq), cube(seq)
        for i, (p, n) in enumerate(C.STICKERS):
            assert mine[i] == colour(ref, p, n), seq


def test_inverse_undoes():
    rng = random.Random(8)
    for _ in range(200):
        seq = ' '.join(rng.choice(MOVES) for _ in range(20))
        assert C.apply(C.apply(C.SOLVED, seq), C.inverse(seq)) == C.SOLVED


def test_arrow_directions():
    expected = {'R': 'up', "R'": 'down', 'L': 'down', "L'": 'up', 'U': 'left', "U'": 'right',
                'D': 'right', "D'": 'left', 'F': 'clockwise', "F'": 'counterclockwise'}
    assert {m: C.arrow_direction(m) for m in expected} == expected
    # cross-check with pycuber: after R the white of the bottom appears on the front right column, etc.
    assert all(colour(cube('R'), (1, y, 1), (0, 0, 1)) == 'D' for y in (-1, 0, 1))
    assert all(colour(cube('L'), (-1, y, 1), (0, 0, 1)) == 'U' for y in (-1, 0, 1))
    assert all(colour(cube('U'), (x, 1, 1), (0, 0, 1)) == 'R' for x in (-1, 0, 1))
    assert all(colour(cube('D'), (x, -1, 1), (0, 0, 1)) == 'L' for x in (-1, 0, 1))
    assert all(colour(cube('F'), (x, 1, 1), (0, 1, 0)) == 'L' for x in (-1, 0, 1))
