from lexer import TokenType

class KlyroParserError(Exception):
    pass

class PrintStatement:
    def __init__(self,value):
        self.value = value

class StdoutStatement:
    def __init__(self,values):
        self.values = values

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

    def parse_stdout_statement(self):
        self.expect(TokenType.STDOUT)
        self.expect(TokenType.SHIFT_LEFT)
        values = []
        values.append(self.expect(TokenType.STRING).value)
        while self.current_token().token_type == TokenType.SHIFT_LEFT:
            self.expect(TokenType.SHIFT_LEFT)
            if self.current_token().token_type == TokenType.ENDL:
                break
            if self.current_token().token_type == TokenType.STRING:
                values.append(self.expect(TokenType.STRING).value)
        self.expect(TokenType.ENDL)
        self.expect(TokenType.SEMICOLON)

        return StdoutStatement(values)

    def parse(self):
        statements = []
        while self.current_token().token_type != TokenType.EOF:
            if self.current_token().token_type == TokenType.PRINT:
                statement = self.parse_print_statement()
                statements.append(statement)
            elif self.current_token().token_type == TokenType.STDOUT:
                statement = self.parse_stdout_statement()
                statements.append(statement)
            else:
                raise KlyroParserError("oh no unrecognised token!!!!!!!!!!!!!!!!!!!!")
        return statements