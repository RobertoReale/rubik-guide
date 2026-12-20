"""Bridge between the 3D sticker model and the pycuber library (an independent
implementation of the cube, used only by the tests)."""
import pycuber as pc

NAME = {'yellow': 'U', 'white': 'D', 'green': 'F', 'blue': 'B', 'orange': 'R', 'red': 'L'}
FACES = {(0, 1, 0): 'U', (0, -1, 0): 'D', (0, 0, 1): 'F', (0, 0, -1): 'B', (1, 0, 0): 'R', (-1, 0, 0): 'L'}


def net_position(p, n):
    """Where the 3D sticker (p, n) is on pycuber's flat net: (face, row, column)."""
    x, y, z = p
    f = FACES[n]
    return {'U': (f, z + 1, x + 1), 'D': (f, 1 - z, x + 1), 'F': (f, 1 - y, x + 1),
            'B': (f, 1 - y, 1 - x), 'R': (f, 1 - y, 1 - z), 'L': (f, 1 - y, z + 1)}[f]


def cube(moves=''):
    c = pc.Cube()
    if moves.strip():
        c(pc.Formula(moves.replace('′', "'")))
    return c


def colour(c, p, n):
    f, r, k = net_position(p, n)
    return NAME[c.get_face(f)[r][k].colour]


def is_solved(c):
    return all(c.get_face(f)[r][k].colour == c.get_face(f)[1][1].colour for f in 'UDFBLR' for r in range(3) for k in range(3))
