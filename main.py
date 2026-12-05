import sys
from lexer import Lexer, KlyroLexerError
from parser import Parser, KlyroParserError
from interpreter import Interpreter, KlyroRuntimeError

language_name = "Klyro"
extension = "kly"
version = "0.1.0"

if len(sys.argv) > 1 and sys.argv[1].endswith("." + extension):
    print(f"Welcome to {language_name} v{version}")
    file_name = sys.argv[1]
    with open(file_name, "r", encoding="utf-8") as contents:
        source = contents.read()
        try:
            lexer = Lexer(source)
            tokens = lexer.tokenize()
            #for token in tokens:
                #print(token.token_type, repr(token.value))
            parser = Parser(tokens)
            statements = parser.parse()
            interpreter = Interpreter()
            interpreter.interpret(statements)
        except (KlyroParserError, KlyroLexerError, KlyroRuntimeError) as error:
            print(error)
else:
    print("Klyro: Error: This is not a valid Klyro file, please provide a valid .kly file.")
    sys.exit()