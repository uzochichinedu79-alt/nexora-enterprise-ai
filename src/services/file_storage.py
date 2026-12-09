
import uuid
from pathlib import Path

from src.core.config import get_settings


class LocalFileStorage:
    """Private local storage for uploaded documents."""

    def __init__(self):
        self.settings = get_settings()
        self.upload_dir = self.settings.UPLOAD_DIR.resolve()

    def create_upload_directory(self) -> None:
        self.upload_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def generate_storage_path(
        self,
        extension: str,
    ) -> Path:
        extension = extension.lower()

        if extension not in self.settings.ALLOWED_EXTENSIONS:
            raise ValueError("Unsupported file extension.")

        self.create_upload_directory()

        filename = f"{uuid.uuid4()}{extension}"

        destination = (self.upload_dir / filename).resolve()

        if destination.parent != self.upload_dir:
            raise ValueError("Invalid storage destination.")

        return destination

    def delete_file(self, file_path: Path) -> None:
        resolved_path = file_path.resolve()

        if resolved_path.parent != self.upload_dir:
            raise ValueError("Cannot delete files outside upload storage.")

        if resolved_path.exists():
            resolved_path.unlink()


file_storage = LocalFileStorage()
