import asyncio
import os
import sys
import time
from kreuzberg import extract_file  # async helper

OUTPUT_DIR  = "/Users/mohd.sahil2/Downloads/Hitachi/Root_interperter/123test/output"
# -------------------------

async def run(pdf_path: str) -> None:
    start = time.perf_counter()

    result = await extract_file(pdf_path)
    elapsed = time.perf_counter() - start

    base_name = os.path.splitext(os.path.basename(pdf_path))[0]
    out_path  = os.path.join(OUTPUT_DIR, f"{base_name}.txt")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(result.content)

    print(f"✅  Saved text to: {out_path}")
    print(f"⏱️  Time taken: {elapsed:.2f} seconds")

def main() -> None:
    pdf_path = "/Users/mohd.sahil2/Downloads/Input_data/Pdfs/H03L0610_en.pdf"
    asyncio.run(run(pdf_path))

if __name__ == "__main__":
    main()
