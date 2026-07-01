from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db

from app.schemas.division import (
    DivisionCreate,
    DivisionResponse
)

from app.repositories.division_repository import DivisionRepository

router = APIRouter(
    prefix="/divisions",
    tags=["Divisions"]
)


@router.post("/", response_model=DivisionResponse)
def create_division(
    division: DivisionCreate,
    db: Session = Depends(get_db)
):
    return DivisionRepository.create(db, division)


@router.get("/")
def get_all_divisions(
    db: Session = Depends(get_db)
):
    return DivisionRepository.get_all(db)


@router.get("/{division_id}")
def get_division(
    division_id: int,
    db: Session = Depends(get_db)
):
    division = DivisionRepository.get_by_id(
        db,
        division_id
    )

    if not division:
        raise HTTPException(
            status_code=404,
            detail="Division not found"
        )

    return division


@router.delete("/{division_id}")
def delete_division(
    division_id: int,
    db: Session = Depends(get_db)
):
    deleted = DivisionRepository.delete(
        db,
        division_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Division not found"
        )

    return {"message": "Division deleted successfully"}