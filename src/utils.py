from pathlib import Path
import re


def get_document_name(pdf_path: str) -> str:
    """
    Convert PDF filename into a safe folder name.

    Example:
        Python Basics.pdf
            ↓
        python-basics
    """

    filename = Path(pdf_path).stem.lower()

    filename = re.sub(r"[^a-z0-9]+", "-", filename)

    filename = filename.strip("-")

    return filename