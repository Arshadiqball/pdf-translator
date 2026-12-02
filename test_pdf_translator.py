import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdf_translator as m
class T(unittest.TestCase):
    def test_page_order(self):
        doc = m.Document({"total": "gesamt"})
        doc.add(2, "total due")
        doc.add(1, "hello total")
        pages = doc.translate()
        self.assertEqual([item["page"] for item in pages], [1, 2])
        self.assertIn("gesamt", pages[0]["text"])
    def test_duplicate(self):
        doc = m.Document({"a": "b"})
        doc.add(1, "hello")
        with self.assertRaises(ValueError):
            doc.add(1, "again")
    def test_no_pages(self):
        with self.assertRaises(ValueError):
            m.Document({"a": "b"}).translate()
