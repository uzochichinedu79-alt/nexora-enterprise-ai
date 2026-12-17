
import threading
import uuid
from datetime import datetime, timezone
from typing import Any

from app.services.document_pipeline import process_document


class DocumentJobManager:
    """Manage document processing jobs in the background."""

    def __init__(self):
        self.jobs: dict[str, dict[str, Any]] = {}
        self.lock = threading.Lock()

    def submit_job(
        self,
        file_path: str,
        chunk_size: int = 500,
        overlap: int = 50,
    ) -> str:
        """Create and start a background document job."""

        job_id = str(uuid.uuid4())

        job = {
            "job_id": job_id,
            "file_path": file_path,
            "status": "pending",
            "result": None,
            "error": None,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "updated_at": datetime.now(timezone.utc).isoformat(),
        }

        with self.lock:
            self.jobs[job_id] = job

        thread = threading.Thread(
            target=self._process_job,
            args=(job_id, file_path, chunk_size, overlap),
            daemon=True,
        )

        thread.start()

        return job_id

    def _process_job(
        self,
        job_id: str,
        file_path: str,
        chunk_size: int,
        overlap: int,
    ) -> None:
        """Execute document processing in a background thread."""

        self._update_job(job_id, status="processing")

        try:
            result = process_document(
                file_path=file_path,
                chunk_size=chunk_size,
                overlap=overlap,
            )

            self._update_job(
                job_id,
                status="completed",
                result=result,
            )

        except Exception as error:
            self._update_job(
                job_id,
                status="failed",
                error=str(error),
            )

    def _update_job(self, job_id: str, **updates) -> None:
        """Update a job safely."""

        with self.lock:
            if job_id in self.jobs:
                self.jobs[job_id].update(updates)
                self.jobs[job_id]["updated_at"] = (
                    datetime.now(timezone.utc).isoformat()
                )

    def get_job(self, job_id: str) -> dict | None:
        """Retrieve a job's current status and result."""

        with self.lock:
            job = self.jobs.get(job_id)

            if job is None:
                return None

            return job.copy()


# Shared in-memory job manager instance.
job_manager = DocumentJobManager()
