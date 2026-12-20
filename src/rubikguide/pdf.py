"""HTML -> PDF with a headless Chromium-based browser (Chrome, Chromium or Edge)."""
from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

CANDIDATES = ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge',
              '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
              r'C:\Program Files\Google\Chrome\Application\chrome.exe']


def find_browser() -> str:
    env = os.environ.get('CHROME')
    if env:
        return env
    for c in CANDIDATES:
        path = shutil.which(c) or (c if Path(c).exists() else None)
        if path:
            return path
    raise RuntimeError('No Chrome/Chromium found: install one or set the CHROME environment variable.')


def clean_metadata(pdf_file: Path, title: str, author: str) -> None:
    """Replace the browser's metadata (creation/modification date, producer)
    with just title and author."""
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import NameObject, TextStringObject, DictionaryObject

    writer = PdfWriter(clone_from=PdfReader(pdf_file))
    info = DictionaryObject({NameObject('/Title'): TextStringObject(title),
                             NameObject('/Author'): TextStringObject(author)})
    writer._info = writer._add_object(info)
    if '/Metadata' in writer._root_object:
        del writer._root_object['/Metadata']
    with open(pdf_file, 'wb') as f:
        writer.write(f)


def html_to_pdf(html_file: Path, pdf_file: Path) -> None:
    browser = find_browser()
    cmd = [browser, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
           f'--print-to-pdf={pdf_file.resolve()}', html_file.resolve().as_uri()]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not pdf_file.exists():
        raise RuntimeError('the browser did not produce the PDF')
