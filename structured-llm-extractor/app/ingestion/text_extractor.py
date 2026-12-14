from pathlib import Path
import fitz


def extract_text(file_path: str) -> str:
    """Extract text from a PDF or UTF-8 TXT file."""
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    suffix = path.suffix.lower()

    if suffix == ".pdf":
        with fitz.open(path) as document:
            text = "\n".join(page.get_text() for page in document)
    elif suffix == ".txt":
        text = path.read_text(encoding="utf-8")
    else:
        raise ValueError("Only PDF and TXT files are supported.")

    if not text.strip():
        raise ValueError(
            "No text was extracted. The PDF may be scanned; OCR is not "
            "included in this starter project."
        )

    return text
