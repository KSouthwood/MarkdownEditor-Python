class Editor:
    formatters: list = ["plain", "bold", "italic", "header", "link",
                        "inline-code", "ordered-list", "unordered-list", "new-line"]
    commands: list = ["!help", "!done"]

    def __init__(self):
        pass

    def start_editor(self):
        command: str = ""
        while command != "!done":
            command = self._get_formatter()
            if command == "!help":
                self._print_help()

    def _get_formatter(self) -> str:
        command: str = ""
        while command not in self.formatters + self.commands:
            command = input("Choose a formatter: ")
            if command not in self.formatters + self.commands:
                print("Unknown formatting type or command")
        return command

    def _print_help(self) -> None:
        print(f"Available formatters: {' '.join(self.formatters)}")
        print(f"Special commands: {' '.join(self.commands)}")


if __name__ == '__main__':
    Editor().start_editor()
