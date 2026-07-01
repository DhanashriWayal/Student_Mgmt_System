from pydantic import BaseModel


class UserTypeCreate(BaseModel):
    type_name: str
    is_active: bool = True


class UserTypeResponse(BaseModel):
    id: int
    type_name: str
    is_active: bool

    class Config:
        from_attributes = True