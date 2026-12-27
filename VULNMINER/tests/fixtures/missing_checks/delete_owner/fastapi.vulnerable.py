def delete_invoice(db: Session, user: User, invoice_id: int) -> None:
    invoice = db.get(Invoice, invoice_id)
    db.delete(invoice)
    db.commit()
