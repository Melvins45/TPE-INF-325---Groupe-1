# Interface Graphique (interfaceMiniPascal.py)

## Vue d'ensemble

L'interface graphique est la couche de présentation du compilateur Mini-Pascal. Elle permet à l'utilisateur d'écrire du code Pascal, d'exécuter l'analyse lexicale/syntaxique, de gérer des fichiers, et de voir les résultats de manière conviviale.

### Architecture globale :
```
Utilisateur
    ↓ (écrit du code)
Interface Graphique (Tkinter)
    ↓ (appelle)
Lexer / Parser
    ↓ (produit)
Tokens / AST / Erreurs
    ↓ (affiche)
Interface Graphique
```

---

## Bibliothèques utilisées et pourquoi

| Bibliothèque | Usage | Pourquoi ? |
|---|---|---|
| **tkinter** | Interface graphique | Standard Python, incluse, légère, simple |
| **configparser** | Sauvegarde paramètres | Gérer un fichier INI pour les préférences |
| **os** | Accès fichiers | Manipuler chemins, répertoires |
| **pprint** | Affichage AST | Formater l'arbre syntaxique lisiblement |
| **re** | Expressions régulières | (Importé mais peu utilisé dans ce code) |
| **filedialog** | Dialogue fichiers | Ouvrir/enregistrer fichiers simplement |

---

## Structure générale du code

### 1. **Imports et variables globales**

```python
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
```

**Explications** :
- **`from analyseLexicalePLY import Lexer`** : Importer le lexer personnalisé
- **`from analyseSyntaxiquePLY import Parser`** : Importer le parser personnalisé
- **Variables globales** : Partager l'état entre les fonctions callback
  - `current_file` : Fichier actuellement édité
  - `settings_file` : Nom du fichier de configuration
  - `last_directory` : Dernier dossier d'ouverture (pour UX)
  - `title` : Titre de la fenêtre

---

### 2. **Fonctions d'analyse**

#### a) Analyse lexicale

```python
def analyseLexicale(code):
    lexer = Lexer()
    lexer.build()
    return lexer.tokenize(code)
```

**Étapes** :
1. Créer une instance du lexer
2. Construire le lexer (générer les règles)
3. Tokeniser le code et retourner tokens + erreurs

**Utilisée par** : Bouton "Analyse Lexicale" et en pré-vérification avant le parsing

#### b) Analyse syntaxique

```python
def analyseSyntaxique(code):
    parser = Parser(debug=False)
    parser.build()
    return parser.parse(code)
```

**Étapes** :
1. Créer une instance du parser (debug désactivé pour moins de logs)
2. Construire le parser (générer les tables)
3. Parser le code et retourner AST + erreurs

**Utilisée par** : Bouton "Analyse Syntaxique"

---

### 3. **Gestion des fichiers**

#### a) Charger les préférences

```python
def load_settings():
    global last_directory
    config = configparser.ConfigParser()
    if os.path.exists(settings_file):
        config.read(settings_file)
        if 'Settings' in config and 'LastDir' in config['Settings']:
            if os.path.isdir(config['Settings']['LastDir']):
                last_directory = config['Settings']['LastDir']
                print(f"Dossier par défaut chargé : {last_directory}")
```

**Pourquoi ?** Améliorer l'UX : Quand l'utilisateur ouvre un fichier, on le fait dans le dossier où il a travaillé la dernière fois.

**Étapes** :
1. Vérifier si le fichier INI existe
2. Le charger et chercher la section `[Settings]`
3. Extraire la clé `LastDir`
4. Vérifier que le chemin existe toujours (disque externe débranché ?)
5. Mettre à jour la variable globale

#### b) Sauvegarder les préférences

```python
def save_settings(directory_path):
    config = configparser.ConfigParser()
    config['Settings'] = {'LastDir': directory_path}
    try:
        with open(settings_file, 'w') as configfile:
            config.write(configfile)
    except IOError as e:
        print(f"Attention: Impossible de sauvegarder les paramètres : {e}")
```

**Étapes** :
1. Créer un objet ConfigParser
2. Ajouter la section et la clé
3. Écrire dans le fichier INI
4. Gérer les erreurs d'écriture (permission, disque plein, etc.)

#### c) Ouvrir un fichier

```python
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
```

**Étapes** :
1. **Dialog d'ouverture** : `filedialog.askopenfilename()`
   - Commence dans `last_directory`
   - Filtre les fichiers `.pas` par défaut
2. **Si un fichier est choisi** :
   - Sauvegarder le chemin dans `current_file`
   - Lire le contenu
   - Effacer l'éditeur `text_editor.delete(1.0, tk.END)`
   - Insérer le contenu `text_editor.insert(tk.INSERT, content)`
   - Mettre à jour le titre de la fenêtre
   - Sauvegarder le chemin du dossier
3. **Gestion erreur** : Afficher un message si la lecture échoue

#### d) Sauvegarder un fichier

```python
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
```

**Étapes** :
1. Si aucun fichier n'est ouvert, faire "Enregistrer sous"
2. Sinon, extraire le contenu de l'éditeur `text_editor.get(1.0, tk.END)`
3. Écrire dans le fichier
4. Confirmer à l'utilisateur
5. Mettre à jour les préférences

