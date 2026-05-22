from pydantic import BaseModel

from app.core.constants import SegmentLevel


class DashboardCustomer(BaseModel):
    customer_id: int
    full_name: str
    email: str
    branch_code: str
    segment: SegmentLevel
    avg_balance_3m: float
    current_balance: float
    txn_count_30d: int


class SegmentSummary(BaseModel):
    segment: SegmentLevel
    customers: int
    total_balance: float


class DashboardSummary(BaseModel):
    total_customers: int
    total_balance: float
    by_segment: list[SegmentSummary]
