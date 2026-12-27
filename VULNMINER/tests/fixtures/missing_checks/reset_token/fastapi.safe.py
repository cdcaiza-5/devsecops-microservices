def reset_password(db: Session, email: str, token: str, new_password: str) -> None:
    invoice = db.scalar(select(Invoice).where(Invoice.email == email))
    if not verify_reset_token(token, invoice.id):
        raise HTTPException(status_code=400)
    invoice.hashed_password = hash_password(new_password)
    db.commit()
