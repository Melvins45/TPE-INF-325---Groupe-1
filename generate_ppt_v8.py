from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.dml.color import RGBColor
import time

def add_flow_arrow(slide, x, y, w, h):
    shape = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x, y, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(0, 0, 0)
    shape.line.fill.background()
    return shape

def add_line(slide, x1, y1, x2, y2):
    connector = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    connector.line.fill.solid()
    connector.line.fill.fore_color.rgb = RGBColor(0, 0, 0)
    connector.line.width = Pt(2)
    return connector

def add_box(slide, x, y, w, h, text, color=None, text_color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    shape.text = text
    if color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
    else:
        shape.fill.background()
        shape.line.color.rgb = RGBColor(0, 0, 0)
    
    # Center text
    for paragraph in shape.text_frame.paragraphs:
        paragraph.alignment = PP_ALIGN.CENTER
        if text_color:
            paragraph.font.color.rgb = text_color
        else:
            paragraph.font.color.rgb = RGBColor(0, 0, 0)
    return shape

def create_presentation():
    prs = Presentation()

    # Slide 1: Title Slide (No Change)
    slide_layout = prs.slide_layouts[0] 
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Analyseur Lexical et Syntaxique Mini-Pascal"
    subtitle.text = "Université de Douala - Faculté des Sciences\nDépartement Informatique\nProjet TPE INF 325 - Groupe 1\n\nExaminateur : Mr Kevin FONKOUA"

    # Slide 2: Group Members (No Change)
    slide_layout = prs.slide_layouts[1] 
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Membres du Groupe 1"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Étudiants :"
    
    members = [
        "NITOPOP JEATSA GUILLAUME MELVIN (CHEF) - 20S43003",
        "DEMANOU KEMKENG DILAN - 25S03516",
        "GANDJOU FOMEKONG CHARNELLE - 22S73752",
        "NOUMI TCHADJA NAEVA DORLINE - 22S77215",
        "CHANGA AVANA ROLINE LEA - 23S85791",
        "NYAMI SIDOINE LETICIA - 23S87756",
        "MFONDEN NDAPAIN BRICE RAYAN - 23S91249",
        "SONKOUE NGUEYON ELVIRA SOREL - 21S57280",
        "GUIFO TAGNE RAYAN ARVID - 23S86145"
    ]
    
    for member in members:
        p = text_frame.add_paragraph()
        p.text = member
        p.level = 1
        p.font.size = Pt(14)

    # Slide 3: Context, Objective & Scope (No Change)
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Contexte et Cahier des Charges"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Réponse aux exigences du TPE INF 325 :"
    
    p = text_frame.add_paragraph()
    p.text = "Objectif Visé :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "Concevoir un compilateur pour le sous-ensemble 'Mini-Pascal'."
    p.level = 1
    
    p = text_frame.add_paragraph()
    p.text = "Périmètre Fonctionnel (Scope) :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "Inclus : Déclarations (var, integer), Affectations (:=), Contrôle (if, while), Opérateurs."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Exclus (Hors-scope) : Fonctions, procédures, pointeurs et types complexes."
    p.level = 1

    # Slide 4: Methodology & Tools (MERGED)
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Méthodologie et Choix Techniques"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    # Use 14pt generic text size for better fit
    
    p = text_frame.add_paragraph()
    p.text = "Phases du Projet (Respect des Rendus) :"
    p.font.bold = True
    p.font.size = Pt(20)
    
    p = text_frame.add_paragraph()
    p.text = "1. Spécifications & Grammaire EBNF."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "2. Analyse Lexicale (Automates & Regex)."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "3. Analyse Syntaxique (AST) & Gestion Erreurs."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "4. Rendu Final (Interface graphique)."
    p.level = 1

    p = text_frame.add_paragraph()
    p.text = "Outils Utilisés :"
    p.font.bold = True
    p.font.size = Pt(20)
    
    p = text_frame.add_paragraph()
    p.text = "Python 3.x + PLY : Alternative validée à Lex/Yacc."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Tkinter : Pour l'interface interactive demandée."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Parsing LALR(1) : Robuste pour les blocs imbriqués."
    p.level = 1

    # Slide 5: Analyse Lexicale
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Analyse Lexicale (Le Scanner)"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Transformation du flux de caractères en tokens :"
    
    p = text_frame.add_paragraph()
    p.text = "Mots Clés Définis :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "PROGRAM, VAR, INTEGER, BEGIN, END, IF, THEN, ELSE, WHILE, DO"
    p.level = 1
    
    p = text_frame.add_paragraph()
    p.text = "Opérateurs Supportés :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "+, -, *, /, :=, =, <, >, <=, >=, <>"
    p.level = 1
    
    p = text_frame.add_paragraph()
    p.text = "Identifiants & Constantes :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "ID (Noms de variables), NUMBER (Entiers positifs)."
    p.level = 1

    # Slide 6: Schéma Lexical
    slide = prs.slides.add_slide(prs.slide_layouts[6]) 
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_box.text_frame.text = "Processus Lexical"
    title_box.text_frame.paragraphs[0].font.size = Pt(24)
    title_box.text_frame.paragraphs[0].font.bold = True
    title_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    color_input = RGBColor(169, 169, 169) # DarkGray
    color_process = RGBColor(100, 149, 237) # CornflowerBlue
    color_token = RGBColor(60, 179, 113)    # MediumSeaGreen

    add_box(slide, Inches(0.5), Inches(2.5), Inches(2), Inches(1), 'Source:\nx := 10 + 2;', color_input)
    add_flow_arrow(slide, Inches(2.6), Inches(2.85), Inches(0.8), Inches(0.3))
    add_box(slide, Inches(3.5), Inches(2.2), Inches(1.5), Inches(1.5), 'LEXER\n(Regex Rules)', color_process)
    add_flow_arrow(slide, Inches(5.1), Inches(2.85), Inches(0.8), Inches(0.3))
    
    y_start = 1.5
    tokens = ["ID ('x')", "ASSIGN (':=')", "NUMBER (10)", "PLUS ('+')", "NUMBER (2)", "SEMI (';')"]
    for i, token in enumerate(tokens):
        add_box(slide, Inches(6), Inches(y_start + i*0.6), Inches(3), Inches(0.5), f"Token: {token}", color_token)

    # Slide 7: Analyse Syntaxique
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Analyse Syntaxique & Grammaire"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Vérification structurelle selon règles EBNF :"
    
    p = text_frame.add_paragraph()
    p.text = "Structure Globale :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "program = 'program' ID ';' block '.'"
    p.level = 1
    p.font.name = 'Courier New'
    
    p = text_frame.add_paragraph()
    p.text = "Bloc & Instructions :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "block = [variable-declaration] compound-statement"
    p.level = 1
    p.font.name = 'Courier New'
    
    p = text_frame.add_paragraph()
    p.text = "Contrôle :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "statement = assignment | if-stmt | while-stmt"
    p.level = 1
    p.font.name = 'Courier New'

    # Slide 8: Schéma AST
    slide = prs.slides.add_slide(prs.slide_layouts[6]) 
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_box.text_frame.text = "Arbre Syntaxique (AST) - Exemple"
    title_box.text_frame.paragraphs[0].font.size = Pt(24)
    title_box.text_frame.paragraphs[0].font.bold = True
    title_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    color_root = RGBColor(255, 105, 180)  # HotPink
    color_node = RGBColor(255, 140, 0)    # DarkOrange
    color_leaf = RGBColor(70, 130, 180)   # SteelBlue

    root = add_box(slide, Inches(4), Inches(1.5), Inches(2), Inches(0.6), 'Assignment\n(:=)', color_root)
    left = add_box(slide, Inches(2), Inches(3), Inches(1.5), Inches(0.6), 'Variable\n(x)', color_node)
    add_line(slide, Inches(4.5), Inches(2.1), Inches(2.75), Inches(3))

    right = add_box(slide, Inches(6), Inches(3), Inches(2.5), Inches(0.6), 'Operation\n(+)', color_node)
    add_line(slide, Inches(5.5), Inches(2.1), Inches(7.25), Inches(3))

    g_left = add_box(slide, Inches(5.5), Inches(4.5), Inches(1), Inches(0.5), '10', color_leaf)
    add_line(slide, Inches(7.25), Inches(3.6), Inches(6.0), Inches(4.5))

    g_right = add_box(slide, Inches(7.5), Inches(4.5), Inches(1), Inches(0.5), '2', color_leaf)
    add_line(slide, Inches(7.25), Inches(3.6), Inches(8.0), Inches(4.5))

    # Slide 9: Interface Placeholder
    slide = prs.slides.add_slide(prs.slide_layouts[6]) 
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    title_box.text_frame.text = "Aperçu de l'Interface Utilisateur (Livrable Final)"
    title_box.text_frame.paragraphs[0].font.size = Pt(28)
    title_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    # Placeholder box for image
    box = add_box(slide, Inches(1), Inches(2), Inches(8), Inches(4.5), "Insérer la capture d'écran de l'interface Mini-Pascal ici")
    box.fill.background()
    box.line.dash_style = 1 


    # Slide 10: Conclusion
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Conclusion et Perspectives"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Bilan du projet académique :"
    
    p = text_frame.add_paragraph()
    p.text = "Réussites :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "Compilateur Mini-Pascal complet et fonctionnel respectant les 4 phases."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Maîtrise pratique des concepts théoriques (Grammaires, Parsers)."
    p.level = 1
    
    p = text_frame.add_paragraph()
    p.text = "Perspectives :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "Évolution vers une analyse sémantique (types)."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Génération de code cible pour exécution concrète."
    p.level = 1

    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f'Presentation_MiniPascal_Finale_{timestamp}.pptx'
    prs.save(filename)
    print(f"Présentation version finale générée : {filename}")
    print(f"Nombre de diapositives créées : {len(prs.slides)}")

if __name__ == "__main__":
    create_presentation()
