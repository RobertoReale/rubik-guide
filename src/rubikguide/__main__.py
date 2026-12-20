"""Command line: python -m rubikguide [--lang it en] [--out output] [--author NAME]"""
from __future__ import annotations

import argparse
from pathlib import Path

from . import examples, layout, pdf
from .i18n import LANGUAGES, texts

FILENAMES = {'it': 'Cubo di Rubik - Metodo a strati - {author}', 'en': "Rubik's Cube - Layer by layer method - {author}"}


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate the verified Rubik's Cube guide (HTML + PDF).")
    ap.add_argument('--lang', nargs='+', default=list(LANGUAGES), choices=LANGUAGES)
    ap.add_argument('--out', default='output', type=Path)
    ap.add_argument('--author', default='Roberto Reale')
    ap.add_argument('--date', default='', help='optional date shown on the cover')
    ap.add_argument('--samples', default=300, type=int, help='random cases per check')
    ap.add_argument('--html-only', action='store_true', help='do not call the browser')
    args = ap.parse_args()

    ex = examples.build(samples=args.samples)          # raises if any check fails
    print(f'{len(ex.checks)} checks passed')
    args.out.mkdir(parents=True, exist_ok=True)
    for lang in args.lang:
        name = FILENAMES[lang].format(author=args.author).replace("'", '')
        html_file = args.out / f'{name}.html'
        html_file.write_text(layout.render(ex, texts(lang), args.author, args.date), encoding='utf-8')
        print('written', html_file)
        if not args.html_only:
            pdf_file = args.out / f'{name}.pdf'
            pdf.html_to_pdf(html_file, pdf_file)
            pdf.clean_metadata(pdf_file, texts(lang)['title'], args.author)
            print('written', pdf_file)


if __name__ == '__main__':
    main()
