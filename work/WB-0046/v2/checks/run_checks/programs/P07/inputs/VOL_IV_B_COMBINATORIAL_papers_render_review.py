#!/usr/bin/env python3
"""Render a delivered PDF and record page/text hashes for visual review.

Usage: python VOL_IV_B_COMBINATORIAL_papers_render_review.py PAPER.pdf OUTDIR
Dependencies: PyMuPDF and Pillow. No network or attachment access.
The generated manifest records rendering, not a claim that a person or model
has visually inspected the pages. Such an inspection is recorded separately.
"""
import hashlib
import json
from pathlib import Path
import sys
import fitz
from PIL import Image, ImageDraw

prefix = 'VOL_IV_B_COMBINATORIAL_papers_'
pdf, dest = Path(sys.argv[1]), Path(sys.argv[2])
dest.mkdir(parents=True, exist_ok=True)
doc = fitz.open(pdf)
rows = []
thumbs = []
for i, page in enumerate(doc):
    pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
    path = dest / f'{prefix}page_{i+1:03}.png'
    pix.save(path)
    content = page.get_text()
    rows.append({'page': i+1, 'image': path.name,
        'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
        'text_sha256': hashlib.sha256(content.encode()).hexdigest(),
        'words': len(content.split()),
        'width': pix.width, 'height': pix.height})
    im = Image.open(path).convert('RGB')
    im.thumbnail((730, 1040))
    thumbs.append(im)
for start in range(0, len(thumbs), 4):
    sheet = Image.new('RGB', (1480, 2140), '#d8d8d8')
    draw = ImageDraw.Draw(sheet)
    for k, im in enumerate(thumbs[start:start+4]):
        x, y = 10+(k%2)*740, 30+(k//2)*1070
        sheet.paste(im, (x, y))
        draw.text((x+5, y-20), f'Page {start+k+1}', fill='black')
    sheet.save(dest / f'{prefix}contact_{start//4+1:02}.png')
(dest/(prefix+'render_manifest.json')).write_text(json.dumps({
    'pdf': pdf.name, 'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
    'pages': len(doc), 'render_scale': 1.5, 'items': rows}, indent=2)+'\n')
(dest/(prefix+'rendered_text.txt')).write_text('\n\f\n'.join(p.get_text() for p in doc))
print(json.dumps({'pdf': pdf.name, 'pages': len(doc),
    'words': sum(r['words'] for r in rows),
    'contact_sheets': (len(doc)+3)//4}, sort_keys=True))
