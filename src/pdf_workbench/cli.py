"""CLI entrypoint."""

import sys

from .app import PDFWorkbench


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    app = PDFWorkbench()

    if not argv:
        print("Usage: python -m src.pdf_workbench.cli <command> [args...]")
        print(app.help_message())
        return 2

    command, args = argv[0], argv[1:]
    result = app.run(command, args)
    print(result.message)
    return 0 if result.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
