from pydantic import BaseModel

from app.core.constants import UserRole


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: UserRole


class UserOut(BaseModel):
    username: str
    full_name: str
    role: UserRole
