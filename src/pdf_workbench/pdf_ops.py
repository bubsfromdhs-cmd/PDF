"""PDF operation backend with optional pypdf support."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class OperationResult:
    ok: bool
    message: str


class PDFBackend:
    """Optional backend wrapper that executes real PDF operations when available."""

    def __init__(self) -> None:
        try:
            from pypdf import PdfMerger, PdfReader
        except ImportError:
            self._available = False
            self._PdfMerger = None
            self._PdfReader = None
        else:
            self._available = True
            self._PdfMerger = PdfMerger
            self._PdfReader = PdfReader

    def is_available(self) -> bool:
        return self._available

    def merge(self, inputs: list[str], output: str) -> OperationResult:
        if not self._available:
            return OperationResult(False, "PDF backend unavailable. Install dependency: pip install pypdf")

        missing = [path for path in inputs if not Path(path).exists()]
        if missing:
            return OperationResult(False, f"Missing input file(s): {', '.join(missing)}")

        merger = self._PdfMerger()
        for path in inputs:
            merger.append(path)
        merger.write(output)
        merger.close()
        return OperationResult(True, f"Merged {len(inputs)} file(s) -> {output}")

    def extract_text(self, input_pdf: str, output_txt: str) -> OperationResult:
        if not self._available:
            return OperationResult(False, "PDF backend unavailable. Install dependency: pip install pypdf")

        if not Path(input_pdf).exists():
            return OperationResult(False, f"Missing input file: {input_pdf}")

        reader = self._PdfReader(input_pdf)
        chunks: list[str] = []
        for page in reader.pages:
            chunks.append(page.extract_text() or "")

        Path(output_txt).write_text("\n".join(chunks), encoding="utf-8")
        return OperationResult(True, f"Extracted text from {input_pdf} -> {output_txt}")
