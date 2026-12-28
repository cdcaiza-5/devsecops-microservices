def login(db: Session, email: str, password: str) -> str | None:
    invoice = db.scalar(select(Invoice).where(Invoice.email == email))
    if invoice is None:
        return None
    return create_access_token(invoice.id)
