"""Application service for a vendor-neutral PDF workflow CLI."""

from dataclasses import dataclass
from typing import Callable

from .engine import SessionStore
from .pdf_ops import PDFBackend


@dataclass
class CommandResult:
    ok: bool
    message: str


class PDFWorkbench:
    """A command dispatcher that models common PDF-suite tasks."""

    def __init__(self, pdf_backend: PDFBackend | None = None) -> None:
        self.sessions = SessionStore()
        self.pdf_backend = pdf_backend if pdf_backend is not None else PDFBackend()
        self._commands: dict[str, Callable[[list[str]], CommandResult]] = {
            "status": self.status,
            "open": self.open_document,
            "annotate": self.annotate_document,
            "list": self.list_open_documents,
            "merge": self.merge_documents,
            "extract-text": self.extract_text,
            "help": self.help,
        }

    def supported_commands(self) -> list[str]:
        return sorted(self._commands)

    def help_message(self) -> str:
        return (
            "PDF Workbench commands:\n"
            "  status\n"
            "  open <file>\n"
            "  annotate <file> <note>\n"
            "  list\n"
            "  merge <out.pdf> <in1.pdf> <in2.pdf> [...]\n"
            "  extract-text <in.pdf> <out.txt>\n"
            "  help"
        )

    def run(self, command: str, args: list[str]) -> CommandResult:
        handler = self._commands.get(command)
        if handler is None:
            supported = ", ".join(self.supported_commands())
            return CommandResult(False, f"Unknown command '{command}'. Supported: {supported}")
        return handler(args)

    def help(self, _args: list[str]) -> CommandResult:
        return CommandResult(True, self.help_message())

    def status(self, _args: list[str]) -> CommandResult:
        backend_state = "available" if self.pdf_backend.is_available() else "not installed"
        return CommandResult(True, f"PDF Workbench ready (backend: {backend_state})")

    def open_document(self, args: list[str]) -> CommandResult:
        if not args:
            return CommandResult(False, "Usage: open <file>")
        doc = self.sessions.open_document(args[0])
        return CommandResult(True, f"Opened {doc.path}")

    def annotate_document(self, args: list[str]) -> CommandResult:
        if len(args) < 2:
            return CommandResult(False, "Usage: annotate <file> <note>")
        file_path, note = args[0], args[1]
        session = self.sessions.open_document(file_path)
        session.add_annotation(note)
        return CommandResult(True, f"Annotated {session.path} with note: {note}")

    def list_open_documents(self, _args: list[str]) -> CommandResult:
        docs = self.sessions.all_documents()
        if not docs:
            return CommandResult(True, "No documents open")
        return CommandResult(True, "\n".join(docs))

    def merge_documents(self, args: list[str]) -> CommandResult:
        if len(args) < 3:
            return CommandResult(False, "Usage: merge <out.pdf> <in1.pdf> <in2.pdf> [...]")
        output, inputs = args[0], args[1:]
        result = self.pdf_backend.merge(inputs, output)
        return CommandResult(result.ok, result.message)

    def extract_text(self, args: list[str]) -> CommandResult:
        if len(args) != 2:
            return CommandResult(False, "Usage: extract-text <in.pdf> <out.txt>")
        result = self.pdf_backend.extract_text(args[0], args[1])
        return CommandResult(result.ok, result.message)
