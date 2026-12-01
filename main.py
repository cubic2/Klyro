import os
import sys
from lexer import Lexer

source = "hello\nworld"
lexer = Lexer(source)

for _ in range(6):
    lexer.advance()

print(lexer.current_char())
print(lexer.line, lexer.column)

# language_name = "Klyro"
#extension = "kly"
#version = "0.1.0"

#if len(sys.argv) > 1 and sys.argv[1].endswith("." + extension):
#    print(f"Welcome to {language_name} v{version}")
#    file_name = sys.argv[1]
#    with open(file_name, "r") as contents:
#        print(contents.read())
#else:
#    print("Klyro: Error: This is not a valid Klyro file, please provide a valid .kly file.")
#    sys.exit()