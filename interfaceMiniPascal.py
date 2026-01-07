import configparser
import os
import pprint
import tkinter as tk
from tkinter import scrolledtext, messagebox
import re
from tkinter import filedialog
from analyseLexicalePLY import Lexer
from analyseSyntaxiquePLY import Parser

current_file = ""
settings_file = "app_settings.ini"
last_directory = "/"
title = "Mini Compilateur Pascal - Groupe 1 TPE INF 355"

def analyseLexicale(code):
    lexer = Lexer()
    lexer.build()

    return lexer.tokenize(code)

def analyseSyntaxique(code):
    parser = Parser(debug=False)
    parser.build()

    return parser.parse(code)

def load_settings():
    """Charge le dernier répertoire utilisé depuis le fichier INI."""
    global last_directory
    config = configparser.ConfigParser()
    if os.path.exists(settings_file):
        config.read(settings_file)
        if 'Settings' in config and 'LastDir' in config['Settings']:
            if os.path.isdir(config['Settings']['LastDir']):
                last_directory = config['Settings']['LastDir']
                print(f"Dossier par défaut chargé : {last_directory}")

def save_settings(directory_path):
    """Sauvegarde le dernier répertoire utilisé dans le fichier INI."""
    config = configparser.ConfigParser()
    config['Settings'] = {'LastDir': directory_path}
    try:
        with open(settings_file, 'w') as configfile:
            config.write(configfile)
    except IOError as e:
        print(f"Attention: Impossible de sauvegarder les paramètres : {e}")

def open_file():
    global current_file
    f_path = filedialog.askopenfilename(
        initialdir=last_directory,
        title="Sélectionner un fichier Pascal",
        filetypes=(("Fichiers Pascal", "*.pas"), ("Tous les fichiers", "*.*"))
    )
    if f_path:
        current_file = f_path
        try:
            with open(f_path, 'r') as f:
                content = f.read()
                text_editor.delete(1.0, tk.END)
                text_editor.insert(tk.INSERT, content)
            fenetre.title(f"{title} - {os.path.basename(f_path)}")
            save_settings(os.path.dirname(f_path))
        except IOError as e:
            messagebox.showerror("Erreur de lecture", f"Impossible de lire le fichier: {e}")

def save_file():
    global current_file
    if not current_file:
        save_file_as()
        return

    try:
        content = text_editor.get(1.0, tk.END)
        with open(current_file, 'w') as f:
            f.write(content)
        messagebox.showinfo("Succès de l'enregistrement", f"Fichier sauvegardé avec succès dans :\n{current_file}")
        save_settings(os.path.dirname(current_file))
    except IOError as e:
        messagebox.showerror("Erreur d'écriture", f"Impossible de sauvegarder le fichier: {e}")

def save_file_as():
    f_path = filedialog.asksaveasfilename(
        defaultextension=".pas",
        filetypes=(("Fichiers Pascal", "*.pas"), ("Tous les fichiers", "*.*")),
        title="Sauvegarder le fichier sous..."
    )
    if f_path:
        global current_file
        current_file= f_path
        save_file()
        fenetre.title(f"{title} - {os.path.basename(f_path)}")
        save_settings(os.path.dirname(f_path))

def analyseLexicaleCode():
    code = text_editor.get("1.0", tk.END)
    tokens, errorsLex = analyseLexicale(code)

    output_box.delete("1.0", tk.END)
    if len(errorsLex) != 0 :
        output_box.insert(tk.END, "\n Erreurs détectées :\n")
        for err in errorsLex:
            output_box.insert(tk.END, f"- {err}\n")
        output_box.config(fg="red")
    else :
        output_box.insert(tk.END, " Tokens reconnus :\n")
        for tok in tokens:
            output_box.insert(tk.END, f"{tok}\n")
        output_box.config(fg="black")

def analyseSyntaxiqueCode():
    code = text_editor.get("1.0", tk.END)
    tokens, errorsLex = analyseLexicale(code)
    if len(errorsLex) == 0 :
        ast, errorsYacc = analyseSyntaxique(code)

    output_box.delete("1.0", tk.END)
    if len(errorsLex) != 0 :
        output_box.insert(tk.END, "\n Erreurs détectées :\n")
        for err in errorsLex:
            output_box.insert(tk.END, f"- {err}\n")
        output_box.config(fg="red")
    else :
        if len(errorsYacc) :
            output_box.insert(tk.END, "\n Erreurs détectées :\n")
            for err in errorsYacc:
                output_box.insert(tk.END, f"- {err}\n")
            output_box.config(fg="red")
        else :
            output_box.insert(tk.END, " Arbre Syntaxique Abstrait (AST) :\n")
            ast_pretty = pprint.pformat(ast, indent=2, width=80)
            output_box.insert(tk.END, ast_pretty)
            output_box.config(fg="black")

fenetre = tk.Tk()
fenetre.title(title)
fenetre.geometry("800x600")
load_settings()

label_code = tk.Label(fenetre, text="Éditeur de code Pascal :")
label_code.pack(anchor="w", padx=10, pady=5)

text_editor = scrolledtext.ScrolledText(fenetre, width=100, height=20, font=("Courier", 12))
text_editor.pack(padx=10, pady=5)

button_frame = tk.Frame(fenetre)
button_frame.pack(pady=10)

btn_ouvrirFichier = tk.Button(button_frame, text="Ouvrir Fichier Pascal", command=open_file, bg="#4CAF50", fg="white")
btn_ouvrirFichier.pack(side=tk.LEFT, padx=5)

btn_enregistrerFichier = tk.Button(button_frame, text="Enregistrer", command=save_file, bg="#4CAF50", fg="white")
btn_enregistrerFichier.pack(side=tk.LEFT, padx=5)

btn_enregistrerSousFichier = tk.Button(button_frame, text="Enregistrer Sous", command=save_file_as, bg="#4CAF50", fg="white")
btn_enregistrerSousFichier.pack(side=tk.LEFT, padx=5)

btn_analyseLexicale = tk.Button(button_frame, text="Analyse Lexicale", command=analyseLexicaleCode, bg="#4CAF50", fg="white")
btn_analyseLexicale.pack(side=tk.LEFT, padx=5)

btn_analyseSyntaxique = tk.Button(button_frame, text="Analyse Syntaxique", command=analyseSyntaxiqueCode, bg="#4CAF50", fg="white")
btn_analyseSyntaxique.pack(side=tk.LEFT, padx=5)

label_output = tk.Label(fenetre, text="Résultats de l’analyse :")
label_output.pack( anchor="w", padx=5)

output_box = scrolledtext.ScrolledText(fenetre, width=100, height=15, font=("Courier", 11), bg="#f0f0f0")
output_box.pack(padx=10, pady=5)

fenetre.mainloop()
