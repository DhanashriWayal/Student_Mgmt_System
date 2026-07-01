from pydantic import BaseModel


class DivisionCreate(BaseModel):
    div_name: str
    sort_order: int
    is_active: bool = True


class DivisionResponse(BaseModel):
    id: int
    div_name: str
    sort_order: int
    is_active: bool

    class Config:
        from_attributes = True