from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.core.constants import UserRole
from app.deps import get_db, require_role
from app.services.imports import import_customers_csv, import_transactions_csv

router = APIRouter(prefix="/imports", tags=["imports"])


@router.post("/customers")
def import_customers(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN])),
):
    content = file.file.read()
    try:
        created = import_customers_csv(db, content)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"created": created}


@router.post("/transactions")
def import_transactions(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN])),
):
    content = file.file.read()
    try:
        created = import_transactions_csv(db, content)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"created": created}
