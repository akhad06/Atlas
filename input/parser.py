import re


class ParsedCommand:

    def __init__(self, intent: str, target: str | None = None):
        self.intent = intent
        self.target = target

    def __repr__(self):
        return (
            f"ParsedCommand("
            f"intent={self.intent!r}, "
            f"target={self.target!r})"
        )


class InputParser:

    OPEN_WORDS = (
        "открой",
        "открыть",
        "запусти",
        "запустить",
        "включи",
        "включить",
    )

    APPLICATION_ALIASES = {
        "firefox": "firefox",
        "фаерфокс": "firefox",
        "brave": "brave",
        "браве": "brave",
        "telegram": "telegram",
        "телеграм": "telegram",
        "obsidian": "obsidian",
        "обсидиан": "obsidian",
        "terminal": "terminal",
        "терминал": "terminal",
    }

    def parse(self, text: str) -> ParsedCommand:

        text = text.lower().strip()

        text = re.sub(r"[?!.,]+$", "", text)

        # Открытие приложения
        for word in self.OPEN_WORDS:

            if text.startswith(word + " "):

                target = text[len(word):].strip()

                target = re.sub(
                    r"^(мне|пожалуйста|можешь|можете)\s+",
                    "",
                    target
                )

                if target in self.APPLICATION_ALIASES:

                    return ParsedCommand(
                        "open_application",
                        self.APPLICATION_ALIASES[target]
                    )

        # Чтение файла
        if text.startswith("прочитай файл "):

            target = text[len("прочитай файл "):].strip()

            return ParsedCommand(
                "read_file",
                target
            )

        # Создание папки
        if text.startswith("создай папку "):

            target = text[len("создай папку "):].strip()

            return ParsedCommand(
                "create_folder",
                target
            )

        # Неизвестная команда
        return ParsedCommand(
            "unknown",
            text
        )
PYimport re


class ParsedCommand:

    def __init__(self, intent: str, target: str | None = None):
        self.intent = intent
        self.target = target

    def __repr__(self):
        return (
            f"ParsedCommand("
            f"intent={self.intent!r}, "
            f"target={self.target!r})"
        )


class InputParser:

    OPEN_WORDS = (
        "открой",
        "открыть",
        "запусти",
        "запустить",
cat > ~/Atlas/input/parser.py <<'PY'
import re


class ParsedCommand:

    def __init__(self, intent: str, target: str | None = None):
        self.intent = intent
        self.target = target

    def __repr__(self):
        return (
            f"ParsedCommand("
            f"intent={self.intent!r}, "
            f"target={self.target!r})"
        )


class InputParser:

    OPEN_WORDS = (
        "открой",
        "открыть",
        "запусти",
        "запустить",
        "включи",
        "включить",
    )

    APPLICATION_ALIASES = {
        "firefox": "firefox",
        "фаерфокс": "firefox",
        "brave": "brave",
        "браве": "brave",
        "telegram": "telegram",
        "телеграм": "telegram",
        "obsidian": "obsidian",
        "обсидиан": "obsidian",
        "terminal": "terminal",
        "терминал": "terminal",
    }

    def parse(self, text: str) -> ParsedCommand:

        text = text.lower().strip()

        text = re.sub(r"[?!.,]+$", "", text)

        # Открытие приложения
        for word in self.OPEN_WORDS:

            if text.startswith(word + " "):

                target = text[len(word):].strip()

                target = re.sub(
                    r"^(мне|пожалуйста|можешь|можете)\s+",
                    "",
                    target
                )

                if target in self.APPLICATION_ALIASES:

                    return ParsedCommand(
                        "open_application",
                        self.APPLICATION_ALIASES[target]
                    )

        # Чтение файла
        if text.startswith("прочитай файл "):

            target = text[len("прочитай файл "):].strip()

            return ParsedCommand(
                "read_file",
                target
            )

        # Создание папки
        if text.startswith("создай папку "):

            target = text[len("создай папку "):].strip()

            return ParsedCommand(
                "create_folder",
                target
            )

        # Неизвестная команда
        return ParsedCommand(
            "unknown",
            text
        )
        "включи",
        "включить",
    )

    APPLICATION_ALIASES = {
        "firefox": "firefox",
        "фаерфокс": "firefox",
        "brave": "brave",
        "браве": "brave",
        "telegram": "telegram",
        "телеграм": "telegram",
        "obsidian": "obsidian",
        "обсидиан": "obsidian",
        "terminal": "terminal",
        "терминал": "terminal",
    }

    def parse(self, text: str) -> ParsedCommand:

        text = text.lower().strip()

        text = re.sub(r"[?!.,]+$", "", text)

        # Открытие приложения
        for word in self.OPEN_WORDS:

            if text.startswith(word + " "):

                target = text[len(word):].strip()

                target = re.sub(
                    r"^(мне|пожалуйста|можешь|можете)\s+",
                    "",
                    target
                )

                if target in self.APPLICATION_ALIASES:

                    return ParsedCommand(
                        "open_application",
                        self.APPLICATION_ALIASES[target]
                    )

        # Чтение файла
        if text.startswith("прочитай файл "):

            target = text[len("прочитай файл "):].strip()

            return ParsedCommand(
                "read_file",
                target
            )

        # Создание папки
        if text.startswith("создай папку "):

            target = text[len("создай папку "):].strip()

            return ParsedCommand(
                "create_folder",
                target
            )

        # Неизвестная команда
        return ParsedCommand(
            "unknown",
            text
        )
