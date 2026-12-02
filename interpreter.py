from parser import PrintStatement

class Interpreter:
    def __init__(self):
        pass

    def interpret(self, statements):
        for statement in statements:
            if isinstance(statement, PrintStatement):
                self.execute_print_statement(statement)

    def execute_print_statement(self, statement):
        print(statement.value)