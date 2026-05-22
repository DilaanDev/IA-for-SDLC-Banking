from datetime import datetime

from pydantic import BaseModel, Field


class TransactionCreate(BaseModel):
    customer_id: int
    amount: float
    txn_date: datetime | None = None
    txn_type: str = Field(min_length=2)


class TransactionOut(BaseModel):
    id: int
    customer_id: int
    amount: float
    txn_date: datetime
    txn_type: str
