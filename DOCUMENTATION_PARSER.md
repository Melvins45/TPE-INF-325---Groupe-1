# Analyseur Syntaxique (analyseSyntaxiquePLY.py)

## Vue d'ensemble

L'analyseur syntaxique (parser) est la deuxième étape de la compilation. Il prend la liste de tokens produits par le lexer et vérifie que leur structure respecte la **grammaire du langage Mini-Pascal**. Si c'est valide, il produit un **Arbre Syntaxique Abstrait (AST)**.

### Exemple simplifié :
```
Tokens :             PROGRAM, ID('test'), SEMI, VAR, ID('x'), COLON, INTEGER, ...
Grammaire :          program := PROGRAM ID SEMI block DOT
Résultat valide :    AST = ('program', 'test', {...})
```

---

## Architecture générale

La classe `Parser` utilise **PLY Yacc** (Yet Another Compiler Compiler), qui gère le parsing LALR(1).

---

## Étapes principales

### 1. **Configuration initiale**

```python
class Parser:
    precedence = (
        ('left', 'PLUS', 'MINUS'),
        ('left', 'TIMES', 'DIV'),
    )
    
    start = 'program'
```

**Pourquoi ?**
- **`precedence`** : Définit l'ordre d'évaluation des opérateurs
  - `PLUS` et `MINUS` ont la même priorité, tous deux **left-associative** (évalués de gauche à droite)
  - `TIMES` et `DIV` ont une priorité plus élevée que `PLUS`/`MINUS`
  - **Exemple** : `2 + 3 * 4` → `2 + (3 * 4) = 14`, pas `(2 + 3) * 4 = 20`

- **`start`** : Le symbole de départ de la grammaire (la règle de plus haut niveau)
  - Le parser commence par chercher à reconnaître un `program`

---

### 2. **Initialisation du parser**

```python
def __init__(self, debug=False):
    self.lexer = Lexer()
    self.lexer.build()
    self.tokens = self.lexer.tokens
    self.debug = debug
    self.ast = None
    self.errors = []
```

**Étapes** :
1. **Instancier le lexer** : Le parser a besoin d'accès aux tokens
2. **Construire le lexer** : Générer les règles lexicales
3. **Copier la liste des tokens** : PLY a besoin de connaître tous les types possibles
4. **Initialiser l'AST** : Préparer le stockage du résultat
5. **Initialiser les erreurs** : Liste pour tracker les problèmes

---

### 3. **Construction du parser**

```python
def build(self):
    self.parser = yacc.yacc(module=self, debug=self.debug, start=self.start)
```

**Pourquoi ?** `yacc.yacc()` scanne la classe et génère l'analyseur syntaxique en se basant sur :
- Les règles de production (fonctions `p_*`)
- La table de préséance
- Le symbole de départ

---

### 4. **Analyse du code**

```python
def parse(self, data):
    self.errors = []
    self.ast = self.parser.parse(data, lexer=self.lexer.lexer)
    return self.ast, self.errors
```

**Étapes** :
1. Réinitialiser la liste d'erreurs
2. Donner le code au parser (il tokenise en interne via le lexer)
3. Retourner l'AST généré et les erreurs rencontrées

---

### 5. **Règles de production (Grammaire)**

Les règles de production décrivent comment construire des structures syntaxiques à partir de tokens.

#### a) Programme principal

```python
def p_program(self, p):
    'program : PROGRAM ID SEMI block DOT'
    p[0] = ('program', p[2], p[4])
```

**Grammaire** : `program = PROGRAM ID SEMI block DOT`
- Un programme commence par le mot-clé `PROGRAM`
- Suivi d'un identifiant (nom du programme)
- Un point-virgule
- Un bloc de code
- Terminé par un point

