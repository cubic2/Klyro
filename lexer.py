from enum import Enum, auto

class TokenType(Enum):
    PRINT = auto()
    STRING = auto()
    NUMBER = auto()
    IDENTIFIER = auto()
    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    EQUALS = auto()
    EOF = auto()
    STDOUT = auto()
    ENDL = auto()
    SEMICOLON = auto()
    SHIFT_LEFT = auto()

class Token:
    def __init__(self, token_type, value, line, column):
        self.token_type = token_type
        self.value = value
        self.line = line
        self.column = column

class KlyroLexerError(Exception):
    pass

class Lexer:
    def __init__(self, source):
        self.source = source
        self.position = 0
        self.line = 1
        self.column = 1
        self.token_map = {
            "print": TokenType.PRINT,
            "stdout": TokenType.STDOUT,
            "endl": TokenType.ENDL,
            "+": TokenType.PLUS,
            "-": TokenType.MINUS,
            "*": TokenType.MULTIPLY,
            "/": TokenType.DIVIDE,
            "=": TokenType.EQUALS,
            ";": TokenType.SEMICOLON
        }
    
    def current_char(self):
        if self.position < len(self.source):
            return self.source[self.position]
        else:
            return None

    def advance(self):
        if self.current_char() == '\n':
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        self.position += 1

    def skip_whitespace(self):
        while self.current_char() and self.current_char().isspace():
            self.advance()

    def read_identifier(self):
        identifier = ""
        start_line = self.line
        start_column = self.column
        while self.current_char() and (self.current_char().isalnum() or self.current_char() == '_'):
            identifier += self.current_char()
            self.advance()

        token_type = self.token_map.get(identifier, TokenType.IDENTIFIER)
        token = Token(token_type, identifier, start_line, start_column)
        return token

    def read_number(self):
        number = ""
        start_line = self.line
        start_column = self.column
        while self.current_char() and self.current_char().isdigit():
            number += self.current_char()
            self.advance()

        token = Token(TokenType.NUMBER, int(number), start_line, start_column)
        return token

    def read_string(self):
        string = ""
        start_line = self.line
        start_column = self.column
        self.advance()
        while self.current_char() and self.current_char() != '"':
            string += self.current_char()
            self.advance()
        if self.current_char() == None:
            raise KlyroLexerError(
                f"Klyro: Unterminated string at line {self.line}, column {self.column}"
            )
        self.advance()
        token = Token(TokenType.STRING, string, start_line, start_column)
        return token

    def get_next_token(self):
        self.skip_whitespace()
        current_char = self.current_char()
        if current_char == '"':
            return self.read_string()
        elif current_char and current_char.isdigit():
            return self.read_number()
        elif current_char and (current_char.isalpha() or current_char == '_'):
            return self.read_identifier()
        elif current_char == "<":
            start_line = self.line
            start_column = self.column
            self.advance()
            if self.current_char() == "<":
                token = Token(TokenType.SHIFT_LEFT, "<<", start_line, start_column)
                self.advance()
                return token
            else:
                raise KlyroLexerError(
                    f"Klyro: Expected '<<' at line {start_line}, column {start_column}"
                )
        elif current_char in self.token_map:
            token_type = self.token_map[current_char]
            token = Token(token_type, current_char, self.line, self.column)
            self.advance()
            return token
        elif current_char is None:
            return Token(TokenType.EOF, None, self.line, self.column)
        else:
            raise KlyroLexerError(f"Klyro: Error: Unexpected character '{current_char}' at line {self.line}, column {self.column}")

    def tokenize(self):
        tokens = []
        token = self.get_next_token()
        while token.token_type != TokenType.EOF:
            tokens.append(token)
            token = self.get_next_token()

        tokens.append(token)
        return tokens


        