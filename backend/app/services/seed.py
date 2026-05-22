from app.core.constants import SegmentLevel, UserRole
from app.core.security import get_password_hash
from app.models import SegmentRule, User
from sqlalchemy.orm import Session


def seed_defaults(db: Session) -> None:
    if db.query(User).count() == 0:
        admin = User(
            username="admin",
            full_name="Administrador",
            hashed_password=get_password_hash("Admin123!"),
            role=UserRole.ADMIN,
        )
        manager = User(
            username="manager",
            full_name="Gerente de Sucursal",
            hashed_password=get_password_hash("Manager123!"),
            role=UserRole.MANAGER,
        )
        db.add_all([admin, manager])

    if db.query(SegmentRule).count() == 0:
        rules = [
            SegmentRule(
                segment=SegmentLevel.PLATINUM, min_avg_balance=1000000, min_txn_count_30d=20
            ),
            SegmentRule(segment=SegmentLevel.GOLD, min_avg_balance=200000, min_txn_count_30d=10),
            SegmentRule(segment=SegmentLevel.SILVER, min_avg_balance=0, min_txn_count_30d=0),
        ]
        db.add_all(rules)

    db.commit()
