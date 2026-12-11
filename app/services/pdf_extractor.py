
from pathlib import Path

import pymupdf


def extract_pdf_text(file_path: str | Path) -> dict:
    """
    Extract text from a PDF, preserving page-level content.

    Returns:
        A dictionary containing the document's extracted text
        and individual page contents.
    """
    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    if not pdf_path.is_file():
        raise ValueError("The provided path is not a file.")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("The provided file must be a PDF.")

    try:
        with pymupdf.open(pdf_path) as document:
            pages = []

            for page_number, page in enumerate(document, start=1):
                page_text = page.get_text("text").strip()

                pages.append({
                    "page_number": page_number,
                    "text": page_text,
                })

            full_text = "\n\n".join(
                page["text"] for page in pages if page["text"]
            )

            if not full_text:
                raise ValueError("No extractable text found in the PDF.")

            return {
                "filename": pdf_path.name,
                "total_pages": len(pages),
                "text": full_text,
                "pages": pages,
            }

    except pymupdf.FileDataError as error:
        raise ValueError("The PDF file is invalid or corrupted.") from error
