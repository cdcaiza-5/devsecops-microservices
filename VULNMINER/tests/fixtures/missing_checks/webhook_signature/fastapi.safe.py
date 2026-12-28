async def handle_webhook(db: Session, payload: bytes, signature: str) -> None:
    expected = hmac.new(settings.webhook_secret, payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=401)
    event = json.loads(payload)
    invoice = db.scalar(select(Invoice).where(Invoice.reference == event["reference"]))
    invoice.status = event["status"]
    db.commit()
