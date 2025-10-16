import os
import sys
import time
import pypdfium2 as pdfium

OUTPUT_DIR = "/Users/mohd.sahil2/Downloads/Hitachi/Root_interperter/123test/output"


def extract_text(pdf_path: str) -> str:
    """Return concatenated plain‑text from every page using PDFium."""
    doc = pdfium.PdfDocument(pdf_path)
    try:
        parts = []
        for i in range(len(doc)):
            page = doc.get_page(i)
            textpage = page.get_textpage()
            # parts.append(textpage.get_text_range(0, -1))
            parts.append(textpage.get_text_bounded())
            textpage.close()
            page.close()
        return "\n".join(parts)
    finally:
        doc.close()


def main() -> None:
    pdf_path = "/Users/mohd.sahil2/Downloads/Input_data/Pdfs/H03L0110_jp .pdf"
    # pdf_path = "/Users/mohd.sahil2/Downloads/Input_data/Pdfs/H03L0610_en.pdf"
    # pdf_path = "/Users/mohd.sahil2/Downloads/Input_data/Pdfs/BD-D100_D120GV_XGV.pdf"

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(
        OUTPUT_DIR, f"{os.path.splitext(os.path.basename(pdf_path))[0]}.txt"
    )

    start = time.perf_counter()
    content = extract_text(pdf_path)
    elapsed = time.perf_counter() - start

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"✅  Saved text to: {out_path}")
    print(f"⏱️   Time taken: {elapsed:.2f} seconds")


if __name__ == "__main__":
    main()
