import ollama
import config


class OllamaBrain:
    """
    Обёртка над Ollama.

    Используется ТОЛЬКО когда Fast Parser не смог разобрать команду
    (intent == "unknown"). Простые команды ("открой firefox" и т.п.)
    сюда не попадают — это и есть Fast Path из архитектуры Atlas.
    """

    def __init__(
        self,
        model: str = config.OLLAMA_MODEL,
        host: str = config.OLLAMA_HOST,
    ):
        self.model = model
        self.client = ollama.Client(host=host)

    def ask(self, text: str) -> str:
        try:
            response = self.client.chat(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Ты — Atlas, локальный голосовой ассистент "
                            "пользователя на Ubuntu. Отвечай кратко и по "
                            "делу, на русском языке, без длинных вступлений "
                            "и без markdown — твой ответ может быть озвучен "
                            "вслух."
                        ),
                    },
                    {"role": "user", "content": text},
                ],
                think=config.OLLAMA_THINK,
                options={
                    "num_predict": config.OLLAMA_NUM_PREDICT,
                    "num_ctx": config.OLLAMA_NUM_CTX,
                    "temperature": config.OLLAMA_TEMPERATURE,
                },
                keep_alive=config.OLLAMA_KEEP_ALIVE,
            )
            return response["message"]["content"].strip()

        except Exception as exc:
            return f"⚠ Ollama недоступна: {exc}"