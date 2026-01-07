import ply.lex as lex

class Lexer:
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

    tokens = [
        'ID', 'NUMBER',
        'PLUS', 'MINUS', 'TIMES', 'DIV',
        'EQUAL', 'NEQ', 'LT', 'LE', 'GT', 'GE',
        'ASSIGN',
        'SEMI', 'COLON', 'COMMA', 'DOT', 'LPAREN', 'RPAREN'
    ] + list(reserved.values())

    errors = []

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

    def t_ID(self, t):
        r'[a-zA-Z][a-zA-Z0-9_]*'
        t.type = self.reserved.get(t.value, 'ID')
        return t

    def t_NUMBER(self, t):
        r'\d+'
        t.value = int(t.value)
        return t

    def t_newline(self, t):
        r'\n+'
        t.lexer.lineno += len(t.value)

    def t_error(self, t):
        self.errors.append(f"Caractère illégal à la ligne {t.lineno} : '{t.value[0]}'")
        t.lexer.skip(1)

    def build(self, **kwargs):
        self.lexer = lex.lex(module=self, **kwargs)

    def tokenize(self, data):
        self.errors = []
        self.lexer.input(data)
        return list(self.lexer), self.errors
