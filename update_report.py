from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

filename = "TPE INF 325 - GROUPE 1 - Pascal - Rapport Final.docx"
files_to_read = [
    "analyseLexicalePLY.py",
    "analyseSyntaxiquePLY.py",
    "interfaceMiniPascal.py"
]

def read_file_content(fname):
    with open(fname, 'r', encoding='utf-8') as f:
        return f.read()

def set_style(run, font_name='Times New Roman', font_size=12, bold=False, color=None):
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.bold = bold
    if color:
        run.font.color.rgb = color

def update_report():
    print(f"Opening {filename}...")
    doc = Document(filename)
    
    # 1. Update Title Page
    replaced = False
    for p in doc.paragraphs:
        if "Cahier de charges" in p.text:
            print(f"Replacing title in paragraph: '{p.text}'")
            # Replace text while keeping run formatting if possible, 
            # but simpler to just replace text property for the whole paragraph or run
            # because "Cahier de charges" might be split across runs.
            # Simple text replacment:
            p.text = p.text.replace("Cahier de charges", "Rapport Final")
            replaced = True
    
    if not replaced:
        print("Warning: Could not find 'Cahier de charges' to replace.")

    # 2. Go to end and append new content
    # Add a page break to separate the old "Cahier de charges" content from the "Rapport Final" technical additions
    doc.add_page_break()
    
    # --- Chapitre 4: Implémentation & Code Source ---
    h1 = doc.add_heading('Chapitre 4 : Implémentation logicielle', level=1)
    doc.add_paragraph("Le projet est implémenté en Python 3 avec les modules PLY (lex/yacc) pour la compilation et Tkinter pour l'interface graphique.")

    # --- Code Lexer ---
    doc.add_heading('4.1. Code Source : Analyseur Lexical (analyseLexicalePLY.py)', level=2)
    lexer_code = read_file_content("analyseLexicalePLY.py")
    p = doc.add_paragraph(lexer_code)
    p.style = 'No Spacing'
    p.runs[0].font.name = 'Courier New'
    p.runs[0].font.size = Pt(8)
    p.runs[0].font.color.rgb = RGBColor(0, 0, 100)

    # --- Code Parser ---
    doc.add_heading('4.2. Code Source : Analyseur Syntaxique (analyseSyntaxiquePLY.py)', level=2)
    parser_code = read_file_content("analyseSyntaxiquePLY.py")
    p = doc.add_paragraph(parser_code)
    p.style = 'No Spacing'
    p.runs[0].font.name = 'Courier New'
    p.runs[0].font.size = Pt(8)
    p.runs[0].font.color.rgb = RGBColor(0, 0, 100)

    # --- Code Interface ---
    doc.add_heading('4.3. Code Source : Interface Graphique (interfaceMiniPascal.py)', level=2)
    interface_code = read_file_content("interfaceMiniPascal.py")
    p = doc.add_paragraph(interface_code)
    p.style = 'No Spacing'
    p.runs[0].font.name = 'Courier New'
    p.runs[0].font.size = Pt(8)
    p.runs[0].font.color.rgb = RGBColor(0, 0, 100)

    # --- Section Tests ---
    doc.add_page_break()
    doc.add_heading('Chapitre 5 : Tests et Résultats', level=1)
    doc.add_paragraph("Cette section présente les preuves de fonctionnement de l'application via des captures d'écran.")

    # Test Lexical
    doc.add_heading('5.1. Test de l\'Analyse Lexicale', level=2)
    doc.add_paragraph("Scénario : L'utilisateur charge un fichier Pascal valide et clique sur 'Analyse Lexicale'.")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("\n\n[INSERER CAPTURE D'ECRAN DU RESULTAT LEXICAL ICI]\n\n")
    set_style(run, bold=True, color=RGBColor(255, 0, 0))
    # Espace pour l'image
    doc.add_paragraph("\n" * 6)

    # Test Syntaxique
    doc.add_heading('5.2. Test de l\'Analyse Syntaxique', level=2)
    doc.add_paragraph("Scénario : L'utilisateur lance l'analyse syntaxique. L'arbre syntaxique (AST) est généré.")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("\n\n[INSERER CAPTURE D'ECRAN DU RESULTAT AST ICI]\n\n")
    set_style(run, bold=True, color=RGBColor(255, 0, 0))
    # Espace pour l'image
    doc.add_paragraph("\n" * 6)
    
    # Test Erreur
    doc.add_heading('5.3. Test de Gestion d\'Erreur', level=2)
    doc.add_paragraph("Scénario : Le code contient une erreur (ex: point-virgule manquant). L'application signale l'erreur à la ligne spécifique.")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("\n\n[INSERER CAPTURE D'ECRAN ERREUR ICI]\n\n")
    set_style(run, bold=True, color=RGBColor(255, 0, 0))
    # Espace pour l'image
    doc.add_paragraph("\n" * 6)

    doc.add_heading('Conclusion Générale', level=1)
    doc.add_paragraph("Ce projet a permis de mettre en pratique les concepts théoriques de la compilation. Le compilateur réalisé couvre l'ensemble des fonctionnalités du Mini-Pascal définies dans le cahier des charges et offre une base solide pour des extensions futures.")

    output_filename = filename.replace(".docx", "_FINAL.docx")
    try:
        doc.save(output_filename)
        print(f"Successfully created {output_filename}")
    except PermissionError:
        print(f"Error: Could not save to {output_filename}. Please check permissions.")

if __name__ == "__main__":
    update_report()
