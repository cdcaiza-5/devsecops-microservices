@router.get("/invoices")
def list_invoices(limit: int = 20, db: Session = Depends(get_db)):
    return db.scalars(select(Invoice).limit(limit)).all()
