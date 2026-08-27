import subprocess


class LinuxAgent:

    APPLICATIONS = {
        "firefox": ["firefox"],
        "telegram": ["telegram-desktop"],
        "obsidian": ["obsidian"],
        "terminal": ["ptyxis"],
	"brave":    ["brave"],
    }

    @classmethod
    def open_application(cls, name: str) -> str:
        name = name.lower().strip()

        if name not in cls.APPLICATIONS:
            return f"Не знаю приложение: {name}"

        try:
            subprocess.Popen(
                cls.APPLICATIONS[name],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

            return f"{name.capitalize()} открыт"

        except FileNotFoundError:
            return f"Приложение '{name}' не найдено в системе"

        except Exception as e:
            return f"Ошибка запуска {name}: {e}"

    @staticmethod
    def open_url(url: str) -> str:
        try:
            subprocess.Popen(
                ["xdg-open", url],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

            return f"Открываю {url}"

        except Exception as e:
            return f"Ошибка: {e}"

    @staticmethod
    def open_folder(path: str) -> str:
        try:
            subprocess.Popen(
                ["xdg-open", path],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

            return f"Открываю {path}"

        except Exception as e:
            return f"Ошибка: {e}"
