def update_invoice(db: Session, invoice: Invoice, payload: dict) -> Invoice:
    for field, value in payload.items():
        setattr(invoice, field, value)
    db.commit()
    return invoice
