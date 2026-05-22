from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.constants import UserRole
from app.deps import get_db, require_role
from app.models import Account, Customer
from app.schemas.customer import CustomerCreate, CustomerOut

router = APIRouter(prefix="/customers", tags=["customers"])


@router.post("", response_model=CustomerOut)
def create_customer(
    payload: CustomerCreate,
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN])),
):
    customer = Customer(
        full_name=payload.full_name,
        email=payload.email,
        phone=payload.phone,
        branch_code=payload.branch_code,
    )
    db.add(customer)
    db.flush()

    account = Account(
        customer_id=customer.id,
        current_balance=payload.current_balance,
        avg_balance_3m=payload.avg_balance_3m,
        currency=payload.currency,
    )
    db.add(account)
    db.commit()
    db.refresh(customer)
    return customer


@router.get("", response_model=list[CustomerOut])
def list_customers(
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER])),
):
    return db.query(Customer).order_by(Customer.full_name).all()
