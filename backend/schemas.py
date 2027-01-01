from pydantic import BaseModel, Field
from datetime import date
from typing import Optional


class UserCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., max_length=150)
    password: str = Field(..., min_length=8)

    department_id: Optional[int] = None
    joining_date: Optional[date] = None
    internship_duration: Optional[str] = None


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    role: str
    department_id: Optional[int] = None
    joining_date: Optional[date] = None
    internship_duration: Optional[str] = None
    is_active: bool

    model_config = {
        "from_attributes": True
    }