#!/usr/bin/env python3
"""
Extracts every raster image asset from a PDF with Kreuzberg and
saves PNGs into OUTPUT_DIR.  Uses async API.
"""

import asyncio, os, sys, time
from kreuzberg import extract_images   # async helper (>=3.1)

PDF_DEFAULT = "/Users/mohd.sahil2/Downloads/Input_data/Sample_sintence_in_english.pdf"
OUTPUT_DIR  = "/Users/mohd.sahil2/Downloads/Hitachi/Root_interperter/123test/output"

async def run(pdf_path: str) -> None:
    start = time.perf_counter()

    images = await extract_images(pdf_path)   # ↪ list[ImageBytes]
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    base = os.path.splitext(os.path.basename(pdf_path))[0]
    for idx, img_bytes in enumerate(images, 1):
        out_path = os.path.join(OUTPUT_DIR, f"{base}_img-{idx:03}.png")
        with open(out_path, "wb") as f:
            f.write(img_bytes)

    elapsed = time.perf_counter() - start
    print(f"✅  Extracted {len(images)} images → {OUTPUT_DIR}")
    print(f"⏱️  Kreuzberg time: {elapsed:.2f} s")

def main() -> None:
    pdf = sys.argv[1] if len(sys.argv) > 1 else PDF_DEFAULT
    if not os.path.isfile(pdf):
        sys.exit(f"File not found: {pdf}")
    asyncio.run(run(pdf))

if __name__ == "__main__":
    main()
