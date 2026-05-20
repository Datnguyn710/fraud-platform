import pandas as pd

from fastapi import (
    APIRouter,
    UploadFile,
    File
)

from database.connection import SessionLocal

from database.models import (
    Employee,
    Customer
)

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)


def clean(x):

    if pd.isna(x):
        return None

    return str(x).strip()


@router.post("/employees")

async def upload_employees(

    file: UploadFile = File(...)

):

    df = pd.read_excel(
        file.file
    )

    db = SessionLocal()

    try:

        db.query(
            Employee
        ).delete()

        for _, row in df.iterrows():

            employee = Employee(

                employee_code=clean(
                    row.get(
                        "employee_code"
                    )
                ),

                name=clean(
                    row.get(
                        "name"
                    )
                ),

                phone=clean(
                    row.get(
                        "phone"
                    )
                ),

                email=clean(
                    row.get(
                        "email"
                    )
                ),

                address=clean(
                    row.get(
                        "address"
                    )
                ),

                province=clean(
                    row.get(
                        "province"
                    )
                ),

                bank_account=clean(
                    row.get(
                        "bank_account"
                    )
                ),

                relative_name=clean(
                    row.get(
                        "relative_name"
                    )
                ),

                relative_phone=clean(
                    row.get(
                        "relative_phone"
                    )
                )

            )

            db.add(
                employee
            )

        db.commit()

        return {

            "status":"success",

            "rows":len(df)

        }

    except Exception as e:

        db.rollback()

        return {

            "error":str(e)

        }

    finally:

        db.close()


@router.post("/customers")

async def upload_customers(

    file: UploadFile = File(...)

):

    df = pd.read_excel(
        file.file
    )

    db = SessionLocal()

    try:

        db.query(
            Customer
        ).delete()

        for _, row in df.iterrows():

            customer = Customer(

                customer_code=clean(
                    row.get(
                        "customer_code"
                    )
                ),

                name=clean(
                    row.get(
                        "name"
                    )
                ),

                phone=clean(
                    row.get(
                        "phone"
                    )
                ),

                email=clean(
                    row.get(
                        "email"
                    )
                ),

                address=clean(
                    row.get(
                        "address"
                    )
                ),

                province=clean(
                    row.get(
                        "province"
                    )
                ),

                bank_account=clean(
                    row.get(
                        "bank_account"
                    )
                )

            )

            db.add(
                customer
            )

        db.commit()

        return {

            "status":"success",

            "rows":len(df)

        }

    except Exception as e:

        db.rollback()

        return {

            "error":str(e)

        }

    finally:

        db.close()