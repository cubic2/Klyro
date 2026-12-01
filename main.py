import sys
from lexer import Lexer
from parser import Parser

language_name = "Klyro"
extension = "kly"
version = "0.1.0"

if len(sys.argv) > 1 and sys.argv[1].endswith("." + extension):
    print(f"Welcome to {language_name} v{version}")
    file_name = sys.argv[1]
    with open(file_name, "r", encoding="utf-8") as contents:
        source = contents.read()
        lexer = Lexer(source)
        tokens = lexer.tokenize()
        parser = Parser(tokens)
        statements = parser.parse()

        for statement in statements:
            print(statement.value)
else:
    print("Klyro: Error: This is not a valid Klyro file, please provide a valid .kly file.")
    sys.exit()