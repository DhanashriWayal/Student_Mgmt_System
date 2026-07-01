from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db

from app.schemas.user_type import (
    UserTypeCreate,
    UserTypeResponse
)

from app.repositories.user_type_repository import UserTypeRepository

router = APIRouter(
    prefix="/user-types",
    tags=["User Types"]
)


@router.post("/", response_model=UserTypeResponse)
def create_user_type(
    user_type: UserTypeCreate,
    db: Session = Depends(get_db)
):
    return UserTypeRepository.create(
        db,
        user_type
    )


@router.get("/")
def get_all_user_types(
    db: Session = Depends(get_db)
):
    return UserTypeRepository.get_all(db)


@router.get("/{user_type_id}")
def get_user_type(
    user_type_id: int,
    db: Session = Depends(get_db)
):
    user_type = UserTypeRepository.get_by_id(
        db,
        user_type_id
    )

    if not user_type:
        raise HTTPException(
            status_code=404,
            detail="User Type not found"
        )

    return user_type


@router.delete("/{user_type_id}")
def delete_user_type(
    user_type_id: int,
    db: Session = Depends(get_db)
):
    deleted = UserTypeRepository.delete(
        db,
        user_type_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="User Type not found"
        )

    return {"message": "User Type deleted successfully"}