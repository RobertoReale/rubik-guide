# Rubik's Cube: a verified guide to the layer by layer method

*[Versione italiana](README.it.md)*

A beginner's guide to the 3×3 Rubik's Cube (layer by layer method) in **English** and **Italian**. The drawings are not made by hand: they are computed by a cube simulator written in Python, and every sentence of the guide that states a fact ("white on the right: 1 Sexy Move", "the algorithm keeps the front-left corner in place"…) is an automated check.

📄 **Ready-made PDFs:** [`output/Rubiks Cube - Layer by layer method - Roberto Reale.pdf`](output/) · [`output/Cubo di Rubik - Metodo a strati - Roberto Reale.pdf`](output/)

![Preview of the guide](docs/img/preview-en.png)

---

## Where it comes from

Some time ago I wrote my own handwritten notes on the layer by layer method ([`docs/appunti-originali.pdf`](docs/appunti-originali.pdf), in Italian). With text and drawings made by hand, though, nothing guarantees that they agree with each other: an arrow pointing the wrong way or a piece drawn in the wrong place is easy to miss, and it blocks whoever follows the guide. So I decided to rebuild the guide as a small software project:

1. a **cube model** that executes moves;
2. every **drawing generated** from the model's state;
3. every **claim** of the guide turned into a check run on hundreds of random cubes;
4. an **independent verification** with an external library, so that the code is not only checking itself.

---

## How it works, step by step

### 1. The cube model (`src/rubikguide/cube.py`)

I chose to model the **54 stickers** rather than the 26 cubies. Each sticker is identified by:

- the position of its cubie, `p = (x, y, z)` with coordinates in `{-1, 0, 1}` (x to the right, y up, z towards the viewer);
- the normal of the face it lies on, `n`, for example `(0, 0, 1)` for the front face.

The state of the cube is a tuple of 54 letters (`U`, `D`, `F`, `B`, `R`, `L`): the colour of each sticker, named after the face it belongs to on the solved cube.

A move is a **90° rotation** of the stickers of one layer. For `R` I take the stickers with `x = 1` and apply the rotation matrix around the x axis to both position and normal:

```
p' = M·p      n' = M·n
```

"Clockwise looking at the face" means a negative rotation around the outward normal: `R` is −90° around +x, `L` is −90° around −x (i.e. +90° around +x), and so on. Whole-cube rotations (`x`, `y`, `z`) are the same thing applied to every sticker.

To avoid recomputing matrices, each move is converted once, at start-up, into a **permutation** of 54 indices: applying a move becomes `new[i] = old[perm[i]]`. `R'` is `R` three times, `R2` twice.

### 2. Arrows come from the model

The arrows in the move boxes (R up, L down, U left…) are not written by hand: `arrow_direction()` applies the move to a cube with numbered stickers and looks at where a sticker of the front face ends up. An arrow simply cannot point the wrong way, which is exactly one of the risks of hand-made drawings.

### 3. The guide's procedures become code (`src/rubikguide/examples.py`)

Each step of the guide is written twice: once in plain language for the reader and once in Python, **following the text literally**. For example, step 5 in code does exactly what the guide says: turn U until two neighbouring edges are aligned, turn the whole cube until they are back and right, then run the algorithm.

For the checks I generate random cubes with the first two layers solved (random combinations of algorithms that only touch the last layer) and verify that the procedure always gets to the end. There are 35 checks, for example:

- with white on the right / on top / in front, exactly 1 / 3 / 5 Sexy Moves are needed;
- yellow cross: dot → L front-right; L back-left → horizontal line; horizontal line → cross; vertical line → back to the dot;
- `R U R' U R U2 R' U` keeps the back and right edges and swaps front and left;
- with the edges in place, the corners in their place are always 0, 1 or 4 (never 2);
- in the last step every corner takes 2 or 4 Sexy Moves.

If a check fails, `build()` raises an exception and the PDF is **not generated**.

The code also caught an ambiguity that I had not noticed when re-reading: in the "daisy" I had written "take the front petal and turn U until it matches", but turning U moves that petal away. The correct, verified sentence is "turn U until **the petal that is in front** matches the centre".

### 4. Example states

Every "before → algorithm → after" drawing starts from a real state. The simplest way to build one is to **go backwards**: start from the solved cube and apply the **inverse** of the algorithm. This guarantees that the algorithm leads to the drawn result.

For the "opposite edges" case I needed a state with a precise property (only front and back aligned, and no U turn giving two neighbouring edges): I find it with a **breadth-first search (BFS)** over the states reachable with `U`, `U'` and the edge algorithm.

