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

def add_box(slide, x, y, w, h, text, color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    shape.text = text
    if color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
    else:
        shape.fill.background() # Transparent/Default
        shape.line.color.rgb = RGBColor(0, 0, 0)
    
    # Center text
    for paragraph in shape.text_frame.paragraphs:
        paragraph.alignment = PP_ALIGN.CENTER
        paragraph.font.color.rgb = RGBColor(0, 0, 0)
    return shape

def create_presentation():
    prs = Presentation()

    # Slide 1: Title Slide
    slide_layout = prs.slide_layouts[0] 
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Analyseur Lexical et Syntaxique Mini-Pascal"
    subtitle.text = "Université de Douala - Faculté des Sciences\nDépartement Informatique\nProjet TPE INF 325 - Groupe 1\n\nExaminateur : Mr Kevin FONKOUA"

    # Slide 1.5: Group Members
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

    # Slide 2: Introduction
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Context et Objectifs"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    
    p = text_frame.add_paragraph()
    p.text = "Contexte :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "Le langage Pascal est un excellent support pédagogique pour comprendre la compilation."
    p.level = 1
    
    p = text_frame.add_paragraph()
    p.text = "Objectif :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "Réaliser un compilateur simplifié pour 'Mini-Pascal' (sous-ensemble)."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Implémenter les phases : Analyse Lexicale & Analyse Syntaxique."
    p.level = 1

    # Slide 3: Technologies
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Technologies et Outils"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    
    p = text_frame.add_paragraph()
    p.text = "Langage : Python 3.x"
    p = text_frame.add_paragraph()
    p.text = "Bibliothèques :"
    p = text_frame.add_paragraph()
    p.text = "• PLY (Python Lex-Yacc) : Pour la génération du lexer et du parser."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Tkinter : Pour l'interface graphique utilisateur (GUI)."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Approche de Parsing : LALR(1) / LR(0)"
    p = text_frame.add_paragraph()
    p.text = "• Choisi pour sa robustesse avec les structures imbriquées (begin/end, if/else)."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Compatible nativement avec PLY."
    p.level = 1

    # Slide 4: Analyse Lexicale (Détails enrichis)
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Analyse Lexicale (Le Scanner)"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Tokens reconnus (Défini dans Rendu 1) :"
    
    p = text_frame.add_paragraph()
    p.text = "Mots Clés : PROGRAM, VAR, INTEGER, BEGIN, END, IF, THEN, ELSE, WHILE, DO"
    p.level = 1
    p.font.size = Pt(16)
    
    p = text_frame.add_paragraph()
    p.text = "Opérateurs : +, -, *, /, :=, =, <>, <, <=, >, >="
    p.level = 1
    p.font.size = Pt(16)
    
    p = text_frame.add_paragraph()
    p.text = "Délimiteurs : ; (SEMI), : (COLON), , (COMMA), . (DOT), ( ) (PARENS)"
    p.level = 1
    p.font.size = Pt(16)
    
    p = text_frame.add_paragraph()
    p.text = "Autres : ID (Identifiants), NUMBER (Entiers)"
    p.level = 1
    p.font.size = Pt(16)

    # Slide 4.5: Schéma Lexical
    slide = prs.slides.add_slide(prs.slide_layouts[6]) 
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_box.text_frame.text = "Processus Lexical"
    title_box.text_frame.paragraphs[0].font.size = Pt(24)
    title_box.text_frame.paragraphs[0].font.bold = True
    title_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    add_box(slide, Inches(0.5), Inches(2.5), Inches(2), Inches(1), 'Source:\nx := 10 + 2;', RGBColor(220, 220, 220))
    add_flow_arrow(slide, Inches(2.6), Inches(2.85), Inches(0.8), Inches(0.3))
    add_box(slide, Inches(3.5), Inches(2.2), Inches(1.5), Inches(1.5), 'LEXER\n(Regex Rules)', RGBColor(100, 149, 237))
    add_flow_arrow(slide, Inches(5.1), Inches(2.85), Inches(0.8), Inches(0.3))
    
    y_start = 1.5
    tokens = ["ID ('x')", "ASSIGN (':=')", "NUMBER (10)", "PLUS ('+')", "NUMBER (2)", "SEMI (';')"]
    for i, token in enumerate(tokens):
        add_box(slide, Inches(6), Inches(y_start + i*0.6), Inches(3), Inches(0.5), f"Token: {token}", RGBColor(144, 238, 144))

    # Slide 5: Analyse Syntaxique (Grammaire)
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Analyse Syntaxique & Grammaire"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Règles de production principales (EBNF) :"
    
    p = text_frame.add_paragraph()
    p.text = "program = 'program' ID ';' block '.'"
    p.level = 1
    p.font.name = 'Courier New'
    
    p = text_frame.add_paragraph()
    p.text = "block = [variable-declaration] compound-statement"
    p.level = 1
    p.font.name = 'Courier New'
    
    p = text_frame.add_paragraph()
    p.text = "statement = assignment | if-stmt | while-stmt | compound-stmt"
    p.level = 1
    p.font.name = 'Courier New'
    
    p = text_frame.add_paragraph()
    p.text = "expression = simple-expression [relop simple-expression]"
    p.level = 1
    p.font.name = 'Courier New'

    # Slide 5.5: Schéma AST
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

    # Slide 6: Interface & Conclusion
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Interface et Conclusion"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    
    p = text_frame.add_paragraph()
    p.text = "Interface (GUI) :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "• Édition de code, Chargement/Sauvegarde, Visualisation des erreurs et tokens."
    p.level = 1
    
    p = text_frame.add_paragraph()
    p.text = "Conclusion :"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "• Compilateur fonctionnel respectant les spécificités du Mini-Pascal."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "• Maîtrise des concepts : Automates finis, Grammaires EBNF, Parsing LR."
    p.level = 1

    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f'Presentation_MiniPascal_{timestamp}.pptx'
    prs.save(filename)
    print(f"Présentation générée : {filename}")

if __name__ == "__main__":
    create_presentation()
