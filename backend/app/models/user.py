from pydantic import BaseModel, EmailStr
from typing import List

class User(BaseModel):
    id: str | None = None
    email: EmailStr
    password_hash: str
    roles: List[str] = []
    is_active: bool = True