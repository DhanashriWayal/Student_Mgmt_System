from pydantic import BaseModel


class UserCreate(BaseModel):
    user_type_id: int
    username: str
    password: str

    first_name: str
    last_name: str
    email: str
    phone_no: str

    is_active: bool = True


class UserResponse(BaseModel):
    id: int
    user_type_id: int
    username: str

    first_name: str
    last_name: str
    email: str
    phone_no: str

    is_active: bool

    class Config:
        from_attributes = True