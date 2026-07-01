from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import ForeignKey
from sqlalchemy import Boolean

from sqlalchemy.orm import relationship

from database import Base

class TeacherClassroom(Base):

    __tablename__ = "teacher_classrooms"

    id = Column(Integer, primary_key=True)

    teacher_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    classroom_division_id = Column(
        Integer,
        ForeignKey(
            "classroom_division_links.id"
        )
    )

    is_active = Column(
        Boolean,
        default=True
    )

    teacher = relationship("User")

    classroom_division = relationship(
        "ClassroomDivision"
    )