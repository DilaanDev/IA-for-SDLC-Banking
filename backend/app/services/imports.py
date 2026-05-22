import csv
import io
from datetime import datetime
from decimal import Decimal

from sqlalchemy.orm import Session

from app.models import Account, Customer, Transaction


def import_customers_csv(db: Session, content: bytes) -> int:
    text_stream = io.StringIO(content.decode("utf-8"))
    reader = csv.DictReader(text_stream)
    required = {
        "full_name",
        "email",
        "phone",
        "branch_code",
        "current_balance",
        "avg_balance_3m",
    }
    if reader.fieldnames is None or not required.issubset(set(reader.fieldnames)):
        raise ValueError("CSV de clientes invalido. Faltan columnas requeridas.")

    created = 0
    for row in reader:
        customer = Customer(
            full_name=row["full_name"].strip(),
            email=row["email"].strip(),
            phone=row["phone"].strip(),
            branch_code=row["branch_code"].strip(),
        )
        db.add(customer)
        db.flush()
        account = Account(
            customer_id=customer.id,
            current_balance=Decimal(row["current_balance"]),
            avg_balance_3m=Decimal(row["avg_balance_3m"]),
        )
        db.add(account)
        created += 1

    db.commit()
    return created


def import_transactions_csv(db: Session, content: bytes) -> int:
    text_stream = io.StringIO(content.decode("utf-8"))
    reader = csv.DictReader(text_stream)
    required = {"customer_id", "amount", "txn_date", "txn_type"}
    if reader.fieldnames is None or not required.issubset(set(reader.fieldnames)):
        raise ValueError("CSV de transacciones invalido. Faltan columnas requeridas.")

    created = 0
    for row in reader:
        txn_date = datetime.fromisoformat(row["txn_date"])
        transaction = Transaction(
            customer_id=int(row["customer_id"]),
            amount=Decimal(row["amount"]),
            txn_date=txn_date,
            txn_type=row["txn_type"].strip(),
        )
        db.add(transaction)
        created += 1

    db.commit()
    return created
