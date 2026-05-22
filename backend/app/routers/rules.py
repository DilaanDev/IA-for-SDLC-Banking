from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.constants import SegmentLevel, UserRole
from app.deps import get_db, require_role
from app.models import SegmentRule
from app.schemas.rule import RuleOut, RuleUpdate

router = APIRouter(prefix="/rules", tags=["rules"])


@router.get("", response_model=list[RuleOut])
def list_rules(
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER])),
):
    return db.query(SegmentRule).order_by(SegmentRule.id).all()


@router.put("/{segment}", response_model=RuleOut)
def update_rule(
    segment: SegmentLevel,
    payload: RuleUpdate,
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN])),
):
    rule = db.query(SegmentRule).filter(SegmentRule.segment == segment).first()
    if rule is None:
        raise HTTPException(status_code=404, detail="Regla no encontrada")

    rule.min_avg_balance = payload.min_avg_balance
    rule.min_txn_count_30d = payload.min_txn_count_30d
    db.commit()
    db.refresh(rule)
    return rule
