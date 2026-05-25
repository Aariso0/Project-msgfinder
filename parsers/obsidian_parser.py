"""Obsidian Markdown note reader."""

from pathlib import Path

from parsers.base_parser import BaseParser, ParsedMessage


class ObsidianParser(BaseParser):
    """Read Markdown files as local knowledge messages."""

    def parse(self, path: str) -> list[ParsedMessage]:
        root = Path(path)
        files = [root] if root.is_file() else sorted(root.rglob("*.md"))
        messages: list[ParsedMessage] = []
        for note in files:
            messages.append(
                ParsedMessage(
                    sender="obsidian",
                    text=note.read_text(encoding="utf-8"),
                    source=str(note),
                )
            )
        return messages

