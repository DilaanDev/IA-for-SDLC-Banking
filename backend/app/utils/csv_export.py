import csv
import io


def build_csv(rows: list[dict]) -> bytes:
    output = io.StringIO()
    fieldnames = [
        "customer_id",
        "full_name",
        "email",
        "branch_code",
        "segment",
        "avg_balance_3m",
        "current_balance",
        "txn_count_30d",
    ]
    writer = csv.DictWriter(output, fieldnames=fieldnames)
    writer.writeheader()
    for row in rows:
        writer.writerow(row)
    return output.getvalue().encode("utf-8")
