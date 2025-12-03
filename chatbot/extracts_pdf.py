import os
from pypdf import PdfReader

DATA_FOLDER = "data"          # folder with your PDFs
OUTPUT_FILE = "text_only_aiu.txt"   # new file for normal text

all_text = []

for filename in os.listdir(DATA_FOLDER):
    if not filename.lower().endswith(".pdf"):
        continue

    pdf_path = os.path.join(DATA_FOLDER, filename)
    print(f"PyPDF extracting: {pdf_path}")

    try:
        reader = PdfReader(pdf_path)
        file_text_parts = []

        for page in reader.pages:
            txt = page.extract_text() or ""
            if txt.strip():
                file_text_parts.append(txt)

        if file_text_parts:
            all_text.append(
                f"\n\n=== FILE (PyPDF): {filename} ===\n\n" +
                "\n".join(file_text_parts)
            )

    except Exception as e:
        print(f"Error reading {filename}: {e}")

# save
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("\n".join(all_text))

print(f"✅ Done! Saved normal text to {OUTPUT_FILE}")
