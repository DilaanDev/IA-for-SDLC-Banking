from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session

from app.core.constants import UserRole
from app.deps import get_db, require_role
from app.services.dashboard import fetch_customers
from app.utils.csv_export import build_csv
from app.utils.pdf_export import build_pdf

router = APIRouter(prefix="/export", tags=["export"])


@router.get("/csv")
def export_csv(
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER])),
):
    rows = fetch_customers(db)
    payload = build_csv(rows)
    return StreamingResponse(
        iter([payload]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=segmentacion_clientes.csv"},
    )


@router.get("/pdf")
def export_pdf(
    db: Session = Depends(get_db),
    _: UserRole = Depends(require_role([UserRole.ADMIN, UserRole.MANAGER])),
):
    rows = fetch_customers(db)
    payload = build_pdf(rows)
    return StreamingResponse(
        iter([payload]),
        media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=segmentacion_clientes.pdf"},
    )
