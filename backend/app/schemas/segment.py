from datetime import datetime

from pydantic import BaseModel

from app.core.constants import SegmentLevel


class SegmentAssignmentOut(BaseModel):
    customer_id: int
    segment: SegmentLevel
    assigned_at: datetime
