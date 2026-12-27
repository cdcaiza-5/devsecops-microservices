@router.post("/admin/invoices/{invoice_id}/approve")
def approve_invoice(invoice_id: int, db: Session = Depends(get_db), user: User = Depends(require_roles("admin"))):
    invoice = db.get(Invoice, invoice_id)
    invoice.status = "approved"
    db.commit()
    return {"ok": True}
