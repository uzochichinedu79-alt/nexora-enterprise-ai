
from pathlib import Path

from docx import Document


def extract_document_text(file_path: str | Path) -> dict:
    """
    Extract text from DOCX and TXT files.

    Returns a consistent dictionary containing the filename,
    file type, and extracted text.
    """
    document_path = Path(file_path)

    if not document_path.exists():
        raise FileNotFoundError(
            f"Document not found: {document_path}"
        )

    if not document_path.is_file():
        raise ValueError("The provided path is not a file.")

    extension = document_path.suffix.lower()

    if extension == ".txt":
        text = document_path.read_text(encoding="utf-8")

    elif extension == ".docx":
        try:
            document = Document(document_path)
            text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )
        except Exception as error:
            raise ValueError(
                "The DOCX file is invalid or corrupted."
            ) from error

    else:
        raise ValueError(
            "Unsupported file type. Only DOCX and TXT are supported."
        )

    text = text.strip()

    if not text:
        raise ValueError("No extractable text found in the document.")

    return {
        "filename": document_path.name,
        "file_type": extension.lstrip("."),
        "text": text,
    }
