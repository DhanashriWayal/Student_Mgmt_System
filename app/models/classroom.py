from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean

from sqlalchemy.orm import relationship

from database import Base

class Classroom(Base):

    __tablename__ = "classrooms"

    id = Column(Integer, primary_key=True)

    class_name = Column(
        String(50),
        nullable=False
    )

    sort_order = Column(Integer)

    is_active = Column(
        Boolean,
        default=True
    )

    divisions = relationship(
        "ClassroomDivision",
        back_populates="classroom"
    )