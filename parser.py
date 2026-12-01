from lexer import TokenType

class KlyroParserError(Exception):
    pass

class PrintStatement:
    def __init__(self,value):
        self.value = value

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current_token(self):
        return self.tokens[self.position]

    def advance(self):
        self.position += 1

    def expect(self, expected_type):
        token = self.current_token()
        if token.token_type == expected_type:
            self.advance()
            return token
        else:
            raise KlyroParserError(f"Klyro: Parser Error: Expected {expected_type.name}, got {token.token_type.name} at line {token.line}, column {token.column}.")

    def parse_print_statement(self):
        self.expect(TokenType.PRINT)
        value_token = self.expect(TokenType.STRING)
        return PrintStatement(value_token.value)

    def parse(self):
        statements = []
        while self.current_token().token_type != TokenType.EOF:
            if self.current_token().token_type == TokenType.PRINT:
                statement = self.parse_print_statement()
                statements.append(statement)
            else:
                raise KlyroParserError("oh no unrecognised token!!!!!!!!!!!!!!!!!!!!")
        return statements