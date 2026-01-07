from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

# Source file (User's original doc)
input_filename = "TPE INF 325 - GROUPE 1 - Pascal - Rapport Final.docx"
output_filename = "TPE INF 325 - GROUPE 1 - Rapport Final_COMPLET.docx"

# Helper functions for the report content
def add_toc(doc):
    paragraph = doc.add_paragraph()
    run = paragraph.add_run()
    fldChar = OxmlElement('w:fldChar')
    fldChar.set(qn('w:fldCharType'), 'begin')
    run._r.append(fldChar)
    
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = 'TOC \\o "1-3" \\h \\z \\u'
    run._r.append(instrText)
    
    fldChar = OxmlElement('w:fldChar')
    fldChar.set(qn('w:fldCharType'), 'separate')
    run._r.append(fldChar)
    
    fldChar = OxmlElement('w:fldChar')
    fldChar.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar)

def set_style(run, font_name='Times New Roman', font_size=12, bold=False, italic=False, color=None):
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = color

def read_file_content(fname):
    try:
        with open(fname, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Erreur lecture {fname}: {e}"

def truncate_document_after_cover(doc):
    """
    Removes all content after the cover page.
    Identifies the end of cover page by 'Kevin FONKOUA' or 'Examinateur'.
    """
    body = doc.element.body
    cut_index = -1
    
    # Strategy: Find the last occurrence of the cover page info
    for i, child in enumerate(body):
        text = ""
        if child.tag.endswith('p'):
            from docx.text.paragraph import Paragraph
            p = Paragraph(child, None)
            text = p.text if p.text else ""
        elif hasattr(child, 'text') and child.text:
             text = child.text
        
        if text:
            if "Kevin FONKOUA" in text:
                cut_index = i + 1
            elif "Examinateur" in text and cut_index == -1:
                cut_index = i + 2 # Give some buffer
    
    # If we couldn't find the examiner (fallback), look for 'Sommaire'
    if cut_index == -1:
        for i, child in enumerate(body):
            text = ""
            if child.tag.endswith('p'):
                from docx.text.paragraph import Paragraph
                text = Paragraph(child, None).text
            
            if "Sommaire" in text:
                cut_index = i
                break
    
    if cut_index != -1:
        print(f"Truncating document from element index {cut_index}...")
        # Remove everything from end to cut_index
        # We start from len-1 down to cut_index to avoid shifting indices issues
        while len(body) > cut_index:
            body.remove(body[-1])
            
        # Add a page break to start fresh
        doc.add_page_break()
    else:
        print("Warning: Could not determine where the cover page ends. Appending to end.")
        doc.add_page_break()

    # Update Title on Cover Page
    for p in doc.paragraphs:
        if "Cahier de charges" in p.text:
            p.text = p.text.replace("Cahier de charges", "Rapport Final")

    # Clean up any potential leftover empty paragraphs at the very end of cover?
    # Not strictly necessary, page break handles it.

def build_final_report_content(doc):
    # --- Table des Matières ---
    doc.add_heading('Table des Matières', level=1)
    p = doc.add_paragraph("Remarque : Pour mettre à jour la table des matières, faites un clic droit dessus et sélectionnez 'Mettre à jour les champs'.")
    p.runs[0].font.italic = True
    p.runs[0].font.size = Pt(10)
    add_toc(doc)
    doc.add_page_break()

    # --- Introduction ---
    doc.add_heading('Introduction', level=1)
    
    doc.add_heading('1. Contexte', level=2)
    doc.add_paragraph("Le langage Pascal, bien qu’ancien, reste un support pédagogique de référence pour l’apprentissage de la compilation. Ce projet vise à concevoir un compilateur simplifié pour le sous-ensemble 'Mini-Pascal' en utilisant Python et la bibliothèque PLY.")
    
    doc.add_heading('2. Objectif Général', level=2)
    doc.add_paragraph("L'objectif est de maîtriser la chaîne de compilation : Analyse Lexicale (Scanner), Analyse Syntaxique (Parser) et Gestion des Erreurs, tout en fournissant une interface graphique conviviale pour les utilisateurs.")

    # --- Chapitre 1: Définition du besoin ---
    doc.add_heading('Chapitre 1 : Définition et Périmètre', level=1)
    
    doc.add_heading('1.1. Problématique', level=2)
    doc.add_paragraph("L'absence d'outils simples pour visualiser le processus de compilation du Pascal motive ce projet à but éducatif. Il s'agit de permettre aux étudiants de comprendre comment un code source est transformé en structure abstraite.")

    doc.add_heading('1.2. Périmètre Fonctionnel (Scope)', level=2)
    p = doc.add_paragraph()
    run = p.add_run("Inclus (Ce qui est géré) :")
    run.bold = True
    doc.add_paragraph("- Déclarations de variables (VAR, INTEGER).")
    doc.add_paragraph("- Instructions d'affectation (:=).")
    doc.add_paragraph("- Structures de contrôle (IF..THEN..ELSE, WHILE..DO).")
    doc.add_paragraph("- Opérateurs arithmétiques et logiques basiques (+, -, *, /, <, > etc).")
    doc.add_paragraph("- Bloc principal (BEGIN...END).")
    
    p = doc.add_paragraph()
    run = p.add_run("Exclus (Hors Scope) :")
    run.bold = True
    doc.add_paragraph("- Procédures et Fonctions (Non requis pour ce niveau).")
    doc.add_paragraph("- Tableaux, Pointeurs et Enregistrements.")
    doc.add_paragraph("- Types réels ou chaînes de caractères.")

    # --- Chapitre 2: Spécifications Techniques ---
    doc.add_heading('Chapitre 2 : Spécifications Techniques', level=1)
    doc.add_paragraph("Le langage est défini par une grammaire formelle EBNF qui structure la syntaxe du Mini-Pascal.")
    
    doc.add_heading('2.1. Grammaire EBNF Retenue', level=2)
    grammar = """
    program         = "program", identifier, ";", block, "." ;
    block           = [ variable-declaration ], compound-statement;
    variable-declaration = "var", { identifier, ":", type, ";" } ;
    type            = "integer";
    compound-statement = "begin", { statement ";" }, "end" ;
    statement       = assignment | if-statement | while-statement | compound-statement ;
    assignment      = identifier, ":=", expression ;
    if-statement    = "if", expression, "then", statement, [ "else", statement ] ;
    while-statement = "while", expression, "do", statement ;
    """
    p = doc.add_paragraph(grammar)
    p.style = 'No Spacing'
    p.runs[0].font.name = 'Courier New'
    p.runs[0].font.size = Pt(10)
    p.runs[0].font.color.rgb = RGBColor(0, 50, 0)

    # --- Chapitre 3: Analyse Lexicale ---
    doc.add_heading('Chapitre 3 : Analyse Lexicale', level=1)
    doc.add_paragraph("L'analyse lexicale découpe le code source en une suite de tokens identifiables par le parser.")
    
    doc.add_heading('3.1. Liste des Tokens', level=2)
    tokens_text = "Mots-clés : PROGRAM, VAR, BEGIN, END, IF, THEN, ELSE, WHILE, DO, INTEGER.\n" \
                  "Opérateurs : +, -, *, /, :=, =, <>, <, <=, >, >=.\n" \
                  "Séparateurs : ; , : . ( )"
    doc.add_paragraph(tokens_text)

    # --- Chapitre 4: Implémentation & Code Source ---
    doc.add_heading('Chapitre 4 : Implémentation logicielle', level=1)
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
    doc.add_paragraph("\n" * 6)

    # Test Syntaxique
    doc.add_heading('5.2. Test de l\'Analyse Syntaxique', level=2)
    doc.add_paragraph("Scénario : L'utilisateur lance l'analyse syntaxique. L'arbre syntaxique (AST) est généré.")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("\n\n[INSERER CAPTURE D'ECRAN DU RESULTAT AST ICI]\n\n")
    set_style(run, bold=True, color=RGBColor(255, 0, 0))
    doc.add_paragraph("\n" * 6)
    
    # Test Erreur
    doc.add_heading('5.3. Test de Gestion d\'Erreur', level=2)
    doc.add_paragraph("Scénario : Le code contient une erreur (ex: point-virgule manquant). L'application signale l'erreur à la ligne spécifique.")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("\n\n[INSERER CAPTURE D'ECRAN ERREUR ICI]\n\n")
    set_style(run, bold=True, color=RGBColor(255, 0, 0))
    doc.add_paragraph("\n" * 6)

    doc.add_heading('Conclusion', level=1)
    doc.add_paragraph("Ce projet a permis de mettre en pratique les concepts théoriques de la compilation. Le compilateur réalisé couvre l'ensemble des fonctionnalités du Mini-Pascal définies dans le cahier des charges et offre une base solide pour des extensions futures (génération de code assembleur, optimisation).")

    # --- Annexe ---
    doc.add_heading('Annexe : Glossaire', level=1)
    glossary = {
        "Token": "Unité lexicale élémentaire (mot-clé, identifiant, symbole).",
        "AST": " Abstract Syntax Tree (Arbre Syntaxique Abstrait), représentation arborescente de la structure du code.",
        "EBNF": "Extended Backus-Naur Form (Notation pour décrire la grammaire).",
        "LALR(1)": "Look-Ahead Left-to-Right Rightmost derivation (Algorithme de parsing utilisé par PLY).",
    }
    for term, definition in glossary.items():
        p = doc.add_paragraph()
        run = p.add_run(term + " : ")
        run.bold = True
        p.add_run(definition)


def process():
    print(f"Loading {input_filename}...")
    try:
        doc = Document(input_filename)
        truncate_document_after_cover(doc)
        build_final_report_content(doc)
        doc.save(output_filename)
        print(f"Success! Report generated: {output_filename}")
    except PermissionError:
        print("Error: The file is open. Close it and try again.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    process()
