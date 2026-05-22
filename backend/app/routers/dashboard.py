from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.constants import SegmentLevel, UserRole
from app.deps import get_db, require_role
from app.schemas.dashboard import DashboardCustomer, DashboardSummary
from app.services.dashboard import fetch_customers, fetch_summary

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/customers", response_model=list[DashboardCustomer])
def list_dashboard_customers(
    segment: SegmentLevel | None = Query(default=None),
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER])),
):
    return fetch_customers(db, segment)


@router.get("/summary", response_model=DashboardSummary)
def get_summary(
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER])),
):
    return fetch_summary(db)
