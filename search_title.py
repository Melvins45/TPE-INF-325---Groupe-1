from docx import Document

filename = "TPE INF 325 - GROUPE 1 - Pascal - Rapport Final.docx"
doc = Document(filename)

print("Searching for 'Cahier de charges'...")
found = False
for i, p in enumerate(doc.paragraphs):
    if "Cahier de charges" in p.text or "Cahier De Charges" in p.text:
        print(f"Found at {i}: {p.text}")
        found = True

if not found:
    print("Not found in paragraphs. Checking tables...")
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                if "Cahier de charges" in cell.text:
                   print(f"Found in table: {cell.text}")
