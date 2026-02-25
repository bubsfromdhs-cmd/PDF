# PDF Workbench

PDF Workbench is an original, clean-room PDF workflow shell designed to provide a **feature-similar** experience to commercial PDF suites (open, annotate, organize, and export documents) without copying proprietary code, branding, UI assets, or trade dress.

## What this includes

- A runnable CLI application (`pdf-workbench`)
- A command registry to model common PDF workflows
- A small in-memory document/session model
- Real PDF operations (merge, extract text) when `pypdf` is installed
- Unit tests for startup, command handling, and error paths

## Legal-safe design choices

- Original names and wording are used everywhere.
- No decompiled/reused proprietary code.
- No vendor logos, icons, or UI mimicry.
- Generic workflow architecture that can be extended with your own implementations.

## What you need to do now

1. Install Python dependencies:

```bash
python -m pip install -r requirements.txt
```

2. Verify the tool is wired correctly:

```bash
python -m src.pdf_workbench.cli status
python -m src.pdf_workbench.cli help
```

3. Run your first local workflow:

```bash
python -m src.pdf_workbench.cli open sample.pdf
python -m src.pdf_workbench.cli annotate sample.pdf "Reviewed by team"
python -m src.pdf_workbench.cli list
```

4. Use real PDF operations (requires actual files):

```bash
python -m src.pdf_workbench.cli merge merged.pdf a.pdf b.pdf
python -m src.pdf_workbench.cli extract-text merged.pdf merged.txt
```

5. If merge/extract says backend is not installed, run step 1 again and retry.

## Test

```bash
python -m unittest discover -s tests -p 'test_*.py'
```
