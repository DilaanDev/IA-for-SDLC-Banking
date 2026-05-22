from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.constants import SegmentLevel
from app.db.base import Base


class SegmentAssignment(Base):
    __tablename__ = "segment_assignments"

    id: Mapped[int] = mapped_column(primary_key=True)
    customer_id: Mapped[int] = mapped_column(
        ForeignKey("customers.id"), nullable=False, index=True, unique=True
    )
    segment: Mapped[SegmentLevel] = mapped_column(
        Enum(SegmentLevel, name="segment_level", native_enum=False), nullable=False
    )
    rule_id: Mapped[int | None] = mapped_column(ForeignKey("segment_rules.id"))
    assigned_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    customer = relationship("Customer", back_populates="assignments")
    rule = relationship("SegmentRule")
