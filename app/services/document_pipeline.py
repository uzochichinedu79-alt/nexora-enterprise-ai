
from pathlib import Path

from app.services.pdf_extractor import extract_pdf_text
from app.services.document_extractor import extract_document_text
from app.services.text_preprocessor import clean_text
from app.services.metadata_extractor import extract_metadata
from app.services.chunking import chunk_text


def process_document(
    file_path: str | Path,
    chunk_size: int = 500,
    overlap: int = 50,
) -> dict:
    """
    Process a document through the complete Nexora pipeline.

    Supported formats:
        PDF, DOCX, TXT
    """

    document_path = Path(file_path)

    if not document_path.exists():
        raise FileNotFoundError(
            f"Document not found: {document_path}"
        )

    if not document_path.is_file():
        raise ValueError("The provided path is not a file.")

    extension = document_path.suffix.lower()

    # Step 1: Extract document text.
    if extension == ".pdf":
        extracted_document = extract_pdf_text(document_path)
        extracted_text = extracted_document["text"]
        page_count = extracted_document["total_pages"]

    elif extension in {".docx", ".txt"}:
        extracted_document = extract_document_text(document_path)
        extracted_text = extracted_document["text"]
        page_count = None

    else:
        raise ValueError("Unsupported document format.")

    # Step 2: Clean extracted text.
    cleaned_text = clean_text(extracted_text)

    # Step 3: Extract metadata.
    metadata = extract_metadata(
        file_path=document_path,
        extracted_text=cleaned_text,
        page_count=page_count,
    )

    # Step 4: Generate document chunks.
    chunks = chunk_text(
        text=cleaned_text,
        chunk_size=chunk_size,
        overlap=overlap,
    )

    # Step 5: Return the complete processing result.
    return {
        "filename": document_path.name,
        "metadata": metadata,
        "extracted_text": cleaned_text,
        "chunks": chunks,
        "total_chunks": len(chunks),
        "status": "completed",
    }
