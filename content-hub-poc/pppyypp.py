import asyncio
from kreuzberg import extract_file

async def main():
    # Extract text from a PDF
    result = await extract_file("/Users/mohd.sahil2/Downloads/Input_data/Pdfs/H03L0110_jp .pdf")
    print(result.content)

    # # Extract text from an image
    # result = await extract_file("scan.jpg")
    # print(result.content)
    #
    # # Extract text from a Word document
    # result = await extract_file("report.docx")
    # print(result.content)

asyncio.run(main())