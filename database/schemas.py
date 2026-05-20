from pydantic import BaseModel
from typing import Optional

# CREATE FRAUD

class FraudCreate(BaseModel):

    customer_name:str
    amount:float
    status:str
    risk_score:int


# UPDATE FRAUD

class FraudUpdate(BaseModel):

    customer_name: Optional[str]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    risk_score: Optional[int]=None