### 5. SVG drawings (`src/rubikguide/svg.py`)

- **3D view:** orthographic projection. From the viewing direction `v` I compute two screen vectors (`right = y_axis × v`, `up = v × right`) and project the centre and corners of each visible sticker (those with `n·v > 0`). The same code draws the cube seen from top-right, top-left or **from below** (for the last step, when yellow is at the bottom).
- **Top view:** the yellow face with strips showing the side colours. Fixed convention: the bottom edge of the drawing is always the FRONT.
- Pieces that do not matter in a step are drawn in grey; the piece being discussed has a purple outline.

Every drawing has a `data-fig` attribute with a name, so the tests can find it in the final document.

### 6. Layout and PDF (`layout.py`, `i18n/`, `pdf.py`)

The pages are HTML with print CSS for A4 (`@page`, one page per step). All texts live in `i18n/en.py` and `i18n/it.py`: both versions have exactly the same drawings, only the text changes. The PDF is printed by headless Chrome/Chromium; then `pypdf` replaces the browser's metadata (dates, producer) with title and author only.

### 7. Independent verification (`tests/`)

A model that only checks itself could carry a convention error everywhere without anyone noticing. That is why the tests use **[pycuber](https://github.com/adrianliaw/PyCuber)**, an external library:

- `test_cube.py`: 500 random move sequences (including x, y, z rotations) give the same cube, sticker by sticker, in my model and in pycuber;
- `test_drawings.py`: generates the guide, **reads every drawing back from the HTML** (the colour of every sticker, recovered from the polygon coordinates) and compares it with the state computed by pycuber. For every "before → moves → after" sequence it applies with pycuber the moves written on the arrow and checks that the next drawing matches. It also checks the move-box arrows and the arrows of the corner cycle, and makes sure that no drawing escapes verification;
- `test_guide_claims.py`: runs all 35 checks and verifies that each one has its text in both languages.

I also made sure the tests do not pass "by accident": changing the colour of **one single** sticker in a drawing, or the direction of one arrow, makes them fail.

### 8. Impossible cubes (the "If the cube cannot be solved" page)

Comparing my guide with other guides online, one thing was missing: what to do when the cube was taken apart and reassembled wrongly. This is where a bit of group theory comes in. With legal moves only:

- the number of flipped edges is always **even**;
- the sum of the corner twists is a multiple of **3**;
- the permutation of the pieces is always **even** (you cannot swap just two pieces).

I created these impossible states by editing stickers directly (`flip_edge`, `twist_corner`, `swap_pieces`) and let the simulator run the guide on them, to see **where** it gets stuck. That way the page can tell the reader what they will see:

| Problem | Symptom |
|---|---|
| one flipped edge | in step 4 there are 1 or 3 yellow edges on top, the cross never comes |
| two swapped pieces | in step 6 the corners in place are always 0 or 2, never 1 |
| one twisted corner | in step 7 all yellow is down, but the upper layers stay scrambled |

---

## Usage

Python 3.10+ and, for the PDF, Google Chrome or Chromium.

```bash
pip install -r requirements-dev.txt

# both guides (HTML + PDF) into output/
PYTHONPATH=src python -m rubikguide

# one language only, another name (and an optional date) on the cover
PYTHONPATH=src python -m rubikguide --lang en --author "Jane Doe" --date "2026"

# tests
python -m pytest -q
```

With `make`: `make install`, `make pdf`, `make test`. If Chrome is not found, set its path in the `CHROME` environment variable.

## Structure

```
src/rubikguide/
  cube.py        54-sticker model, moves, rotations, state queries
  examples.py    the guide's procedures as code, example states, 35 checks
  svg.py         drawings: 3D view, top view, move boxes
  layout.py      A4 HTML pages
  i18n/en.py     English texts
  i18n/it.py     Italian texts
  pdf.py         HTML -> PDF with headless Chrome
  __main__.py    command line
tests/           independent verification with pycuber
docs/            original notes and images
output/          generated PDFs
```

## Numbers

- 11 pages per language, ~100 generated drawings
- 35 internal checks, each on hundreds of random cubes
- 24 tests with pycuber (the drawing tests run on both languages); one test ensures no drawing is left unchecked
- Full generation: a few seconds

## Ideas for the future

- an interactive version in the browser (the same SVGs, animated move by move);
- a second method (4-look last layer of CFOP) on the same engine;
- custom colour schemes.

## License

Code and guide are released under the MIT license (see [`LICENSE`](LICENSE)).
Rubik's Cube® is a registered trademark of Spin Master Toys UK Limited; this project is not affiliated with it.
