from fpdf import FPDF


def build_pdf(rows: list[dict]) -> bytes:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=10)

    headers = [
        "ID",
        "Cliente",
        "Email",
        "Sucursal",
        "Segmento",
        "Balance Prom",
        "Balance Actual",
        "Tx 30d",
    ]
    widths = [10, 40, 45, 20, 20, 20, 25, 15]

    for header, width in zip(headers, widths):
        pdf.cell(width, 8, header, border=1)
    pdf.ln()

    for row in rows:
        values = [
            str(row["customer_id"]),
            row["full_name"][:20],
            row["email"][:22],
            row["branch_code"],
            str(row["segment"]),
            f'{row["avg_balance_3m"]:.2f}',
            f'{row["current_balance"]:.2f}',
            str(row["txn_count_30d"]),
        ]
        for value, width in zip(values, widths):
            pdf.cell(width, 8, value, border=1)
        pdf.ln()

    return pdf.output(dest="S").encode("latin-1")
