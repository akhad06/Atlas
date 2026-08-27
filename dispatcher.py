from input.parser import InputParser
from core.router import ToolRouter


class Dispatcher:

    def __init__(self):
        self.parser = InputParser()
        self.router = ToolRouter()

    def dispatch(self, command: str) -> str:

        parsed = self.parser.parse(command)

        print(f"[Parser] intent={parsed.intent}, target={parsed.target}")

        return self.router.execute(
            parsed.intent,
            parsed.target
        )
