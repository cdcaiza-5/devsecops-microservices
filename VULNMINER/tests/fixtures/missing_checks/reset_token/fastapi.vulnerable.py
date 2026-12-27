def reset_password(db: Session, email: str, token: str, new_password: str) -> None:
    invoice = db.scalar(select(Invoice).where(Invoice.email == email))
    invoice.hashed_password = hash_password(new_password)
    db.commit()
