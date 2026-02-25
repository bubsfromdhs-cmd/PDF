import unittest

from src.pdf_workbench.app import PDFWorkbench
from src.pdf_workbench.pdf_ops import OperationResult


class FakeBackend:
    def __init__(self, available: bool = True) -> None:
        self.available = available

    def is_available(self) -> bool:
        return self.available

    def merge(self, inputs: list[str], output: str) -> OperationResult:
        return OperationResult(True, f"Merged {inputs} -> {output}")

    def extract_text(self, input_pdf: str, output_txt: str) -> OperationResult:
        return OperationResult(True, f"Extracted {input_pdf} -> {output_txt}")


class PDFWorkbenchTests(unittest.TestCase):
    def setUp(self) -> None:
        self.app = PDFWorkbench(pdf_backend=FakeBackend())

    def test_status(self) -> None:
        result = self.app.run("status", [])
        self.assertTrue(result.ok)
        self.assertIn("ready", result.message)

    def test_help_command(self) -> None:
        result = self.app.run("help", [])
        self.assertTrue(result.ok)
        self.assertIn("merge", result.message)

    def test_open_and_list_document(self) -> None:
        opened = self.app.run("open", ["contract.pdf"])
        listed = self.app.run("list", [])

        self.assertTrue(opened.ok)
        self.assertTrue(listed.ok)
        self.assertIn("contract.pdf", listed.message)

    def test_annotate_document(self) -> None:
        result = self.app.run("annotate", ["draft.pdf", "approved"])
        self.assertTrue(result.ok)
        self.assertIn("approved", result.message)

    def test_merge_command(self) -> None:
        result = self.app.run("merge", ["joined.pdf", "a.pdf", "b.pdf"])
        self.assertTrue(result.ok)
        self.assertIn("joined.pdf", result.message)

    def test_extract_text_command(self) -> None:
        result = self.app.run("extract-text", ["a.pdf", "a.txt"])
        self.assertTrue(result.ok)
        self.assertIn("a.txt", result.message)

    def test_unknown_command(self) -> None:
        result = self.app.run("export", ["draft.pdf"])
        self.assertFalse(result.ok)
        self.assertIn("Unknown command", result.message)


if __name__ == "__main__":
    unittest.main()
