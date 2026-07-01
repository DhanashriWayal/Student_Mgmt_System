from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from database import Base

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    user_type_id = Column(
        Integer,
        ForeignKey("user_types.id")
    )

    username = Column(String(100), unique=True)

    password = Column(String(255))

    first_name = Column(String(100))

    last_name = Column(String(100))

    email = Column(String(100), unique=True)

    phone_no = Column(String(20))

    is_active = Column(Boolean, default=True)

    user_type = relationship(
        "UserType",
        back_populates="users"
    )