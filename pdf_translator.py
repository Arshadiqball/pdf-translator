"""Translate extracted PDF pages with a glossary."""
from __future__ import annotations
import re

class Document:
    def __init__(self, glossary: dict[str, str]) -> None:
        self.glossary = {key.lower(): value for key, value in glossary.items() if key.strip()}
        if not self.glossary:
            raise ValueError("glossary required")
        self.pages: list[tuple[int, str]] = []
    def add(self, number: int, text: str) -> None:
        if number < 1 or not text.strip():
            raise ValueError("page number and text required")
        if any(existing == number for existing, _text in self.pages):
            raise ValueError("duplicate page")
        self.pages.append((number, text.strip()))
    def translate(self) -> list[dict]:
        output = []
        for number, text in sorted(self.pages):
            pieces = re.findall(r"[A-Za-z0-9']+|[^A-Za-z0-9']+", text)
            rendered = []
            for piece in pieces:
                if piece.lower() in self.glossary:
                    rendered.append(self.glossary[piece.lower()])
                elif piece.isalpha():
                    rendered.append(f"[{piece}]")
                else:
                    rendered.append(piece)
            output.append({"page": number, "text": "".join(rendered)})
        if not output:
            raise ValueError("no pages")
        return output

def main() -> None:
    doc = Document({"total": "gesamt"})
    doc.add(1, "total due")
    print(doc.translate())

if __name__ == "__main__":
    main()