**Construction AST** :
- `p[0]` = le résultat (ce qui sera retourné)
- `p[1]` = `PROGRAM` (non utilisé)
- `p[2]` = `ID` (le nom, stocké dans l'AST)
- `p[3]` = `;` (ignoré)
- `p[4]` = `block` (le contenu)
- `p[5]` = `.` (ignoré)

**Exemple** :
```
Code :    program test; begin x := 1; end.
AST :     ('program', 'test', ('block', ...))
```

#### b) Bloc (avec optionnalité)

```python
def p_block(self, p):
    '''
    block : variable_declaration compound_statement
        | compound_statement
    '''
    if len(p) == 3:
        p[0] = ('block', p[1], p[2])
    else:
        p[0] = ('block', p[1])
```

**Grammaire** : Deux alternatives
1. Un bloc a des déclarations variables **plus** des instructions
2. Un bloc a seulement des instructions (déclarations optionnelles)

**Logique** :
- Si `len(p) == 3` : On a les deux éléments (règle 1)
- Sinon : On n'a que les instructions (règle 2)

#### c) Déclaration de variables

```python
def p_variable_declaration(self, p):
    '''
    variable_declaration : VAR var_list
    '''
    p[0] = ('var_decl', p[2])

def p_var_list(self, p):
    '''
    var_list : ID COLON type SEMI var_list
            | ID COLON type SEMI
    '''
    if len(p) == 6:
        p[0] = [(p[1], p[3])] + p[5]
    else:
        p[0] = [(p[1], p[3])]
```

**Grammaire** : Récursive (pour gérer plusieurs variables)
- `var_list` peut être :
  1. Une variable suivi d'une liste (récursion)
  2. Une variable seule (cas de base)

**Construction AST** : Liste de tuples `[(nom, type), ...]`

**Exemple** :
```
Code :    var x: integer; y: integer;
AST :     ('var_decl', [('x', 'integer'), ('y', 'integer')])
```

#### d) Instructions

```python
def p_statement(self, p):
    '''
    statement : assignment
            | if_statement
            | while_statement
            | compound_statement
    '''
    p[0] = p[1]

def p_assignment(self, p):
    '''
    assignment : ID ASSIGN expression
    '''
    p[0] = ('assign', p[1], p[3])
```

**Grammaire** : Une instruction peut être :
- Une affectation : `x := 10`
- Une condition : `if ... then ...`
- Une boucle : `while ... do ...`
- Un bloc imbriqué : `begin ... end`

**Construction AST pour affectation** :
```
Code :    x := 42
AST :     ('assign', 'x', 42)
```

#### e) Expressions et priorité

```python
def p_expression(self, p):
    '''
    expression : simple_expression
            | simple_expression relop simple_expression
    '''
    if len(p) == 4:
        p[0] = ('relop', p[2], p[1], p[3])
    else:
        p[0] = p[1]

def p_simple_expression(self, p):
    '''
    simple_expression : term
                    | simple_expression addop term
    '''
    if len(p) == 4:
        p[0] = ('binop', p[2], p[1], p[3])
    else:
        p[0] = p[1]

def p_term(self, p):
    '''
    term : factor
        | term mulop factor
    '''
    if len(p) == 4:
        p[0] = ('binop', p[2], p[1], p[3])
    else:
        p[0] = p[1]

def p_factor(self, p):
    '''
    factor : ID
        | NUMBER
        | LPAREN expression RPAREN
    '''
    if len(p) == 2:
        p[0] = p[1] if isinstance(p[1], int) else ('var', p[1])
    else:
        p[0] = p[2]
```

**Hiérarchie de priorité** (du bas au haut niveau) :
1. **`factor`** : Éléments atomiques (variables, nombres, parenthèses)
2. **`term`** : Multiplication / Division
3. **`simple_expression`** : Addition / Soustraction
4. **`expression`** : Comparaison

**Exemple** : `2 + 3 * 4 > 10`
```
Parsing :
  1. Reconnaître 2, 3, 4 comme factors
  2. 3 * 4 → term
  3. 2 + (term) → simple_expression
  4. simple_expression > 10 → expression
  
AST :
  ('relop', '>', ('binop', '+', 2, ('binop', '*', 3, 4)), 10)
```

#### f) Structures de contrôle

```python
def p_if_statement(self, p):
    '''
    if_statement : IF expression THEN statement
                | IF expression THEN statement ELSE statement
    '''
    if len(p) == 5:
        p[0] = ('if', p[2], p[4])
    else:
        p[0] = ('if_else', p[2], p[4], p[6])

def p_while_statement(self, p):
    '''
    while_statement : WHILE expression DO statement
    '''
    p[0] = ('while', p[2], p[4])
```

**If/else** : Deux formes
- Sans else : `if condition then statement`
- Avec else : `if condition then statement else statement`

**While** : Boucle avec condition
- `while condition do statement`

#### g) Cas vides

```python
def p_empty(self, p):
    'empty :'
    pass
```

**Pourquoi ?** Certaines constructions peuvent être vides (utilisé dans `statement_list` pour permettre les listes vides).

---

### 6. **Gestion des erreurs**

```python
def p_error(self, p):
    if p:
        self.errors.append(f"Erreur de syntaxe : token inattendu '{p.type}' (valeur: '{p.value}') ligne {p.lineno}")
    else:
        self.errors.append("Erreur de syntaxe : fin de fichier inattendue (EOF).")
```

**Deux cas** :
1. **`p` existe** : Un token inattendu a été trouvé
   - Extraire son type, sa valeur, et le numéro de ligne
2. **`p` est None** : Fin du fichier atteinte prématurément
   - Quelque chose manque (souvent le point final `.`)

---

## Pourquoi utiliser PLY Yacc ?

| Avantage | Explication |
|----------|------------|
| **Standard académique** | Basé sur yacc (C/Unix), approche éprouvée |
| **Gère la préséance** | Résout automatiquement les ambiguïtés d'opérateurs |
| **LALR(1)** | Parsing robuste et efficace |
| **Récupération erreur** | Peut continuer après une erreur |
| **Automation** | Génère les tables d'analyse automatiquement |

---

## Exemple d'utilisation complet

```python
parser = Parser(debug=False)
parser.build()

code = """
program factorial;
var n: integer;
begin
    n := 5;
    if n > 1 then
        while n > 0 do
        begin
            n := n - 1;
        end;
end.
"""

ast, errors = parser.parse(code)

if not errors:
    import pprint
    pprint.pprint(ast, indent=2)
else:
    for err in errors:
        print(err)
```

**Sortie (AST)** :
```python
('program',
 'factorial',
 ('block',
  ('var_decl', [('n', 'integer')]),
  ('compound_stmt',
   [('assign', 'n', 5),
    ('if_else',
     ('relop', '>', ('var', 'n'), 1),
     ('while', ('relop', '>', ('var', 'n'), 0),
      ('compound_stmt',
       [('assign', 'n', ('binop', '-', ('var', 'n'), 1))])))
    ])))
```

---

## Résumé

Le parser syntaxique transforme une séquence de tokens en arbre syntaxique abstrait (AST) en validant la structure du code selon les règles de grammaire. Il gère la préséance des opérateurs et permet les constructions complexes imbriquées.
