#!/usr/bin/env python3
"""
PDF image extractor using **PyMuPDF** (`fitz`).

• Saves every bitmap embedded in the PDF.
• Keeps original JPEG/PNG bytes; re-encodes everything else to JPEG so it
  can be viewed anywhere.
• Writes files into OUTPUT_DIR as  image_0001.jpg/png …

Install the deps first:
    pip install pymupdf opencv-python pillow numpy
"""

import os
import time
from io import BytesIO

import fitz                       # PyMuPDF
import cv2
import numpy as np
from PIL import Image

# ----------------------------------------------------------------------- #
PDF_PATH   = "/Users/mohd.sahil2/Downloads/Input_data/Pdfs/BD-D100_D120GV_XGV.pdf"
OUTPUT_DIR = "/Users/mohd.sahil2/Downloads/Hitachi/Root_interperter/123test/output"
# ----------------------------------------------------------------------- #


def main() -> None:
    if not os.path.isfile(PDF_PATH):
        raise FileNotFoundError(PDF_PATH)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    doc      = fitz.open(PDF_PATH)
    seen_xref = set()
    img_idx   = 0

    start = time.perf_counter()

    for page in doc:
        for img_info in page.get_images(full=True):
            xref = img_info[0]
            if xref in seen_xref:     # skip if already dumped
                continue
            seen_xref.add(xref)

            base_img   = doc.extract_image(xref)
            img_bytes  = base_img["image"]
            img_ext    = base_img["ext"].lower()       # 'jpeg', 'png', …

            # Convert exotic formats (anything but JPEG / PNG) to JPEG
            if img_ext not in ("jpg", "jpeg", "png"):
                nparr  = np.frombuffer(img_bytes, np.uint8)
                arr    = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
                arr    = cv2.cvtColor(arr, cv2.COLOR_BGR2RGB)
                pil_im = Image.fromarray(arr)
                buf    = BytesIO()
                pil_im.save(buf, format="JPEG")
                img_bytes = buf.getvalue()
                img_ext   = "jpg"

            img_idx += 1
            out_path = os.path.join(
                OUTPUT_DIR, f"image_{img_idx:04}.{img_ext}"
            )
            with open(out_path, "wb") as fh:
                fh.write(img_bytes)

    doc.close()
    elapsed = time.perf_counter() - start
    print(f"✅  Extracted {img_idx} images → {OUTPUT_DIR}")
    print(f"⏱️  Time taken: {elapsed:.2f} seconds")


if __name__ == "__main__":
    main()
