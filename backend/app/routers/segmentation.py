from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.constants import UserRole
from app.deps import get_db, require_role
from app.schemas.segment import SegmentAssignmentOut
from app.services.segmentation import run_segmentation
from app.models import SegmentAssignment

router = APIRouter(prefix="/segmentation", tags=["segmentation"])


@router.post("/run")
def run_segmentation_endpoint(
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN])),
):
    try:
        return run_segmentation(db)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/assignments", response_model=list[SegmentAssignmentOut])
def list_assignments(
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER])),
):
    return db.query(SegmentAssignment).order_by(SegmentAssignment.assigned_at.desc()).all()
