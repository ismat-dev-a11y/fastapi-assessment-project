from pydantic import BaseModel, Field
from typing import Optional
class TestCreate(BaseModel):
    title: str
    duration_minutes: int = Field(gt=0, le=180)

class TestOut(BaseModel):
    id: int
    title: str
    duration_minutes: int
    is_active: bool

    class Config:
        from_attributes = True

class TestUpdate(BaseModel):
    title: Optional[str] = None
    duration_minutes : Optional[int] = Field(None, gt=0, le=100)
    is_active: Optional[bool] = None