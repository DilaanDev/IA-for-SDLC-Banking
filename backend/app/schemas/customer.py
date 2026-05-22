from pydantic import BaseModel, Field


class CustomerCreate(BaseModel):
    full_name: str
    email: str
    phone: str
    branch_code: str
    current_balance: float = Field(ge=0)
    avg_balance_3m: float = Field(ge=0)
    currency: str = "COP"


class CustomerOut(BaseModel):
    id: int
    full_name: str
    email: str
    phone: str
    branch_code: str
