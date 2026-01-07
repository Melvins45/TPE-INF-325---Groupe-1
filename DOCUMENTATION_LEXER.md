# Analyseur Lexical (analyseLexicalePLY.py)

## Vue d'ensemble

L'analyseur lexical est la première étape de la compilation. Son rôle est de transformer un flux de caractères (le code source en Mini-Pascal) en une suite de **tokens** (unités lexicales significatives).

### Exemple simplifié :
```
Code source :        x := 42
Tokens générés :     ID('x'), ASSIGN(':='), NUMBER(42)
```

---

## Structure générale

La classe `Lexer` encapsule toute la logique d'analyse lexicale. Elle utilise la bibliothèque **PLY (Python Lex-Yacc)** pour faciliter cette tâche.

---

## Étapes principales

### 1. **Définition des mots réservés**

```python
reserved = {
    'program': 'PROGRAM',
    'var': 'VAR',
    'integer': 'INTEGER',
    'begin': 'BEGIN',
    'end': 'END',
    'if': 'IF',
    'then': 'THEN',
    'else': 'ELSE',
    'while': 'WHILE',
    'do': 'DO',
}
```

**Pourquoi ?** Ces mots ont une signification spéciale en Mini-Pascal. Quand le lexer rencontre `program`, il doit générer un token `PROGRAM` (pas un simple identifiant `ID`).

**Comment ça marche** : Le dictionnaire mappe les chaînes réservées à leurs tokens. Lors de la tokenisation, si un mot correspond à une clé, on retourne le token associé.

---

### 2. **Liste des tokens non réservés**

```python
tokens = [
    'ID', 'NUMBER',
    'PLUS', 'MINUS', 'TIMES', 'DIV',
    'EQUAL', 'NEQ', 'LT', 'LE', 'GT', 'GE',
    'ASSIGN',
    'SEMI', 'COLON', 'COMMA', 'DOT', 'LPAREN', 'RPAREN'
] + list(reserved.values())
```

**Pourquoi ?** PLY a besoin de connaître la liste complète des tokens qu'il peut rencontrer. Cette liste inclut :
- Les identificateurs et nombres
- Les opérateurs arithmétiques (`+`, `-`, `*`, `/`)
- Les opérateurs de comparaison (`=`, `<>`, `<`, `<=`, `>`, `>=`)
- L'affectation (`:=`)
- Les séparateurs (`;`, `:`, `,`, `.`, `(`, `)`)
- Tous les mots réservés

---

### 3. **Règles de reconnaissance simples (expressions régulières)**

```python
t_PLUS    = r'\+'
t_MINUS   = r'-'
t_TIMES   = r'\*'
t_DIV     = r'/'
t_EQUAL   = r'='
t_NEQ     = r'<>'
t_LT      = r'<'
t_LE      = r'<='
t_GT      = r'>'
t_GE      = r'>='
t_ASSIGN  = r':='
t_SEMI    = r';'
t_COLON   = r':'
t_COMMA   = r','
t_DOT     = r'\.'
t_LPAREN  = r'\('
t_RPAREN  = r'\)'
t_ignore = ' \t\r'
```

