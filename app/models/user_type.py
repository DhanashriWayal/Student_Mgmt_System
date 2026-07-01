from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from database import Base

class UserType(Base):

    __tablename__ = "user_types"

    id = Column(Integer, primary_key=True)

    type_name = Column(
        String(50),
        nullable=False,
        unique=True
    )

    is_active = Column(Boolean, default=True)

    users = relationship(
        "User",
        back_populates="user_type"
    )