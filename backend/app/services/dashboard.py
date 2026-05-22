from datetime import datetime, timedelta
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.constants import SegmentLevel
from app.models import Account, Customer, SegmentAssignment, Transaction


def _txn_count_map(db: Session) -> dict[int, int]:
    cutoff = datetime.utcnow() - timedelta(days=30)
    rows = (
        db.query(Transaction.customer_id, func.count(Transaction.id))
        .filter(Transaction.txn_date >= cutoff)
        .group_by(Transaction.customer_id)
        .all()
    )
    return {customer_id: count for customer_id, count in rows}


def _balance_map(db: Session) -> dict[int, tuple[Decimal, Decimal]]:
    rows = (
        db.query(
            Account.customer_id,
            func.coalesce(func.sum(Account.avg_balance_3m), 0),
            func.coalesce(func.sum(Account.current_balance), 0),
        )
        .group_by(Account.customer_id)
        .all()
    )
    return {customer_id: (avg_balance, current_balance) for customer_id, avg_balance, current_balance in rows}


def fetch_customers(db: Session, segment: SegmentLevel | None = None) -> list[dict]:
    balances = _balance_map(db)
    txn_counts = _txn_count_map(db)

    query = (
        db.query(Customer, SegmentAssignment)
        .join(SegmentAssignment, SegmentAssignment.customer_id == Customer.id)
        .order_by(Customer.full_name)
    )
    if segment:
        query = query.filter(SegmentAssignment.segment == segment)

    rows = []
    for customer, assignment in query.all():
        avg_balance, current_balance = balances.get(customer.id, (Decimal(0), Decimal(0)))
        rows.append(
            {
                "customer_id": customer.id,
                "full_name": customer.full_name,
                "email": customer.email,
                "branch_code": customer.branch_code,
                "segment": assignment.segment.value,
                "avg_balance_3m": float(avg_balance),
                "current_balance": float(current_balance),
                "txn_count_30d": int(txn_counts.get(customer.id, 0)),
            }
        )
    return rows


def fetch_summary(db: Session) -> dict:
    balances = _balance_map(db)
    assignments = db.query(SegmentAssignment).all()

    totals_by_segment: dict[SegmentLevel, dict[str, float]] = {}
    total_customers = 0
    total_balance = Decimal(0)

    for assignment in assignments:
        avg_balance, current_balance = balances.get(assignment.customer_id, (Decimal(0), Decimal(0)))
        total_customers += 1
        total_balance += current_balance

        entry = totals_by_segment.setdefault(
            assignment.segment, {"customers": 0, "total_balance": 0.0}
        )
        entry["customers"] += 1
        entry["total_balance"] += float(current_balance)

    by_segment = [
        {
            "segment": segment,
            "customers": data["customers"],
            "total_balance": data["total_balance"],
        }
        for segment, data in totals_by_segment.items()
    ]

    return {
        "total_customers": total_customers,
        "total_balance": float(total_balance),
        "by_segment": by_segment,
    }
