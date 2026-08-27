from input.parser import InputParser
from core.router import ToolRouter
from core.ollama import OllamaBrain
from output.tts import VoiceOutput


class Dispatcher:

    def __init__(self):
        self.parser = InputParser()
        self.router = ToolRouter()
        self.brain = OllamaBrain()
        self.voice = VoiceOutput()

    def dispatch(self, command: str) -> str:

        parsed = self.parser.parse(command)

        print(f"[Parser] intent={parsed.intent}, target={parsed.target}")

        # Fast Path: команда понятна без LLM
        if parsed.intent != "unknown":
            result = self.router.execute(parsed.intent, parsed.target)
        else:
            # Slow Path: Fast Parser не справился — зовём Ollama
            result = self.brain.ask(command)

        self.voice.speak(result)

        return result