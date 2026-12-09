
import uuid
from pathlib import Path

from fastapi import UploadFile

from src.core.config import get_settings
from src.services.file_storage import file_storage


class DocumentValidationError(Exception):
    """Raised when an uploaded document fails validation."""


class DocumentUploadService:
    """Validates and stores uploaded documents."""

    def __init__(self):
        self.settings = get_settings()

    async def save_upload(
        self,
        upload: UploadFile,
    ) -> dict:
        original_filename = upload.filename

        if not original_filename:
            raise DocumentValidationError(
                "A filename is required."
            )

        safe_filename = Path(original_filename).name

        if safe_filename != original_filename or safe_filename in {".", ".."}:
            raise DocumentValidationError(
                "Invalid filename."
            )

        extension = Path(safe_filename).suffix.lower()

        if extension not in self.settings.ALLOWED_EXTENSIONS:
            raise DocumentValidationError(
                "Unsupported file extension."
            )

        content_type = upload.content_type or ""

        allowed_content_types = {
            ".pdf": {"application/pdf"},
            ".docx": {
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            },
            ".txt": {"text/plain"},
        }

        if content_type not in allowed_content_types[extension]:
            raise DocumentValidationError(
                "File content type does not match its extension."
            )

        destination = file_storage.generate_storage_path(extension)

        max_size = self.settings.MAX_UPLOAD_SIZE
        total_size = 0
        first_chunk = b""
        file_saved = False

        try:
            with destination.open("xb") as file:
                while True:
                    chunk = await upload.read(1024 * 1024)

                    if not chunk:
                        break

                    if not first_chunk:
                        first_chunk = chunk[:16]

                    total_size += len(chunk)

                    if total_size > max_size:
                        raise DocumentValidationError(
                            "File exceeds the maximum upload size of 10 MB."
                        )

                    file.write(chunk)

            self._validate_file_signature(
                extension,
                first_chunk,
                total_size,
            )

            file_saved = True

            return {
                "filename": safe_filename,
                "file_path": str(destination),
                "file_type": extension.lstrip("."),
                "file_size": total_size,
            }

        except Exception:
            if destination.exists():
                destination.unlink()
            raise

        finally:
            await upload.close()

    @staticmethod
    def _validate_file_signature(
        extension: str,
        content: bytes,
        file_size: int,
    ) -> None:
        if file_size == 0:
            raise DocumentValidationError(
                "Empty files are not allowed."
            )

        if extension == ".pdf" and not content.startswith(b"%PDF-"):
            raise DocumentValidationError(
                "Invalid PDF file content."
            )

        if extension == ".docx":
            if not content.startswith(b"PK"):
                raise DocumentValidationError(
                    "Invalid DOCX file content."
                )

        if extension == ".txt":
            try:
                content.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise DocumentValidationError(
                    "TXT files must contain valid UTF-8 text."
                ) from exc


document_upload_service = DocumentUploadService()
