from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True)
    customer_id: Mapped[int] = mapped_column(
        ForeignKey("customers.id"), nullable=False, index=True
    )
    amount: Mapped[Decimal] = mapped_column(Numeric(14, 2), nullable=False)
    txn_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    txn_type: Mapped[str] = mapped_column(String(40), nullable=False)

    customer = relationship("Customer", back_populates="transactions")
