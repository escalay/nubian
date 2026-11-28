#!/usr/bin/env python3
"""Cut Armbruster lexicon pages into the three column images that the OCR and LLM steps read.

Each page is rendered at 4x (2381 x 3366 px) and cropped with the x-ranges in
armbruster_column_boxes.json. Columns overlap by a few pixels at each gutter so no text is clipped.
The boxes were recovered from the original 615 column images, which were cut by an untracked
gutter-detection script, so this reproduces them exactly.

Usage (from inside pipeline-api/):
    python armbruster_split_columns.py --check                # compare with output/armbruster/columns/, write nothing
    python armbruster_split_columns.py --page-range 18-22     # (re)write those pages' column images
"""

import argparse
import json
import sys
from pathlib import Path

import pypdfium2 as pdfium
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
PDF_PATH = ROOT / "books" / "Dongolese Nubian_ A Lexicon - Charles Hubert Armbruster (1).pdf"
BOXES_PATH = Path(__file__).resolve().parent / "armbruster_column_boxes.json"
COLUMNS_DIR = ROOT / "output" / "armbruster" / "columns"
SCALE = 4


def column_images(pdf, page_number, boxes):
    """Render one page and return its column crops in reading order."""
    page = pdf[page_number - 1].render(scale=SCALE).to_pil().convert("L")
    return [page.crop((left, 0, right, page.height)) for left, right in boxes]


def column_path(page_number, column):
    return COLUMNS_DIR / f"page_{page_number:04d}_col{column}.png"


def matches_saved(image, path):
    if not path.exists():
        return False
    saved = Image.open(path).convert("L")
    return saved.size == image.size and ImageChops.difference(saved, image).getbbox() is None


def parse_range(value, available):
    if not value:
        return sorted(available)
    start, _, end = value.partition("-")
    wanted = range(int(start), int(end or start) + 1)
    return [page for page in wanted if page in available]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--page-range", help="e.g. 18-222 (default: every page with boxes)")
    parser.add_argument("--check", action="store_true", help="compare with saved images, write nothing")
    args = parser.parse_args()

    boxes = {int(page): page_boxes for page, page_boxes in json.loads(BOXES_PATH.read_text()).items()}
    pages = parse_range(args.page_range, boxes)
    pdf = pdfium.PdfDocument(str(PDF_PATH))
    COLUMNS_DIR.mkdir(parents=True, exist_ok=True)

    mismatches = []
    for page_number in pages:
        for column, image in enumerate(column_images(pdf, page_number, boxes[page_number]), start=1):
            path = column_path(page_number, column)
            if args.check:
                if not matches_saved(image, path):
                    mismatches.append(path.name)
            else:
                image.save(path)

    total = len(pages) * 3
    if args.check:
        print(f"{total - len(mismatches)}/{total} column images match")
        for name in mismatches[:20]:
            print(f"  differs or missing: {name}")
        sys.exit(1 if mismatches else 0)
    print(f"wrote {total} column images to {COLUMNS_DIR.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
