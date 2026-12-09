
import uuid

from fastapi import APIRouter, HTTPException, status

from src.schemas.user import UserCreate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(user: UserCreate):
    """
    Register a new user.

    Database persistence and password hashing will be
    implemented in the authentication phase.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="User registration is not implemented yet.",
    )


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: uuid.UUID):
    """
    Retrieve a user by UUID.

    Database retrieval will be implemented in a later step.
    """
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="User retrieval is not implemented yet.",
    )
