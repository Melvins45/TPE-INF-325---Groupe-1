from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
import time

def create_presentation():
    prs = Presentation()

    # Slide 1: Title Slide
    slide_layout = prs.slide_layouts[0] # Title Slide
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Analyseur Lexical et Syntaxique Mini-Pascal"
    subtitle.text = "Projet TPE INF 325 - Groupe 1\nRécapitulatif du Projet\n\nExaminateur : Mr Kevin FONKOUA"

    # Slide 1.5: Group Members
    slide_layout = prs.slide_layouts[1] # Title and Content
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Membres du Groupe 1"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Étudiants :"
    
    members = [
        "NITOPOP JEATSA GUILLAUME MELVIN (CHEF)",
        "DEMANOU KEMKENG DILAN",
        "GANDJOU FOMEKONG CHARNELLE",
        "NOUMI TCHADJA NAEVA DORLINE",
        "CHANGA AVANA ROLINE LEA",
        "NYAMI SIDOINE LETICIA",
        "MFONDEN NDAPAIN BRICE RAYAN",
        "SONKOUE NGUEYON ELVIRA SOREL",
        "GUIFO TAGNE RAYAN ARVID"
    ]
    
    for member in members:
        p = text_frame.add_paragraph()
        p.text = "• " + member
        p.level = 1
        p.font.size = Pt(14)

    # Slide 2: Introduction
    slide_layout = prs.slide_layouts[1] # Title and Content
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Introduction"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Objectif du Projet :"
    p = text_frame.add_paragraph()
    p.text = "• Créer un analyseur pour un sous-ensemble du langage Pascal (MiniPascal)."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Technologies utilisées :"
    p = text_frame.add_paragraph()
    p.text = "• Langage : Python 3"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Bibliothèque d'analyse : PLY (Python Lex-Yacc)"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Interface Graphique : Tkinter"
    p.level = 1

    # Slide 3: Architecture
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Architecture du Projet"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Structure modulaire en 3 parties :"
    
    p = text_frame.add_paragraph()
    p.text = "1. Lexer (analyseLexicalePLY.py)"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "   Responsable de la tokenisation (découpage du texte)."
    
    p = text_frame.add_paragraph()
    p.text = "2. Parser (analyseSyntaxiquePLY.py)"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "   Vérifie la grammaire et la structure du code."
    
    p = text_frame.add_paragraph()
    p.text = "3. Interface (interfaceMiniPascal.py)"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "   Permet l'interaction utilisateur et la visualisation."

    # Slide 4: Analyse Lexicale
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Analyse Lexicale (Le Scanner)"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Basé sur ply.lex"
    
    p = text_frame.add_paragraph()
    p.text = "Tokens identifiés :"
    p = text_frame.add_paragraph()
    p.text = "• Mots réservés (PROGRAM, VAR, BEGIN, END, IF, WHILE...)"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Opérateurs et Symboles (+, -, *, /, :=, ;, :)"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Identifiants (variables) et Nombres entiers"
    p.level = 1
    
    p = text_frame.add_paragraph()
    p.text = "Gestion des erreurs :"
    p = text_frame.add_paragraph()
    p.text = "• Détection des caractères illégaux avec numéro de ligne précis."
    p.level = 1

    # Slide 4.5: Code Image Placeholder (Lexer)
    slide = prs.slides.add_slide(prs.slide_layouts[6]) # Blank layout
    txBox = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(8), Inches(1))
    tf = txBox.text_frame
    tf.text = "Insérer ici une capture d'écran de lexer (analyseLexicalePLY.py)"
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Slide 5: Analyse Syntaxique
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Analyse Syntaxique (Le Parser)"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Basé sur ply.yacc (Analyse LALR)"
    
    p = text_frame.add_paragraph()
    p.text = "Règles Grammaticales définies :"
    p = text_frame.add_paragraph()
    p.text = "• Structure globale : Program -> Var Decl -> Block"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Instructions composées (BEGIN ... END)"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Contrôle de flux (IF/THEN/ELSE, WHILE/DO)"
    p.level = 1
    
    p = text_frame.add_paragraph()
    p.text = "Fonctionnalités avancées :"
    p = text_frame.add_paragraph()
    p.text = "• Gestion de la priorité des opérateurs (Precedence)."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Construction d'un Arbre Syntaxique Abstrait (initial)."
    p.level = 1

    # Slide 5.5: Code Image Placeholder (Parser)
    slide = prs.slides.add_slide(prs.slide_layouts[6]) # Blank layout
    txBox = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(8), Inches(1))
    tf = txBox.text_frame
    tf.text = "Insérer ici une capture d'écran du parser (analyseSyntaxiquePLY.py)"
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Slide 6: Interface Utilisateur
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Interface Graphique (GUI)"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Implémentée avec Tkinter"
    
    p = text_frame.add_paragraph()
    p.text = "Fonctionnalités :"
    p = text_frame.add_paragraph()
    p.text = "• Éditeur de texte intégré avec scroll."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Chargement et Sauvegarde de fichiers .pas."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Persistance des paramètres (dernier dossier ouvert via .ini)."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Affichage clair des résultats d'analyse."
    p.level = 1

    # Slide 6.5: Code Image Placeholder (Interface)
    slide = prs.slides.add_slide(prs.slide_layouts[6]) # Blank layout
    txBox = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(8), Inches(1))
    tf = txBox.text_frame
    tf.text = "Insérer ici une capture d'écran de l'interface"
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Slide 7: Conclusion
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Conclusion et Perspectives"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Ce qui a été abouti :"
    
    p = text_frame.add_paragraph()
    p.text = "• Un analyseur lexical et syntaxique fonctionnel."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Une interface utilisateur simple et efficace."
    p.level = 1
    
    p = text_frame.add_paragraph()
    p.text = "Perspectives d'amélioration :"
    p = text_frame.add_paragraph()
    p.text = "• Analyse sémantique (vérification des types)."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Génération de code intermédiaire ou exécution."
    p.level = 1

    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f'Presentation_MiniPascal_{timestamp}.pptx'
    prs.save(filename)
    print(f"Présentation générée : {filename}")

if __name__ == "__main__":
    create_presentation()
