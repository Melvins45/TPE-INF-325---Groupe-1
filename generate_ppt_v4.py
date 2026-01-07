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
    subtitle.text = "Projet TPE INF 325 - Groupe 1\nRécapitulatif du Projet\n\nExaminateur : Mr Kevin FONKOUA"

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
        p.text = member  # Removed the "• " prefix
        p.level = 1
        p.font.size = Pt(14)

    # Slide 2: Introduction
    slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Introduction"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Objectif du Projet :"
    p = text_frame.add_paragraph()
    p.text = "Créer un analyseur pour un sous-ensemble du langage Pascal (MiniPascal)."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Technologies utilisées :"
    p = text_frame.add_paragraph()
    p.text = "Langage : Python 3"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Bibliothèque d'analyse : PLY (Python Lex-Yacc)"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Interface Graphique : Tkinter"
    p.level = 1

    # Slide 3: Architecture
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Architecture du Projet"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Structure modulaire :"
    
    p = text_frame.add_paragraph()
    p.text = "1. Lexer (analyseLexicalePLY.py) : Tokenisation"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "2. Parser (analyseSyntaxiquePLY.py) : Structure grammaticale"
    p.font.bold = True
    p = text_frame.add_paragraph()
    p.text = "3. Interface (interfaceMiniPascal.py) : Interaction utilisateur"
    p.font.bold = True

    # Slide 4: Analyse Lexicale
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Analyse Lexicale (Le Scanner)"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Rôle : Découper le flux de caractères en tokens significatifs."
    
    p = text_frame.add_paragraph()
    p.text = "Mots réservés : PROGRAM, VAR, BEGIN, END..."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Identificateurs et Nombres"
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "Signes de ponctuation : :=, ;, :"
    p.level = 1

    # Slide 4.5: Schéma Lexical (Diagramme)
    slide = prs.slides.add_slide(prs.slide_layouts[6]) # Blank layout
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_box.text_frame.text = "Exemple de Processus Lexical"
    title_box.text_frame.paragraphs[0].font.size = Pt(24)
    title_box.text_frame.paragraphs[0].font.bold = True
    title_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Input Code
    add_box(slide, Inches(0.5), Inches(2.5), Inches(2), Inches(1), 'Source:\nx := 10 + 2;', RGBColor(220, 220, 220))
    
    # Arrow 1
    add_flow_arrow(slide, Inches(2.6), Inches(2.85), Inches(0.8), Inches(0.3))

    # Lexer Process
    add_box(slide, Inches(3.5), Inches(2.2), Inches(1.5), Inches(1.5), 'LEXER\n(Regex)', RGBColor(100, 149, 237))

    # Arrow 2
    add_flow_arrow(slide, Inches(5.1), Inches(2.85), Inches(0.8), Inches(0.3))

    # Tokens Output
    y_start = 1.5
    tokens = ["ID ('x')", "ASSIGN (':=')", "NUMBER (10)", "PLUS ('+')", "NUMBER (2)", "SEMI (';')"]
    for i, token in enumerate(tokens):
        add_box(slide, Inches(6), Inches(y_start + i*0.6), Inches(3), Inches(0.5), f"Token: {token}", RGBColor(144, 238, 144))


    # Slide 5: Analyse Syntaxique
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Analyse Syntaxique (Le Parser)"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Rôle : Vérifier que la suite de tokens respecte la grammaire."
    
    p = text_frame.add_paragraph()
    p.text = "Utilise une grammaire LALR(1)."
    p = text_frame.add_paragraph()
    p.text = "Construit un Arbre Syntaxique Abstrait (AST) ou valide la structure."

    # Slide 5.5: Schéma Syntaxique (Diagramme Arbre)
    slide = prs.slides.add_slide(prs.slide_layouts[6]) # Blank
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(9), Inches(1))
    title_box.text_frame.text = "Exemple d'Arbre Syntaxique (AST)"
    title_box.text_frame.paragraphs[0].font.size = Pt(24)
    title_box.text_frame.paragraphs[0].font.bold = True
    title_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Use darker colors for better visibility
    color_root = RGBColor(255, 105, 180)  # HotPink
    color_node = RGBColor(255, 165, 0)    # Orange (darker than prev)
    color_leaf = RGBColor(135, 206, 235)  # SkyBlue (darker than prev)

    # Diagram Root
    root = add_box(slide, Inches(4), Inches(1.5), Inches(2), Inches(0.6), 'Assignment\n(:=)', color_root)
    
    # Left Child
    left = add_box(slide, Inches(2), Inches(3), Inches(1.5), Inches(0.6), 'Variable\n(x)', color_node)
    # Line Root -> Left
    add_line(slide, Inches(4.5), Inches(2.1), Inches(2.75), Inches(3))

    # Right Child (Expression)
    right = add_box(slide, Inches(6), Inches(3), Inches(2.5), Inches(0.6), 'Operation\n(+)', color_node)
    # Line Root -> Right
    add_line(slide, Inches(5.5), Inches(2.1), Inches(7.25), Inches(3))

    # Right Grandchildren
    g_left = add_box(slide, Inches(5.5), Inches(4.5), Inches(1), Inches(0.5), '10', color_leaf)
    # Line Right -> G_Left
    add_line(slide, Inches(7.25), Inches(3.6), Inches(6.0), Inches(4.5))

    g_right = add_box(slide, Inches(7.5), Inches(4.5), Inches(1), Inches(0.5), '2', color_leaf)
    # Line Right -> G_Right
    add_line(slide, Inches(7.25), Inches(3.6), Inches(8.0), Inches(4.5))


    # Slide 7: Conclusion
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    title.text = "Conclusion"
    content = slide.placeholders[1]
    text_frame = content.text_frame
    text_frame.text = "Bilan :"
    
    p = text_frame.add_paragraph()
    p.text = "Le projet a permis de comprendre les étapes fondamentales de la compilation."
    p.level = 1
    p = text_frame.add_paragraph()
    p.text = "L'approche modulaire facilite l'ajout futur de fonctionnalités (ex: génération de code)."
    p.level = 1

    timestamp = time.strftime("%Y%m%d-%H%M%S")
    filename = f'Presentation_MiniPascal_{timestamp}.pptx'
    prs.save(filename)
    print(f"Présentation générée : {filename}")

if __name__ == "__main__":
    create_presentation()
