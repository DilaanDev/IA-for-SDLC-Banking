from pydantic import BaseModel, Field

from app.core.constants import SegmentLevel


class RuleBase(BaseModel):
    segment: SegmentLevel
    min_avg_balance: float = Field(ge=0)
    min_txn_count_30d: int = Field(ge=0)


class RuleUpdate(BaseModel):
    min_avg_balance: float = Field(ge=0)
    min_txn_count_30d: int = Field(ge=0)


class RuleOut(RuleBase):
    id: int
