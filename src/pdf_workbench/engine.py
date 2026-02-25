"""Core domain model for a clean-room PDF workflow shell."""

from dataclasses import dataclass, field
from pathlib import Path
from typing import List


@dataclass
class Annotation:
    text: str


@dataclass
class DocumentSession:
    path: Path
    annotations: List[Annotation] = field(default_factory=list)

    def add_annotation(self, text: str) -> None:
        self.annotations.append(Annotation(text=text))


class SessionStore:
    """In-memory session store keyed by document path."""

    def __init__(self) -> None:
        self._sessions: dict[str, DocumentSession] = {}

    def open_document(self, file_path: str) -> DocumentSession:
        path = Path(file_path)
        key = str(path)
        session = self._sessions.get(key)
        if session is None:
            session = DocumentSession(path=path)
            self._sessions[key] = session
        return session

    def get(self, file_path: str) -> DocumentSession | None:
        return self._sessions.get(str(Path(file_path)))

    def all_documents(self) -> list[str]:
        return sorted(self._sessions.keys())
