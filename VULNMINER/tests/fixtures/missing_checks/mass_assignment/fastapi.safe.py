ALLOWED = {"name", "description"}

def update_invoice(db: Session, invoice: Invoice, payload: dict) -> Invoice:
    for field in ALLOWED & payload.keys():
        setattr(invoice, field, payload[field])
    db.commit()
    return invoice
