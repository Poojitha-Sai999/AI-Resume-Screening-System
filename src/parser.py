from typing import Optional
import os

import docx2txt
from PyPDF2 import PdfReader


def _read_pdf(path: str) -> str:
    """Safely read text from PDF"""
    text_parts = []

    try:
        reader = PdfReader(path)

        for page in reader.pages:
            content: Optional[str] = page.extract_text()
            if content:
                text_parts.append(content)

    except Exception:
        return ""

    return "\n".join(text_parts)


def _read_docx(path: str) -> str:
    """Safely read text from DOCX"""
    try:
        text = docx2txt.process(path)
        return text if text else ""
    except Exception:
        return ""


def extract_text(file_path: str) -> str:
    """
    Main parser function
    Supports: PDF, DOCX
    Always returns STRING (never None)
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    ext = file_path.lower().split(".")[-1]

    if ext == "pdf":
        return _read_pdf(file_path)

    if ext == "docx":
        return _read_docx(file_path)

    raise ValueError("Unsupported file format: only PDF and DOCX allowed")
