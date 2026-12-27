@router.get("/invoices")
def list_invoices(limit: int = Query(20, ge=1, le=100), db: Session = Depends(get_db)):
    return db.scalars(select(Invoice).limit(limit)).all()
