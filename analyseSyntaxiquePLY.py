import ply.yacc as yacc
from analyseLexicalePLY import Lexer

class Parser:

    precedence = (
        ('left', 'PLUS', 'MINUS'),
        ('left', 'TIMES', 'DIV'),
    )

    start = 'program'

    def __init__(self, debug = False):
        self.lexer = Lexer()
        self.lexer.build()
        self.tokens = self.lexer.tokens
        self.debug = debug
        self.ast = None
        self.errors = []

    def build(self) :
        self.parser = yacc.yacc(module=self, debug=self.debug, start=self.start)

    def parse(self, data):
        self.errors = []
        self.ast = self.parser.parse(data, lexer=self.lexer.lexer)
        return self.ast, self.errors

    def p_program(self, p):
        'program : PROGRAM ID SEMI block DOT'
        p[0] = ('program', p[2], p[4])

    def p_block(self, p):
        '''
        block : variable_declaration compound_statement
            | compound_statement
        '''
        if len(p) == 3:
            p[0] = ('block', p[1], p[2])
        else:
            p[0] = ('block', p[1])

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

    def p_type(self, p):
        '''
        type : INTEGER
        '''
        p[0] = p[1]

    def p_compound_statement(self, p):
        '''
        compound_statement : BEGIN statement_list END
        '''
        p[0] = ('compound_stmt', p[2])

    def p_statement_list(self, p):
        '''
        statement_list : statement SEMI statement_list
                    | statement
                    | empty
        '''
        if len(p) == 4:
            p[0] = [p[1]] + p[3]
        elif len(p) == 2:
            if p[1] is None:
                p[0] = []
            else:
                p[0] = [p[1]]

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

    def p_expression(self, p):
        '''
        expression : simple_expression
                | simple_expression relop simple_expression
        '''
        if len(p) == 4:
            p[0] = ('relop', p[2], p[1], p[3])
        else:
            p[0] = p[1]

    def p_relop(self, p):
        '''
        relop : EQUAL
            | NEQ
            | LT
            | LE
            | GT
            | GE
        '''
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

    def p_addop(self, p):
        '''
        addop : PLUS
            | MINUS
        '''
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

    def p_mulop(self, p):
        '''
        mulop : TIMES
            | DIV
        '''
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

    def p_empty(self, p):
        'empty :'
        pass

    def p_error(self, p):
        if p:
            self.errors.append(f"Erreur de syntaxe : token inattendu '{p.type}' (valeur: '{p.value}') ligne {p.lineno}")
        else:
            self.errors.append("Erreur de syntaxe : fin de fichier inattendue (EOF).")

if __name__ == '__main__':
    parser_instance = Parser(debug=False)
    parser_instance.build()

    program_test = """
    program test_parser;
    var
        x: integer;
        y: integer;
    begin
        x := 10;
        y := x * (2 + 3);
        if y > 50 then
            while x < y do
            begin
                x := x + 1;
            end
        else
            y := 0;
    end.
    """

    print("--- Démarrage de l'analyse ---")
    result_ast = parser_instance.parse(program_test)

    if result_ast:
        print("\nAnalyse réussie ! Arbre syntaxique abstrait (AST) généré :")
        import pprint
        pprint.pprint(result_ast, indent=4)
    else:
        print("\nL'analyse a échoué ou a retourné un AST vide.")
    print("\n--- Fin de l'analyse ---")

    print("\n--- Test avec une erreur (manque le '.') ---")
    program_error = "program error_test; begin end"
    parser_instance.parse(program_error)