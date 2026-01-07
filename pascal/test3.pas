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
                x := x + 3442;
            end
        else
            y := 0;
    end.

