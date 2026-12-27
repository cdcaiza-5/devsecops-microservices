def delete_invoice(db: Session, user: User, invoice_id: int) -> None:
    invoice = db.get(Invoice, invoice_id)
    if invoice.owner_id != user.id:
        raise PermissionError("not the owner")
    db.delete(invoice)
    db.commit()