**Pourquoi des expressions régulières ?** Elles permettent de définir les motifs que le lexer doit reconnaître. Par exemple :
- `r'\+'` reconnaît le caractère `+` (le `\` échappe le `+` car c'est un caractère spécial regex)
- `r'\.'` reconnaît un point littéral `.`
- `t_ignore = ' \t\r'` dit au lexer d'ignorer les espaces, tabulations, et retours à la ligne (sauf les sauts de ligne `\n`)

---

### 4. **Règles complexes (fonctions)**

#### a) Reconnaissance des identifiants et mots réservés

```python
def t_ID(self, t):
    r'[a-zA-Z][a-zA-Z0-9_]*'
    t.type = self.reserved.get(t.value, 'ID')
    return t
```

**Étapes** :
1. **Regex** `[a-zA-Z][a-zA-Z0-9_]*` : 
   - Commence par une lettre `[a-zA-Z]`
   - Suivi de zéro ou plus lettres, chiffres ou underscores `[a-zA-Z0-9_]*`
2. **Vérification réservée** : `self.reserved.get(t.value, 'ID')`
   - Si la valeur est dans le dictionnaire `reserved`, on change son type (ex: `'program'` → `'PROGRAM'`)
   - Sinon, c'est un identifiant normal (`'ID'`)
3. **Retour** : Le token avec son type ajusté

**Exemple** :
```
Code : program test; var
Tokens :
  - 'program' → Type PROGRAM (trouvé dans reserved)
  - 'test' → Type ID (non réservé)
  - 'var' → Type VAR (trouvé dans reserved)
```

#### b) Reconnaissance des nombres

```python
def t_NUMBER(self, t):
    r'\d+'
    t.value = int(t.value)
    return t
```

**Étapes** :
1. **Regex** `\d+` : Un ou plusieurs chiffres
2. **Conversion** : Convertir la chaîne en entier Python
3. **Retour** : Le token contient maintenant une valeur numérique

**Exemple** :
```
Code : x := 42
Token NUMBER : valeur = 42 (int)
```

#### c) Gestion des sauts de ligne

```python
def t_newline(self, t):
    r'\n+'
    t.lexer.lineno += len(t.value)
```

**Pourquoi ?** PLY compte automatiquement le numéro de ligne pour les messages d'erreur. Cette fonction incrémente le compteur à chaque nouvelle ligne rencontrée.

#### d) Gestion des erreurs

```python
def t_error(self, t):
    self.errors.append(f"Caractère illégal à la ligne {t.lineno} : '{t.value[0]}'")
    t.lexer.skip(1)
```

**Étapes** :
1. **Détection** : Un caractère non reconnu est trouvé
2. **Enregistrement** : Ajouter un message d'erreur à la liste
3. **Récupération** : Sauter le caractère problématique et continuer

**Exemple** :
```
Code : x := £42;
Erreur : Caractère illégal à la ligne 1 : '£'
```

---

### 5. **Création et utilisation du lexer**

```python
def build(self, **kwargs):
    self.lexer = lex.lex(module=self, **kwargs)
```

**Pourquoi ?** `lex.lex()` de PLY scanne la classe et génère l'analyseur lexical basé sur toutes les règles définies.

```python
def tokenize(self, data):
    self.errors = []
    self.lexer.input(data)
    return list(self.lexer), self.errors
```

**Étapes** :
1. Réinitialiser la liste d'erreurs
2. Donner le code source au lexer : `self.lexer.input(data)`
3. Convertir tous les tokens générés en liste
4. Retourner les tokens et les erreurs

---

## Pourquoi utiliser PLY ?

| Avantage | Explication |
|----------|------------|
| **Bibliothèque standard** | PLY est basée sur les outils classiques lex/yacc (C/Unix) |
| **Automatisation** | Pas besoin d'écrire les automates complexes manuellement |
| **Flexibilité** | Supporté les actions personnalisées en Python |
| **Debugging** | Messages d'erreur clairs et numéros de ligne |
| **Éprouvé** | Largement utilisé dans les projets académiques et industriels |

---

## Exemple d'utilisation

```python
lexer = Lexer()
lexer.build()

code = """
program test;
var x: integer;
begin
    x := 42;
end.
"""

tokens, errors = lexer.tokenize(code)

for tok in tokens:
    print(f"Type: {tok.type}, Valeur: {tok.value}, Ligne: {tok.lineno}")
```

**Sortie** :
```
Type: PROGRAM, Valeur: program, Ligne: 1
Type: ID, Valeur: test, Ligne: 1
Type: SEMI, Valeur: ;, Ligne: 1
Type: VAR, Valeur: var, Ligne: 2
...
```

---

## Résumé

L'analyseur lexical PLY transforme du texte brut en tokens structurés, en appliquant des règles régulières et contextuelles. C'est la fondation sur laquelle repose le parser syntaxique.
