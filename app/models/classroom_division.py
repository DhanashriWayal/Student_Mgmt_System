from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import ForeignKey
from sqlalchemy import Boolean

from sqlalchemy.orm import relationship

from database import Base

class ClassroomDivision(Base):

    __tablename__ = "classroom_division_links"

    id = Column(Integer, primary_key=True)

    classroom_id = Column(
        Integer,
        ForeignKey("classrooms.id")
    )

    division_id = Column(
        Integer,
        ForeignKey("divisions.id")
    )

    is_active = Column(Boolean, default=True)

    classroom = relationship(
        "Classroom",
        back_populates="divisions"
    )

    division = relationship(
        "Division",
        back_populates="classrooms"
    )