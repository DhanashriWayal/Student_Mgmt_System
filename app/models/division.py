from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean

from sqlalchemy.orm import relationship

from database import Base

class Division(Base):

    __tablename__ = "divisions"

    id = Column(Integer, primary_key=True)

    div_name = Column(String(10))

    sort_order = Column(Integer)

    is_active = Column(Boolean, default=True)

    classrooms = relationship(
        "ClassroomDivision",
        back_populates="division"
    )