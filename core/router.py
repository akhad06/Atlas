from agents.linux_agent import LinuxAgent
from agents.files_agent import FilesAgent
from core.permissions import PermissionManager


class ToolRouter:

    def __init__(self):
        self.tools = {
            "linux": LinuxAgent(),   # было: LinuxAgent (класс, не экземпляр) — баг
            "files": FilesAgent(),
        }

        self.permissions = PermissionManager()

    def execute(
        self,
        intent: str,
        target: str | None = None
    ) -> str:

        permission = self.permissions.check(intent)

        if permission == "blocked":
            return "⛔ Это действие заблокировано."

        if permission == "confirm":
            if not self.permissions.ask(intent):
                return "❌ Действие отменено."

        if intent == "open_application":
            return self.tools["linux"].open_application(target)

        if intent == "create_folder":
            return self.tools["files"].create_folder(target)

        if intent == "read_file":
            return self.tools["files"].read_file(target)

        return f"Инструмент для '{intent}' пока не подключён."