def login(db: Session, email: str, password: str) -> str | None:
    invoice = db.scalar(select(Invoice).where(Invoice.email == email))
    if invoice is None or not verify_password(password, invoice.hashed_password):
        return None
    return create_access_token(invoice.id)
