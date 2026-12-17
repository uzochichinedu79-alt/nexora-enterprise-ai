
import pytest
import pymupdf

from docx import Document

from app.services.pdf_extractor import extract_pdf_text
from app.services.document_extractor import extract_document_text
from app.services.text_preprocessor import clean_text
from app.services.metadata_extractor import extract_metadata
from app.services.chunking import chunk_text
from app.services.document_pipeline import process_document


@pytest.fixture
def sample_pdf(tmp_path):
    file_path = tmp_path / "sample.pdf"

    document = pymupdf.open()
    page = document.new_page()
    page.insert_text(
        (72, 72),
        "Nexora processes documents intelligently."
    )
    document.save(file_path)
    document.close()

    return file_path


@pytest.fixture
def sample_docx(tmp_path):
    file_path = tmp_path / "sample.docx"

    document = Document()
    document.add_paragraph(
        "Nexora extracts information from Word documents."
    )
    document.save(file_path)

    return file_path


@pytest.fixture
def sample_txt(tmp_path):
    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "Nexora processes plain text documents.",
        encoding="utf-8"
    )

    return file_path


def test_pdf_extraction(sample_pdf):
    result = extract_pdf_text(sample_pdf)

    assert result["total_pages"] == 1
    assert "Nexora" in result["text"]


def test_document_extraction(sample_docx):
    result = extract_document_text(sample_docx)

    assert result["file_type"] == "docx"
    assert "Nexora" in result["text"]


def test_txt_extraction(sample_txt):
    result = extract_document_text(sample_txt)

    assert result["file_type"] == "txt"
    assert "Nexora" in result["text"]


def test_text_cleaning():
    result = clean_text("  Nexora   AI  ")

    assert result == "Nexora AI"


def test_empty_text_rejected():
    with pytest.raises(ValueError):
        clean_text("   ")


def test_chunking():
    text = "one two three four five six seven eight"

    result = chunk_text(
        text,
        chunk_size=5,
        overlap=2
    )

    assert len(result) == 2
    assert result[0]["chunk_index"] == 0
    assert result[1]["chunk_index"] == 1
    assert result[0]["text"].endswith(
        result[1]["text"].split()[0]
    )


def test_invalid_chunk_settings():
    with pytest.raises(ValueError):
        chunk_text("Nexora processes documents.", 10, 10)


def test_metadata_extraction(sample_txt):
    result = extract_metadata(
        sample_txt,
        "Nexora processes documents."
    )

    assert result["filename"] == "sample.txt"
    assert result["file_type"] == "txt"
    assert result["word_count"] == 3
    assert result["file_size_bytes"] > 0


def test_missing_document():
    with pytest.raises(FileNotFoundError):
        extract_document_text("missing_document.txt")


def test_complete_document_pipeline(sample_txt):
    result = process_document(
        sample_txt,
        chunk_size=10,
        overlap=2
    )

    assert result["status"] == "completed"
    assert result["filename"] == "sample.txt"
    assert result["total_chunks"] >= 1
    assert len(result["chunks"]) >= 1
    assert "Nexora" in result["extracted_text"]
