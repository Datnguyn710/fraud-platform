from database.connection import Base
from database.connection import engine

import database.transaction_model

Base.metadata.create_all(
    bind=engine
)

print(
    "Transaction table created"
)