#### e) Enregistrer sous...

```python
def save_file_as():
    f_path = filedialog.asksaveasfilename(
        defaultextension=".pas",
        filetypes=(("Fichiers Pascal", "*.pas"), ("Tous les fichiers", "*.*")),
        title="Sauvegarder le fichier sous..."
    )
    if f_path:
        global current_file
        current_file = f_path
        save_file()
        fenetre.title(f"{title} - {os.path.basename(f_path)}")
        save_settings(os.path.dirname(f_path))
```

**Étapes** :
1. Dialog d'enregistrement avec extension par défaut `.pas`
2. Mettre à jour `current_file`
3. Appeler `save_file()` pour écrire réellement
4. Mettre à jour l'affichage

---

### 4. **Affichage des résultats**

#### a) Analyse lexicale (affichage)

```python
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
```

**Étapes** :
1. Récupérer le code de l'éditeur
2. Appeler le lexer
3. **Si erreurs** :
   - Afficher "Erreurs détectées"
   - Lister les erreurs en rouge
4. **Sinon** :
   - Afficher "Tokens reconnus"
   - Lister les tokens en noir

#### b) Analyse syntaxique (affichage)

```python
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
```

**Logique** :
1. Vérifier **d'abord les erreurs lexicales** (pas de point de passer au parsing si la lexicalisation échoue)
2. **Si lexical OK**, faire le parsing
3. **Affichage cascade** :
   - Erreurs lexicales ? Afficher en rouge
   - Sinon, erreurs syntaxiques ? Afficher en rouge
   - Sinon, AST réussi ? Afficher en noir

**`pprint.pformat()`** : Formater l'AST de manière lisible (indentation, multilignes)

---

### 5. **Construction de l'interface Tkinter**

#### a) Fenêtre principale

```python
fenetre = tk.Tk()
fenetre.title(title)
fenetre.geometry("800x600")
load_settings()
```

**Étapes** :
1. Créer la fenêtre racine
2. Définir le titre
3. Définir la taille (800x600 pixels)
4. Charger les préférences

#### b) Éditeur de texte

```python
label_code = tk.Label(fenetre, text="Éditeur de code Pascal :")
label_code.pack(anchor="w", padx=10, pady=5)

text_editor = scrolledtext.ScrolledText(fenetre, width=100, height=20, font=("Courier", 12))
text_editor.pack(padx=10, pady=5)
```

**Composants** :
- **`Label`** : Étiquette "Éditeur de code Pascal"
- **`ScrolledText`** : Éditeur avec barres de défilement
  - Police Courier (monospace, pour le code)
  - 20 lignes visibles par défaut

#### c) Cadre des boutons

```python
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
```

**Structure** :
- Un `Frame` horizontal pour contenir les boutons
- Chaque bouton a :
  - `text` : Libellé affiché
  - `command` : Fonction appelée au clic
  - `bg="#4CAF50"` : Couleur verte
  - `fg="white"` : Texte blanc
- `pack(side=tk.LEFT)` : Aligner horizontalement

#### d) Zone de résultats

```python
label_output = tk.Label(fenetre, text="Résultats de l'analyse :")
label_output.pack(anchor="w", padx=5)

output_box = scrolledtext.ScrolledText(fenetre, width=100, height=15, font=("Courier", 11), bg="#f0f0f0")
output_box.pack(padx=10, pady=5)
```

**Composants** :
- **`Label`** : Étiquette "Résultats"
- **`ScrolledText`** : Affichage des tokens/AST/erreurs
  - Fond gris clair `#f0f0f0`
  - Police Courier
  - 15 lignes visibles

#### e) Boucle principale

```python
fenetre.mainloop()
```

**Pourquoi ?** Lance la boucle d'événements Tkinter. L'application reste active et attend les interactions utilisateur.

---

## Workflow complet

```
1. Utilisateur ouvre l'application
   ↓
2. Interface charge (fenêtre + composants)
   ↓
3. Utilisateur écrit du code Pascal dans l'éditeur
   ↓
4. Utilisateur clique sur "Analyse Lexicale"
   ↓
5. Lexer tokenise → affiche tokens ou erreurs
   ↓
6. Utilisateur clique sur "Analyse Syntaxique"
   ↓
7. Parser construit AST → affiche AST ou erreurs
   ↓
8. Utilisateur peut sauvegarder avec "Enregistrer" ou "Enregistrer Sous"
```

---

## Avantages de Tkinter pour ce projet

| Aspect | Avantage |
|---|---|
| **Standard Python** | Inclus de base, pas d'installation supplémentaire |
| **Simplicité** | API claire et intuitive |
| **Performance** | Légère, répond instantanément |
| **Cross-platform** | Windows, macOS, Linux |
| **Documentation** | Bien documentée, nombreux exemples |

---

## Résumé

L'interface graphique Tkinter offre une couche conviviale au compilateur. Elle gère :
- L'édition de fichiers Pascal
- L'affichage des résultats d'analyse
- La gestion des erreurs utilisateur
- La persistance des préférences (dossier dernier accès)

C'est la porte d'entrée pour les utilisateurs qui ne veulent pas utiliser le lexer/parser directement en Python.
