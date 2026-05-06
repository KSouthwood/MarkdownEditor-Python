class Editor:
    formatters: list = ["plain", "bold", "italic", "header", "link", "inline-code",
                        "ordered-list", "unordered-list",
                        "new-line"]
    commands: list = ["!help", "!done"]

    def __init__(self):
        self.text: list = [""]

    def start_editor(self) -> None:
        command: str = ""
        while command != "!done":
            command = self._get_formatter()
            if command == "!help":
                self._print_help()
            elif command != "!done":
                self._do_format(command)
        self._save_file()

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

    def _do_format(self, formatter: str) -> None:
        match formatter:
            case "plain":
                self._plain()
            case "bold":
                self._bold()
            case "italic":
                self._italic()
            case "header":
                self._header()
            case "link":
                self._link()
            case "inline-code":
                self._inline_code()
            case "new-line":
                self._new_line()
            case "ordered-list":
                self._list(lambda n: f"{n}. ")
            case "unordered-list":
                self._list(lambda _: "* ")

        for line in self.text:
            print(line)

    def _get_text(self, prompt: str) -> str:
        return input(prompt + ": ")

    def _plain(self) -> None:
        self.text[-1] += self._get_text("Text")

    def _bold(self) -> None:
        self.text[-1] += "**" + self._get_text("Text") + "**"

    def _italic(self) -> None:
        self.text[-1] += "*" + self._get_text("Text") + "*"

    def _inline_code(self) -> None:
        self.text[-1] += "`" + self._get_text("Text") + "`"

    def _new_line(self) -> None:
        self.text.append("")

    def _header(self) -> None:
        level: int = 0
        while level < 1 or level > 6:
            level = int(self._get_text("Level"))
            if level < 1 or level > 6:
                print("The level should be within the range of 1 to 6")
        text: str = self._get_text("Text")
        if self.text[-1] != "":
            self.text.extend(["#" * level + " " + text, ""])
        else:
            self.text[-1] = "#" * level + " " + text
            self.text.append("")

    def _link(self) -> None:
        label: str = self._get_text("Label")
        url: str = self._get_text("URL")
        self.text[-1] += f"[{label}]({url})"

    def _list(self, list_type) -> None:
        rows: int = 0
        while rows < 1:
            try:
                while (rows := int(self._get_text("Number of rows"))) < 1:
                    raise ValueError
            except ValueError:
                print("The number of rows should be greater than zero")

        if self.text[-1] == "":
            del self.text[-1]
        for row in range(1, rows + 1):
            self.text.append(list_type(row) + self._get_text(f"Row #{row}"))
        self.text.append("")

    def _save_file(self):
        file = open("output.md", "w")
        file.write("\n".join(self.text))
        file.close()


if __name__ == '__main__':
    Editor().start_editor()
