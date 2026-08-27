class PermissionManager:

    SAFE_ACTIONS = {
    "open_application",
    "open_url",
    "open_folder",
    "search",
    "read_file",
    "create_folder",
}

    CONFIRM_ACTIONS = {
        "write_file",
        "create_file",
        "delete_file",
        "send_message",
        "system_change",
    }

    BLOCKED_ACTIONS = {
        "sudo",
        "format_disk",
        "delete_system",
    }

    def check(self, action: str) -> str:

        if action in self.BLOCKED_ACTIONS:
            return "blocked"

        if action in self.CONFIRM_ACTIONS:
            return "confirm"

        if action in self.SAFE_ACTIONS:
            return "allowed"

        return "confirm"

    def ask(self, action: str) -> bool:

        print()
        print("⚠ Требуется подтверждение")
        print(f"Действие: {action}")
        answer = input("Разрешить? [y/N]: ")

        return answer.lower().strip() == "y"
