from fastapi import APIRouter, Depends
from database.connection import SessionLocal
from database.transaction_model import Transaction

router = APIRouter(prefix="/fraud", tags=["Fraud Detection"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/transaction")
def create_transaction(payload: dict, db=Depends(get_db)):

    tx = Transaction(
        user_id=payload["user_id"],
        amount=payload["amount"],
        location=payload["location"],
        device=payload["device"]
    )

    db.add(tx)
    db.commit()
    db.refresh(tx)

    return tx


@router.get("/dashboard")
def dashboard(db=Depends(get_db)):

    total = db.query(Transaction).count()

    alerts = db.query(Transaction).filter(
        Transaction.status == "fraud_alert"
    ).count()

    approved = db.query(Transaction).filter(
        Transaction.status == "approved"
    ).count()

    return {
        "total_transactions": total,
        "fraud_alerts": alerts,
        "approved": approved
    }