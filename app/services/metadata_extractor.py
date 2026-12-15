
from pathlib import Path
from datetime import datetime, timezone
import re


SUPPORTED_FORMATS = {".pdf", ".docx", ".txt"}


def extract_metadata(
    file_path: str | Path,
    extracted_text: str,
    page_count: int | None = None,
) -> dict:
    """
    Extract filesystem and content metadata from a document.
    """

    document_path = Path(file_path)

    if not document_path.exists():
        raise FileNotFoundError(
            f"Document not found: {document_path}"
        )

    if not document_path.is_file():
        raise ValueError("The provided path is not a file.")

    if document_path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError("Unsupported document format.")

    if not isinstance(extracted_text, str):
        raise TypeError("Extracted text must be a string.")

    if not extracted_text.strip():
        raise ValueError("Extracted text cannot be empty.")

    if page_count is not None:
        if not isinstance(page_count, int) or isinstance(page_count, bool):
            raise TypeError("Page count must be an integer.")

        if page_count < 1:
            raise ValueError("Page count must be at least 1.")

    stats = document_path.stat()

    created_at = datetime.fromtimestamp(
        stats.st_ctime, tz=timezone.utc
    )

    modified_at = datetime.fromtimestamp(
        stats.st_mtime, tz=timezone.utc
    )

    words = re.findall(r"\b\w+\b", extracted_text)

    return {
        "filename": document_path.name,
        "file_type": document_path.suffix.lower().lstrip("."),
        "file_size_bytes": stats.st_size,
        "created_at": created_at.isoformat(),
        "modified_at": modified_at.isoformat(),
        "word_count": len(words),
        "character_count": len(extracted_text),
        "page_count": page_count,
    }
