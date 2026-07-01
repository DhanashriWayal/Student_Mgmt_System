from pydantic import BaseModel


class ClassroomCreate(BaseModel):
    class_name: str
    sort_order: int
    is_active: bool = True


class ClassroomUpdate(BaseModel):
    class_name: str
    sort_order: int
    is_active: bool


class ClassroomResponse(BaseModel):
    id: int
    class_name: str
    sort_order: int
    is_active: bool

    class Config:
        from_attributes = True