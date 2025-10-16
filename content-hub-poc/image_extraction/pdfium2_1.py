#!/usr/bin/env python3
"""
Image extractor that **only uses pypdfium2**.

• walks every page, finds every FPDF_PAGEOBJ_IMAGE object
• if the image is natively stored as JPEG/PNG → dumps the raw bytes unchanged
• everything else (JBIG2, JPX, etc.) is rendered to a bitmap and re-encoded
  to JPEG so you always get viewable files

Dependencies
------------
    pip install pypdfium2 pillow opencv-python numpy
"""

import os
import time
from io import BytesIO

import pypdfium2 as pdfium
import pypdfium2.raw as pdfium_c          # enum constants
import numpy as np
import cv2                                # for exotic formats → JPEG
from PIL import Image

# ------------------------------------------------------------------ #
PDF_PATH   = "/Users/mohd.sahil2/Downloads/Input_data/Pdfs/BD-D100_D120GV_XGV.pdf"
OUTPUT_DIR = "/Users/mohd.sahil2/Downloads/Hitachi/Root_interperter/123test/output"
# ------------------------------------------------------------------ #


def save_image(data: bytes, ext: str, index: int) -> None:
    """Write *data* to OUTPUT_DIR/image_<index>.<ext>."""
    filename = f"image_{index:04}.{ext}"
    with open(os.path.join(OUTPUT_DIR, filename), "wb") as fh:
        fh.write(data)


def main() -> None:
    if not os.path.isfile(PDF_PATH):
        raise FileNotFoundError(PDF_PATH)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    doc       = pdfium.PdfDocument(PDF_PATH)
    img_total = 0

    start = time.perf_counter()

    for page_number, page in enumerate(doc, start=1):
        # generator over *image* page-objects only
        for image in page.get_objects(filter=(pdfium_c.FPDF_PAGEOBJ_IMAGE,)):
            try:
                img_bytes, img_ext = image.extract()    # smart, keeps original
            except Exception:
                # Some rare objects can't be extracted directly → render
                bitmap   = image.get_bitmap()
                pil_img  = bitmap.to_pil()
                buf      = BytesIO()
                pil_img.save(buf, format="PNG")
                img_bytes, img_ext = buf.getvalue(), "png"

            # Harmonise extensions
            img_ext = img_ext.lower().lstrip(".")
            if img_ext not in {"jpeg", "jpg", "png"}:
                # Re-encode exotic formats to JPEG for universal access
                arr      = np.frombuffer(img_bytes, np.uint8)
                bgr      = cv2.imdecode(arr, cv2.IMREAD_COLOR)
                rgb      = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
                pil_img  = Image.fromarray(rgb)
                buf      = BytesIO()
                pil_img.save(buf, format="JPEG")
                img_bytes, img_ext = buf.getvalue(), "jpg"

            img_total += 1
            save_image(img_bytes, img_ext, img_total)

        page.close()

    doc.close()
    elapsed = time.perf_counter() - start
    print(f"✅  Extracted {img_total} images → {OUTPUT_DIR}")
    print(f"⏱️  Time taken: {elapsed:.2f} s")


if __name__ == "__main__":
    main()
