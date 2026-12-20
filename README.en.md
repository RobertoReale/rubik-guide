# Rubik's Cube: a verified guide to the layer by layer method

*[Versione italiana](README.md)*

A beginner's guide to the 3×3 Rubik's Cube (layer by layer method) in **Italian** and **English**. The drawings are not made by hand: they are computed by a cube simulator written in Python, and every sentence of the guide that states a fact ("white on the right: 1 Sexy Move", "the algorithm keeps the front-left corner in place"…) is an automated check.

📄 **Ready-made PDFs:** see the [`output/`](output/) folder.

![Preview](docs/img/preview-en.png)

## Why

Some time ago I wrote my own handwritten notes on the layer by layer method ([`docs/appunti-originali.pdf`](docs/appunti-originali.pdf), in Italian). Reading them again I found mistakes that would block anyone following them:

| Page | Mistake | Fix |
|---|---|---|
| 2 | Sexy Move written as `R U R' U` | `R U R' U'` |
| 8 | The "correct" corner is drawn **back** left | `R U' L' U R' U' L U` keeps the **front** left corner in place |
| 8 | The result looks like a swap of two corners | The other **three** corners cycle |
| 7, 9 | "Put them back and right" / "front left" | You turn **the whole cube**, not the U layer |

Text and drawings were both hand-made, so nothing checked them. I rebuilt the guide as a small software project:

1. a **cube model** that executes moves;
2. every **drawing generated** from the model's state;
3. every **claim** of the guide turned into a check run on hundreds of random cubes;
4. an **independent verification** with an external library.

## How it works

1. **Cube model** (`cube.py`): the cube is 54 stickers, each identified by its cubie position `p ∈ {-1,0,1}³` and its outward normal `n`. A move rotates the stickers of one layer by 90° (`p' = M·p`, `n' = M·n`); whole-cube rotations rotate all stickers. Each move is precomputed once as a permutation of 54 indices.
2. **Arrows from the model**: the arrow of each move box is computed by applying the move to a numbered cube, so an arrow cannot point the wrong way.
3. **Procedures as code** (`examples.py`): each step of the guide is written in Python following the text literally, and run on random cubes with the first two layers solved. 35 checks; if one fails the PDF is not generated. This also caught an ambiguity in the daisy step ("turn U until *the petal in front* matches", not "take the front petal and turn U", which moves it away).
4. **Example states**: built backwards (solved cube + inverse of the algorithm), or found with a breadth-first search when a specific property is needed (the "opposite edges" case).
5. **SVG drawings** (`svg.py`): orthographic projection from any direction (including from below for the last step), a top view with side strips, grey for pieces that do not matter. Every drawing has a `data-fig` id.
6. **Layout and PDF**: A4 HTML/CSS pages, texts in `i18n/it.py` and `i18n/en.py`, PDF printed by headless Chrome; browser metadata (dates, producer) replaced by title and author only.
7. **Independent tests** (`tests/`): the model agrees with [pycuber](https://github.com/adrianliaw/PyCuber) sticker by sticker on 500 random sequences; every drawing is decoded from the generated HTML and compared with pycuber's state, applying the moves written on each arrow; a test makes sure no drawing escapes verification. Changing one single sticker or arrow makes the tests fail.
8. **Impossible cubes**: with legal moves the number of flipped edges is even, the corner twists sum to a multiple of 3 and the permutation is even. I created impossible states by editing stickers and ran the guide on them to document where it gets stuck (1 or 3 yellow edges in step 4; 0 or 2 placed corners in step 6; scrambled top at the end of step 7).

## Usage

Python 3.10+ and, for the PDF, Google Chrome or Chromium.

```bash
pip install -r requirements-dev.txt
PYTHONPATH=src python -m rubikguide                  # both guides into output/
PYTHONPATH=src python -m rubikguide --lang en --author "Jane Doe" --date "2026"
python -m pytest -q
```

## License

MIT (see [`LICENSE`](LICENSE)). Rubik's Cube® is a registered trademark of Spin Master Toys UK Limited; this project is not affiliated with it.
