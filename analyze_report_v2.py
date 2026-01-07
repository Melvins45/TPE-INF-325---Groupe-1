import pypdf
import sys

print("Starting extraction...")

def extract_text_start(pdf_path, pages=2):
    try:
        reader = pypdf.PdfReader(pdf_path)
        text = ""
        for i in range(min(pages, len(reader.pages))):
            text += f"--- Page {i+1} ---\n"
            text += reader.pages[i].extract_text() + "\n"
        return text
    except Exception as e:
        return f"Error: {e}"

files = [
    "TPE INF 325 - GROUPE 1 - Pascal - Cahier de charges.pdf",
    "TPE INF 325 - GROUPE 1 - Pascal - Rendu 1.pdf",
    "TPE INF 325 - GROUPE 1 - Pascal - Rendu 2.pdf"
]

for f in files:
    print(f"=== {f} ===")
    print(extract_text_start(f, 3))
    print("\n" * 2)
