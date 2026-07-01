from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db

from app.schemas.classroom import (
    ClassroomCreate,
    ClassroomUpdate,
    ClassroomResponse
)

from app.repositories.classroom_repository import ClassroomRepository

router = APIRouter(
    prefix="/classrooms",
    tags=["Classrooms"]
)


@router.post("/", response_model=ClassroomResponse)
def create_classroom(
    classroom: ClassroomCreate,
    db: Session = Depends(get_db)
):
    return ClassroomRepository.create(db, classroom)


@router.get("/")
def get_all_classrooms(
    db: Session = Depends(get_db)
):
    return ClassroomRepository.get_all(db)


@router.get("/{classroom_id}")
def get_classroom(
    classroom_id: int,
    db: Session = Depends(get_db)
):
    classroom = ClassroomRepository.get_by_id(
        db,
        classroom_id
    )

    if not classroom:
        raise HTTPException(
            status_code=404,
            detail="Classroom not found"
        )

    return classroom


@router.put("/{classroom_id}")
def update_classroom(
    classroom_id: int,
    classroom: ClassroomUpdate,
    db: Session = Depends(get_db)
):
    updated = ClassroomRepository.update(
        db,
        classroom_id,
        classroom
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Classroom not found"
        )

    return updated


@router.delete("/{classroom_id}")
def delete_classroom(
    classroom_id: int,
    db: Session = Depends(get_db)
):
    deleted = ClassroomRepository.delete(
        db,
        classroom_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Classroom not found"
        )

    return {"message": "Classroom deleted successfully"}