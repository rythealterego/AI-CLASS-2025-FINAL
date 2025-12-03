import os
from pdf2image import convert_from_path
import pytesseract

# 1. Paths for Tesseract & Poppler (edit if yours are slightly different)
pytesseract.pytesseract.tesseract_cmd = r"D:\Tesseract-OCR\tesseract.exe"
POPLER_BIN = r"D:\poppler\poppler-25.11.0\Library\bin"

DATA_FOLDER = "data"            # same PDF folder
OUTPUT_FILE = "ocr_aiu.txt"     # new file for OCR text

all_text = []

for filename in os.listdir(DATA_FOLDER):
    if not filename.lower().endswith(".pdf"):
        continue

    pdf_path = os.path.join(DATA_FOLDER, filename)
    print(f"OCR extracting: {pdf_path}")

    try:
        # convert each page of the PDF to an image
        images = convert_from_path(pdf_path, poppler_path=POPLER_BIN)

        file_text_parts = []
        for img in images:
            txt = pytesseract.image_to_string(img)
            if txt.strip():
                file_text_parts.append(txt)

        if file_text_parts:
            all_text.append(
                f"\n\n=== FILE (OCR): {filename} ===\n\n" +
                "\n".join(file_text_parts)
            )

    except Exception as e:
        print(f"OCR Error with {filename}: {e}")

# save
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("\n".join(all_text))

print(f"✅ OCR COMPLETE! Saved OCR text to {OUTPUT_FILE}")
