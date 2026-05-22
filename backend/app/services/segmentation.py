from datetime import datetime, timedelta
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.constants import SEGMENT_ORDER, SegmentLevel
from app.models import Account, Customer, SegmentAssignment, SegmentRule, Transaction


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


def _rules_by_segment(db: Session) -> dict[SegmentLevel, SegmentRule]:
    rules = db.query(SegmentRule).all()
    return {rule.segment: rule for rule in rules}


def run_segmentation(db: Session) -> dict[str, int]:
    rules_map = _rules_by_segment(db)
    if len(rules_map) < len(SEGMENT_ORDER):
        raise ValueError("Reglas incompletas. Configure reglas para Platinum, Gold y Silver.")

    balances = _balance_map(db)
    txn_counts = _txn_count_map(db)

    processed = 0
    updated = 0

    customers = db.query(Customer).all()
    for customer in customers:
        avg_balance, _ = balances.get(customer.id, (Decimal(0), Decimal(0)))
        txn_count = txn_counts.get(customer.id, 0)

        chosen_rule = None
        for segment in SEGMENT_ORDER:
            rule = rules_map[segment]
            if avg_balance >= rule.min_avg_balance and txn_count >= rule.min_txn_count_30d:
                chosen_rule = rule
                break

        if chosen_rule is None:
            chosen_rule = rules_map[SegmentLevel.SILVER]

        assignment = (
            db.query(SegmentAssignment).filter(SegmentAssignment.customer_id == customer.id).first()
        )
        if assignment is None:
            assignment = SegmentAssignment(
                customer_id=customer.id,
                segment=chosen_rule.segment,
                rule_id=chosen_rule.id,
            )
            db.add(assignment)
            updated += 1
        else:
            if assignment.segment != chosen_rule.segment or assignment.rule_id != chosen_rule.id:
                assignment.segment = chosen_rule.segment
                assignment.rule_id = chosen_rule.id
                assignment.assigned_at = datetime.utcnow()
                updated += 1

        processed += 1

    db.commit()
    return {"processed": processed, "updated": updated}
