from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

class Base(DeclarativeBase):
    pass

class Employee(Base):

    __tablename__="employees"

    id=Column(
        Integer,
        primary_key=True
    )

    employee_code=Column(String)

    name=Column(String)

    phone=Column(String)

    email=Column(String)

    address=Column(String)

    province=Column(String)

    bank_account=Column(String)

    relative_name=Column(String)

    relative_phone=Column(String)

class Customer(Base):

    __tablename__="customers"

    id=Column(
        Integer,
        primary_key=True
    )

    customer_code=Column(String)

    name=Column(String)

    phone=Column(String)

    email=Column(String)

    address=Column(String)

    province=Column(String)

    bank_account=Column(String)

class Relationship(Base):

    __tablename__="relationships"

    id=Column(
        Integer,
        primary_key=True
    )

    employee_id=Column(Integer)

    customer_id=Column(Integer)

    score=Column(Float)

    reason=Column(String)

class Watchlist(Base):

    __tablename__="watchlist"

    id=Column(
        Integer,
        primary_key=True
    )

    employee_name=Column(String)

    customer_name=Column(String)

    risk_level=Column(String)

class SystemLog(Base):

    __tablename__="system_logs"

    id=Column(
        Integer,
        primary_key=True
    )

    username=Column(String)

    ip=Column(String)

    device_id=Column(String)