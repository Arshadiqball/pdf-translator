# PDF Translator

Translate a PDF page by page. Each page keeps its number, and glossary terms are applied per page.

People look this up as `pdf translator github` when they want source code they can run, read, and change.

## Features

- Pages are a number plus text.
- Glossary terms are replaced on every page.
- Page order is preserved.
- A missing page number is rejected.

## Quick start

```bash
python pdf_translator.py
python test_pdf_translator.py
```

## Example

```python
from pdf_translator import Document
d = Document({"total": "gesamt"})
d.add(1, "total due")
print(d.translate()[0]["text"])
```

## How it fits together

Add pages after you extract their text. translate() returns the pages in order.

## Limits

Untranslated words stay in brackets so you can see what a model still needs to do.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
