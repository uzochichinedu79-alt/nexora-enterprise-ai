
import logging
import uuid
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.core.session import get_db
from src.models.document import Document
from src.models.user import User
from src.schemas.document import DocumentResponse
from src.services.document_service import (
    DocumentValidationError,
    document_upload_service,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post(
    "/upload",
    response_model=DocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def upload_document(
    owner_id: uuid.UUID = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """
    Upload a document and save its metadata.

    owner_id is temporary until authentication is implemented.
    """

    owner = db.scalar(
        select(User).where(User.id == owner_id)
    )

    if owner is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found.",
        )

    saved_file = None
    database_committed = False

    try:
        saved_file = await document_upload_service.save_upload(file)

        document = Document(
            owner_id=owner_id,
            filename=saved_file["filename"],
            file_path=saved_file["file_path"],
            file_type=saved_file["file_type"],
            file_size=saved_file["file_size"],
            status="pending",
        )

        db.add(document)
        db.commit()
        database_committed = True
        db.refresh(document)

        return document

    except DocumentValidationError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception("Database error while saving document metadata")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not save document metadata.",
        ) from exc

    finally:
        if saved_file is not None and not database_committed:
            stored_path = Path(saved_file["file_path"])
            if stored_path.exists():
                stored_path.unlink()
