from pathlib import Path


class FilesAgent:

    def __init__(self):
        self.base_dir = Path.home() / "Atlas" / "data"

        self.base_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    def create_folder(self, name: str) -> str:
        folder = self.base_dir / name

        folder.mkdir(
            parents=True,
            exist_ok=True
        )

        return f"Папка создана: {folder}"

    def write_file(self, name: str, content: str) -> str:
        file_path = self.base_dir / name

        file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        file_path.write_text(
            content,
            encoding="utf-8"
        )

        return f"Файл сохранён: {file_path}"

    def read_file(self, name: str) -> str:
        file_path = self.base_dir / name

        if not file_path.exists():
            return f"Файл не найден: {file_path}"

        return file_path.read_text(
            encoding="utf-8"
        )

    def list_files(self, folder: str = "") -> list[str]:
        directory = self.base_dir / folder

        if not directory.exists():
            return []

        return [
            str(path.relative_to(self.base_dir))
            for path in directory.rglob("*")
            if path.is_file()
        ]
