from fastapi import APIRouter
from database.connection import SessionLocal
from database.models import Employee, Customer, FraudCase
from rapidfuzz import fuzz
from unidecode import unidecode
import re

router = APIRouter()

def clean(x):
    if not x:
        return ""
    return unidecode(str(x).lower().strip())

def phone(x):
    if not x:
        return ""
    return re.sub(r"\D", "", str(x))

@router.get("/match/run")
def run_match():

    db = SessionLocal()

    employees = db.query(Employee).all()
    customers = db.query(Customer).all()

    results = []

    try:
        for emp in employees:
            for cus in customers:

                score = 0
                reasons = []

                if phone(emp.phone) and phone(emp.phone) == phone(cus.phone):
                    score += 100
                    reasons.append("phone")

                if clean(emp.email) and clean(emp.email) == clean(cus.email):
                    score += 90
                    reasons.append("email")

                if clean(emp.bank_account) and clean(emp.bank_account) == clean(cus.bank_account):
                    score += 120
                    reasons.append("bank")

                if fuzz.ratio(clean(emp.address), clean(cus.address)) >= 85:
                    score += 60
                    reasons.append("address")

                if score == 0:
                    continue

                risk = "HIGH" if score >= 180 else "MEDIUM" if score >= 100 else "LOW"

                fraud = FraudCase(
                    employee_name=emp.name,
                    customer_name=cus.name,
                    score=score,
                    risk=risk,
                    reasons=",".join(reasons)
                )

                db.add(fraud)

                results.append({
                    "employee": emp.name,
                    "customer": cus.name,
                    "score": score,
                    "risk": risk,
                    "reasons": reasons
                })

        db.commit()
        return results

    except Exception as e:
        db.rollback()
        return {"error": str(e)}

    finally:
        db.close()