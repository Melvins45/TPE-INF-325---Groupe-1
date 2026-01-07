from docx import Document

filename = "TPE INF 325 - GROUPE 1 - Pascal - Rapport Final.docx"

try:
    doc = Document(filename)
    print(f"--- Paragraphs in {filename} ---")
    for i, p in enumerate(doc.paragraphs[:20]): # Print first 20 paragraphs to check title page
        print(f"{i}: {p.text}")
    
    print("\n--- Last 5 paragraphs ---")
    for i, p in enumerate(doc.paragraphs[-5:]):
        print(f"{len(doc.paragraphs)-5+i}: {p.text}")

except Exception as e:
    print(e)
