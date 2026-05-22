from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import models  # noqa: F401
from app.core.config import settings
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.routers import (
    auth,
    customers,
    dashboard,
    export,
    imports,
    rules,
    segmentation,
    transactions,
)
from app.services.seed import seed_defaults

app = FastAPI(title="Plataforma Inteligente de Segmentacion de Clientes")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_defaults(db)
    finally:
        db.close()


app.include_router(auth.router)
app.include_router(customers.router)
app.include_router(transactions.router)
app.include_router(rules.router)
app.include_router(segmentation.router)
app.include_router(dashboard.router)
app.include_router(export.router)
app.include_router(imports.router)
