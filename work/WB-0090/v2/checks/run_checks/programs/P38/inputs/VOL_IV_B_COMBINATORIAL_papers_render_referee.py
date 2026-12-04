#!/usr/bin/env python3
"""Render the delivered convolution PDF and record deterministic page hashes.

Usage: python VOL_IV_B_COMBINATORIAL_papers_render_referee.py paper.pdf output_dir
Requires PyMuPDF. This is rendering evidence; human/model visual inspection is
recorded separately and is not inferred from geometric measurements.
"""
import hashlib
import json
import pathlib
import sys

import fitz


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    pdf, output = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    output.mkdir(parents=True, exist_ok=True)
    pages = []
    document = fitz.open(pdf)
    for index, page in enumerate(document, start=1):
        pixmap = page.get_pixmap(matrix=fitz.Matrix(1.4, 1.4), alpha=False)
        filename = f"VOL_IV_B_COMBINATORIAL_papers_referee_page_{index:02}.png"
        data = pixmap.tobytes("png")
        (output / filename).write_bytes(data)
        words = page.get_text("words")
        bounds = [min(w[0] for w in words), min(w[1] for w in words),
                  max(w[2] for w in words), max(w[3] for w in words)] if words else None
        pages.append({"page": index, "image": filename,
                      "image_sha256": sha256(data), "words": len(words),
                      "page_box": list(page.rect), "text_bounds": bounds})
    result = {"pdf": pdf.name, "pdf_sha256": sha256(pdf.read_bytes()),
              "pages": len(document), "renderer": fitz.VersionBind,
              "render_scale": 1.4, "page_records": pages}
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    (output / "VOL_IV_B_COMBINATORIAL_papers_render_manifest.json").write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
