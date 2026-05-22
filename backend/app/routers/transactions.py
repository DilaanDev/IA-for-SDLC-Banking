from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.constants import UserRole
from app.deps import get_db, require_role
from app.models import Transaction
from app.schemas.transaction import TransactionCreate, TransactionOut

router = APIRouter(prefix="/transactions", tags=["transactions"])


@router.post("", response_model=TransactionOut)
def create_transaction(
    payload: TransactionCreate,
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN])),
):
    transaction = Transaction(
        customer_id=payload.customer_id,
        amount=payload.amount,
        txn_date=payload.txn_date or datetime.utcnow(),
        txn_type=payload.txn_type,
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


@router.get("", response_model=list[TransactionOut])
def list_transactions(
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER])),
):
    return db.query(Transaction).order_by(Transaction.txn_date.desc()).all()
