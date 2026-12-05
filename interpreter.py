from parser import PrintStatement, StdoutStatement

class KlyroRuntimeError(Exception):
    pass

class Interpreter:
    def __init__(self):
        pass

    def interpret(self, statements):
        for statement in statements:
            if isinstance(statement, PrintStatement):
                self.execute_print_statement(statement)
            elif isinstance(statement, StdoutStatement):
                self.execute_stdout_statement(statement)
            else:
                raise KlyroRuntimeError("Klyro: Runtime Error: Unknown statement.")

    def execute_print_statement(self, statement):
        print(statement.value)

    def execute_stdout_statement(self, statement):
        finalStatement = "".join(statement.values) + "\n"
        print(finalStatement, end="")