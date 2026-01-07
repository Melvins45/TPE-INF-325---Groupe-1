import os

# Content for test_analyse_syntaxique.py
syntax_content = """import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from analyseSyntaxiquePLY import Parser

def test_syntax_valid_sample_1():
    code = \"\"\"
    program test;
    var x: integer;
    begin
        x := 42;
    end.
    \"\"\"
    parser = Parser()
    parser.build()
    result, errors = parser.parse(code)
    assert errors == []
    assert result[0] == "program"

def test_syntax_valid_sample_2():
    code = \"\"\"
    program ifelse;
    var a: integer;
    begin
        a := 10;
        if a > 5 then
            a := a - 1
        else
            a := 0;
    end.
    \"\"\"
    parser = Parser()
    parser.build()
    result, errors = parser.parse(code)
    assert errors == []
    assert result is not None

def test_syntax_valid_sample_3():
    code = \"\"\"
    program looptest;
    var i: integer;
    begin
        i := 0;
        while i < 10 do
        begin
            i := i + 1;
        end;
    end.
    \"\"\"
    parser = Parser()
    parser.build()
    result, errors = parser.parse(code)
    assert errors == []
    assert result is not None

def test_syntax_invalid_sample_1():
    code = \"\"\"
    program error1;
    var x: integer
    begin
        x := 1;
    end.
    \"\"\"
    parser = Parser()
    parser.build()
    result, errors = parser.parse(code)
    assert len(errors) > 0

def test_syntax_invalid_sample_2():
    code = \"\"\"
    program error2;
    var y: integer;
    begin
        y = 10;
    end.
    \"\"\"
    parser = Parser()
    parser.build()
    result, errors = parser.parse(code)
    assert len(errors) > 0

def test_syntax_invalid_sample_3():
    code = \"\"\"
    program error3;
    begin
        x := 1;
    \"\"\"
    parser = Parser()
    parser.build()
    result, errors = parser.parse(code)
    assert len(errors) > 0

if __name__ == "__main__":
    test_syntax_valid_sample_1()
    test_syntax_valid_sample_2()
    test_syntax_valid_sample_3()
    test_syntax_invalid_sample_1()
    test_syntax_invalid_sample_2()
    test_syntax_invalid_sample_3()
    print("Tous les tests syntaxiques (3 valides, 3 invalides) sont passés avec succès.")
"""

# Content for test_analyse_lexicale.py
lexical_content = """import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from analyseLexicalePLY import Lexer

def test_tokenization_valid_sample_1():
    code = \"\"\"
    program test;
    var x: integer;
    begin
        x := 42;
    end.
    \"\"\"

    lexer = Lexer()
    lexer.build()
    tokens, err = lexer.tokenize(code)

    expected_types = [
        'PROGRAM', 'ID', 'SEMI',
        'VAR', 'ID', 'COLON', 'INTEGER', 'SEMI',
        'BEGIN',
        'ID', 'ASSIGN', 'NUMBER', 'SEMI',
        'END', 'DOT'
    ]

    actual_types = [token.type for token in tokens]

    assert actual_types == expected_types

def test_tokenization_valid_sample_2():
    code = \"\"\"
    program begin test;
        x := 42;
    end.
    \"\"\"

    lexer = Lexer()
    lexer.build()
    tokens, err = lexer.tokenize(code)

    expected_types = [
        'PROGRAM', 'BEGIN', 'ID', 'SEMI',
        'ID', 'ASSIGN', 'NUMBER', 'SEMI',
        'END', 'DOT'
    ]

    actual_types = [token.type for token in tokens]

    assert actual_types == expected_types

def test_tokenization_valid_sample_3():
    code = \"\"\"
    program test;
    fg / frt
    \"\"\"

    lexer = Lexer()
    lexer.build()
    tokens, err = lexer.tokenize(code)

    expected_types = [
        'PROGRAM', 'ID', 'SEMI',
        'ID', 'DIV', 'ID'
    ]

    actual_types = [token.type for token in tokens]

    assert actual_types == expected_types

def test_tokenization_invalid_sample_1():
    code = \"\"\"
    program test;
    var £x: integer;
    begin
        x := 42;
    end.
    \"\"\"

    lexer = Lexer()
    lexer.build()
    tokens, err = lexer.tokenize(code)
    
    assert len(err) > 0

def test_tokenization_invalid_sample_2():
    code = \"\"\"
    p*µrogram test;
    var x: integer;
    begin
        x := 42;
    end.
    \"\"\"

    lexer = Lexer()
    lexer.build()
    tokens, err = lexer.tokenize(code)
    
    assert len(err) > 0

def test_tokenization_invalid_sample_3():
    code = \"\"\"
    $£
    \"\"\"

    lexer = Lexer()
    lexer.build()
    tokens, err = lexer.tokenize(code)
    
    assert len(err) > 0

if __name__ == "__main__":
    test_tokenization_valid_sample_1()
    test_tokenization_valid_sample_2()
    test_tokenization_valid_sample_3()
    test_tokenization_invalid_sample_1()
    test_tokenization_invalid_sample_2()
    test_tokenization_invalid_sample_3()
    print("Tous les tests lexicaux (3 valides, 3 invalides) sont passés avec succès.")
"""

# Write files
base_path = r"g:\3D_Objects\Python_Works\TPE INF 325 - Groupe 1\tests"

with open(os.path.join(base_path, "test_analyse_syntaxique.py"), "w", encoding="utf-8") as f:
    f.write(syntax_content)

with open(os.path.join(base_path, "test_analyse_lexicale.py"), "w", encoding="utf-8") as f:
    f.write(lexical_content)

print("Updated matching files.")
