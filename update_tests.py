import sys
import os

filename = r"g:\3D_Objects\Python_Works\TPE INF 325 - Groupe 1\tests\test_analyse_syntaxique.py"

new_content = """import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from analyseSyntaxiquePLY import Parser

def test_simple_program():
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

def test_if_else_valid():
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

def test_while_loop_valid():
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

def test_missing_semicolon_invalid():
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

def test_invalid_assignment_invalid():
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

def test_unclosed_block_invalid():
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
    test_simple_program()
    test_if_else_valid()
    test_while_loop_valid()
    test_missing_semicolon_invalid()
    test_invalid_assignment_invalid()
    test_unclosed_block_invalid()
    print("Tous les tests (3 valides, 3 invalides) sont passés avec succès.")
"""

with open(filename, "w", encoding="utf-8") as f:
    f.write(new_content)
