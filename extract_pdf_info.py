from pypdf import PdfReader
import os

pdf_files = [
    "TPE INF 325 - GROUPE 1 - Pascal - Rendu 2.pdf",
    "TPE INF 325 - GROUPE 1 - Pascal - Cahier de charges.pdf",
    "TPE INF 325 - GROUPE 1 - Pascal - Rendu 1.pdf"
]

for pdf_file in pdf_files:
    if os.path.exists(pdf_file):
        print(f"\n\n================ READING {pdf_file} ================\n")
        try:
            reader = PdfReader(pdf_file)
            for i, page in enumerate(reader.pages):
                print(f"--- Page {i+1} ---")
                print(page.extract_text())
        except Exception as e:
            print(f"Error reading {pdf_file}: {e}")
    else:
        print(f"{pdf_file} not found.")
