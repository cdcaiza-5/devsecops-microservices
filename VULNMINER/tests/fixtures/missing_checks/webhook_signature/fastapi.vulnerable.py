async def handle_webhook(db: Session, payload: bytes, signature: str) -> None:
    event = json.loads(payload)
    invoice = db.scalar(select(Invoice).where(Invoice.reference == event["reference"]))
    invoice.status = event["status"]
    db.commit()
