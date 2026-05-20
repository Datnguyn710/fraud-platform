from fastapi import APIRouter
from database.connection import SessionLocal
from database.models import FraudCase

router=APIRouter()

@router.get("/dashboard/stats")

def stats():

    db=SessionLocal()

    total=db.query(
        FraudCase
    ).count()

    high=db.query(
        FraudCase
    ).filter(
        FraudCase.risk=="HIGH"
    ).count()

    medium=db.query(
        FraudCase
    ).filter(
        FraudCase.risk=="MEDIUM"
    ).count()

    low=db.query(
        FraudCase
    ).filter(
        FraudCase.risk=="LOW"
    ).count()

    db.close()

    return {

        "total":total,
        "high":high,
        "medium":medium,
        "low":low

    }