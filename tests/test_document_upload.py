
import asyncio
from io import BytesIO

import pytest
from starlette.datastructures import Headers, UploadFile

from src.services.document_service import (
    DocumentValidationError,
    document_upload_service,
)
from src.services.file_storage import file_storage


def create_upload(
    filename: str,
    content: bytes,
    content_type: str,
) -> UploadFile:
    return UploadFile(
        file=BytesIO(content),
        filename=filename,
        headers=Headers(
            {"content-type": content_type}
        ),
    )


@pytest.fixture
def temporary_storage(tmp_path, monkeypatch):
    monkeypatch.setattr(
        file_storage,
        "upload_dir",
        tmp_path,
    )
    return tmp_path


def test_valid_pdf_upload(temporary_storage):
    upload = create_upload(
        "report.pdf",
        b"%PDF-1.7 test document content",
        "application/pdf",
    )

    result = asyncio.run(
        document_upload_service.save_upload(upload)
    )

    stored_file = temporary_storage / (
        result["file_path"].split("\\")[-1]
        if "\\" in result["file_path"]
        else result["file_path"].split("/")[-1]
    )

    assert result["filename"] == "report.pdf"
    assert result["file_type"] == "pdf"
    assert result["file_size"] == 30
    assert stored_file.exists()


def test_reject_unsupported_extension(temporary_storage):
    upload = create_upload(
        "malware.exe",
        b"invalid content",
        "application/octet-stream",
    )

    with pytest.raises(DocumentValidationError):
        asyncio.run(
            document_upload_service.save_upload(upload)
        )

    assert list(temporary_storage.iterdir()) == []


def test_reject_mismatched_content_type(temporary_storage):
    upload = create_upload(
        "report.pdf",
        b"%PDF-1.7 test document",
        "text/plain",
    )

    with pytest.raises(DocumentValidationError):
        asyncio.run(
            document_upload_service.save_upload(upload)
        )

    assert list(temporary_storage.iterdir()) == []


def test_reject_invalid_pdf_signature(temporary_storage):
    upload = create_upload(
        "report.pdf",
        b"This is not a PDF file",
        "application/pdf",
    )

    with pytest.raises(DocumentValidationError):
        asyncio.run(
            document_upload_service.save_upload(upload)
        )

    assert list(temporary_storage.iterdir()) == []


def test_reject_empty_file(temporary_storage):
    upload = create_upload(
        "empty.pdf",
        b"",
        "application/pdf",
    )

    with pytest.raises(DocumentValidationError):
        asyncio.run(
            document_upload_service.save_upload(upload)
        )

    assert list(temporary_storage.iterdir()) == []


def test_reject_file_exceeding_size_limit(
    temporary_storage,
    monkeypatch,
):
    monkeypatch.setattr(
        document_upload_service.settings,
        "MAX_UPLOAD_SIZE",
        10,
    )

    upload = create_upload(
        "large.pdf",
        b"%PDF-1.7 content larger than ten bytes",
        "application/pdf",
    )

    with pytest.raises(
        DocumentValidationError,
        match="maximum upload size",
    ):
        asyncio.run(
            document_upload_service.save_upload(upload)
        )

    assert list(temporary_storage.iterdir()) == []
