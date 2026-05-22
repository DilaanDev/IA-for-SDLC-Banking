from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Enum, Integer, Numeric
from sqlalchemy.orm import Mapped, mapped_column

from app.core.constants import SegmentLevel
from app.db.base import Base


class SegmentRule(Base):
    __tablename__ = "segment_rules"

    id: Mapped[int] = mapped_column(primary_key=True)
    segment: Mapped[SegmentLevel] = mapped_column(
        Enum(SegmentLevel, name="segment_level", native_enum=False),
        unique=True,
        nullable=False,
    )
    min_avg_balance: Mapped[Decimal] = mapped_column(Numeric(14, 2), default=0, nullable=False)
    min_txn_count_30d: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )
